# -*- coding: utf-8 -*-
"""
Телеграм-бот для ежедневного отчёта (садака, намаз, Коран, зикр, воздержание).

Что умеет:
  • Каждый день ставить галочки по 5 пунктам (нажатием на кнопку).
  • Добавлять комментарий к дню (например, почему пропустил).
  • Раз в месяц показывать отчёт: в какой день что пропущено + комментарий.
  • Каждый вечер присылать напоминание с галочками.

НАСТРОЙ 3 строчки ниже: TOKEN, TZ_NAME, REMIND_HOUR.
"""

import sqlite3
import datetime
import calendar
import threading
import asyncio
import os
import time
from http.server import HTTPServer, BaseHTTPRequestHandler
from zoneinfo import ZoneInfo

from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application, CommandHandler, CallbackQueryHandler,
    MessageHandler, filters, ContextTypes,
)

# ============== НАСТРОЙКИ ==============
TOKEN = os.environ["BOT_TOKEN"]             # задаётся в переменных окружения
TZ_NAME = os.environ.get("TZ_NAME", "Europe/Prague")
REMIND_HOUR = int(os.environ.get("REMIND_HOUR", "21"))
REMIND_MINUTE = int(os.environ.get("REMIND_MINUTE", "0"))
DB = "tracker.db"
# =======================================

TZ = ZoneInfo(TZ_NAME)

# Список привычек: (ключ в базе, подпись для кнопки, короткий знак для отчёта)
HABITS = [
    ("sadaqa",  "🤲 Садака",                  "🤲"),
    ("namaz",   "🕌 Намаз",                   "🕌"),
    ("quran",   "📖 Коран",                   "📖"),
    ("zikr",    "📿 Зикр пророку (99 раз)",   "📿"),
    ("abstain", "🌡️ Воздержание",             "🌡️"),
]
HABIT_KEYS = [h[0] for h in HABITS]

MONTHS_RU = ["", "Январь", "Февраль", "Март", "Апрель", "Май", "Июнь",
             "Июль", "Август", "Сентябрь", "Октябрь", "Ноябрь", "Декабрь"]


# ---------------------- РАБОТА С БАЗОЙ ----------------------
def init_db():
    conn = sqlite3.connect(DB)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS entries (
            user_id INTEGER,
            date    TEXT,
            sadaqa  INTEGER DEFAULT 0,
            namaz   INTEGER DEFAULT 0,
            quran   INTEGER DEFAULT 0,
            zikr    INTEGER DEFAULT 0,
            abstain INTEGER DEFAULT 0,
            comment TEXT DEFAULT '',
            PRIMARY KEY (user_id, date)
        )
    """)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS users (
            user_id INTEGER PRIMARY KEY
        )
    """)
    conn.commit()
    conn.close()


def register_user(user_id):
    conn = sqlite3.connect(DB)
    conn.execute("INSERT OR IGNORE INTO users (user_id) VALUES (?)", (user_id,))
    conn.commit()
    conn.close()


def all_users():
    conn = sqlite3.connect(DB)
    rows = conn.execute("SELECT user_id FROM users").fetchall()
    conn.close()
    return [r[0] for r in rows]


def get_entry(user_id, date):
    """Возвращает строку дня; если её нет — создаёт пустую."""
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    row = conn.execute(
        "SELECT * FROM entries WHERE user_id=? AND date=?", (user_id, date)
    ).fetchone()
    if row is None:
        conn.execute(
            "INSERT INTO entries (user_id, date) VALUES (?, ?)", (user_id, date)
        )
        conn.commit()
        row = conn.execute(
            "SELECT * FROM entries WHERE user_id=? AND date=?", (user_id, date)
        ).fetchone()
    conn.close()
    return row


def toggle_habit(user_id, date, habit):
    if habit not in HABIT_KEYS:
        return
    get_entry(user_id, date)
    conn = sqlite3.connect(DB)
    val = conn.execute(
        f"SELECT {habit} FROM entries WHERE user_id=? AND date=?", (user_id, date)
    ).fetchone()[0]
    conn.execute(
        f"UPDATE entries SET {habit}=? WHERE user_id=? AND date=?",
        (0 if val else 1, user_id, date),
    )
    conn.commit()
    conn.close()


def save_comment(user_id, date, text):
    get_entry(user_id, date)
    conn = sqlite3.connect(DB)
    conn.execute(
        "UPDATE entries SET comment=? WHERE user_id=? AND date=?",
        (text, user_id, date),
    )
    conn.commit()
    conn.close()


# ---------------------- ВСПОМОГАТЕЛЬНОЕ ----------------------
def today_str():
    return datetime.datetime.now(TZ).strftime("%Y-%m-%d")


def pretty_date(date_iso):
    d = datetime.date.fromisoformat(date_iso)
    return d.strftime("%d.%m.%Y")


def build_keyboard(user_id, date):
    entry = get_entry(user_id, date)
    buttons = []
    for key, label, _ in HABITS:
        mark = "✅" if entry[key] else "⬛️"
        buttons.append([InlineKeyboardButton(
            f"{mark} {label}", callback_data=f"toggle|{date}|{key}"
        )])
    buttons.append([InlineKeyboardButton(
        "💬 Комментарий к дню", callback_data=f"comment|{date}"
    )])
    buttons.append([InlineKeyboardButton(
        "📊 Отчёт за месяц", callback_data="month|now"
    )])
    return InlineKeyboardMarkup(buttons)


def today_text(date):
    return (
        f"📋 Отчёт за {pretty_date(date)}\n\n"
        "Нажимай на пункт, чтобы поставить или убрать галочку 👇"
    )


def build_month_report(user_id, year, month):
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    rows = conn.execute(
        "SELECT * FROM entries WHERE user_id=? AND date LIKE ? ORDER BY date",
        (user_id, f"{year:04d}-{month:02d}-%"),
    ).fetchall()
    conn.close()

    head = f"📊 Отчёт за {MONTHS_RU[month]} {year}\n"
    legend = "Порядок: " + " ".join(h[2] for h in HABITS) + "\n"
    by_date = {r["date"]: r for r in rows}

    today = datetime.datetime.now(TZ).date()
    days_in_month = calendar.monthrange(year, month)[1]
    last_day = days_in_month
    if year == today.year and month == today.month:
        last_day = today.day

    lines = []
    totals = {k: 0 for k in HABIT_KEYS}
    missed_block = []

    for day in range(1, last_day + 1):
        date_iso = f"{year:04d}-{month:02d}-{day:02d}"
        r = by_date.get(date_iso)
        marks = ""
        any_missed = False
        for key, _, _ in HABITS:
            done = bool(r[key]) if r else False
            marks += "✅" if done else "⬛️"
            if done:
                totals[key] += 1
            else:
                any_missed = True
        comment = (r["comment"] if r else "") or ""
        line = f"{day:02d} {marks}"
        if comment:
            line += f"  💬 {comment}"
        lines.append(line)
        if any_missed:
            miss_names = [lbl for (key, lbl, _) in HABITS if not (r and r[key])]
            mb = f"• {day:02d}.{month:02d} — пропуск: " + ", ".join(miss_names)
            if comment:
                mb += f"\n   💬 {comment}"
            missed_block.append(mb)

    stats = "📈 Выполнено дней:\n"
    for key, lbl, _ in HABITS:
        stats += f"   {lbl}: {totals[key]} / {last_day}\n"

    body = head + legend + "\n" + "\n".join(lines) + "\n\n" + stats

    if missed_block:
        body += "\n⚠️ Дни с пропусками:\n" + "\n".join(missed_block)
    else:
        body += "\n🎉 Пропусков нет, машааллах!"

    return body


def month_nav_keyboard(year, month):
    prev_y, prev_m = (year - 1, 12) if month == 1 else (year, month - 1)
    next_y, next_m = (year + 1, 1) if month == 12 else (year, month + 1)
    return InlineKeyboardMarkup([[
        InlineKeyboardButton("◀️", callback_data=f"month|{prev_y}-{prev_m}"),
        InlineKeyboardButton("Сегодня", callback_data="today|now"),
        InlineKeyboardButton("▶️", callback_data=f"month|{next_y}-{next_m}"),
    ]])


# ---------------------- ХЭНДЛЕРЫ ----------------------
async def cmd_start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    register_user(update.effective_user.id)
    text = (
        "Ассаламу алейкум! 🌙\n\n"
        "Я помогу тебе вести ежедневный отчёт:\n"
        + "\n".join(f"  {h[1]}" for h in HABITS) +
        "\n\nКаждый день ставь галочки, при пропуске можешь написать комментарий.\n"
        "Раз в месяц смотри отчёт.\n\n"
        "Команды:\n"
        "/today — отметить сегодняшний день\n"
        "/month — отчёт за текущий месяц\n\n"
        f"Каждый вечер в {REMIND_HOUR:02d}:{REMIND_MINUTE:02d} буду напоминать."
    )
    await update.message.reply_text(text)
    date = today_str()
    await update.message.reply_text(
        today_text(date), reply_markup=build_keyboard(update.effective_user.id, date)
    )


async def cmd_today(update: Update, context: ContextTypes.DEFAULT_TYPE):
    register_user(update.effective_user.id)
    date = today_str()
    await update.message.reply_text(
        today_text(date), reply_markup=build_keyboard(update.effective_user.id, date)
    )


async def cmd_month(update: Update, context: ContextTypes.DEFAULT_TYPE):
    now = datetime.datetime.now(TZ)
    text = build_month_report(update.effective_user.id, now.year, now.month)
    await update.message.reply_text(
        text, reply_markup=month_nav_keyboard(now.year, now.month)
    )


async def on_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    user_id = query.from_user.id
    data = query.data
    await query.answer()

    if data.startswith("toggle|"):
        _, date, habit = data.split("|")
        toggle_habit(user_id, date, habit)
        await query.edit_message_text(
            today_text(date), reply_markup=build_keyboard(user_id, date)
        )

    elif data.startswith("comment|"):
        _, date = data.split("|")
        context.user_data["awaiting_comment"] = date
        await query.message.reply_text(
            f"✏️ Напиши комментарий к {pretty_date(date)} "
            "(например, причину пропуска). Просто отправь текст сообщением."
        )

    elif data.startswith("month|"):
        _, arg = data.split("|")
        if arg == "now":
            now = datetime.datetime.now(TZ)
            year, month = now.year, now.month
        else:
            year, month = map(int, arg.split("-"))
        text = build_month_report(user_id, year, month)
        await query.edit_message_text(
            text, reply_markup=month_nav_keyboard(year, month)
        )

    elif data.startswith("today|"):
        date = today_str()
        await query.edit_message_text(
            today_text(date), reply_markup=build_keyboard(user_id, date)
        )


async def on_text(update: Update, context: ContextTypes.DEFAULT_TYPE):
    date = context.user_data.pop("awaiting_comment", None)
    if date:
        save_comment(update.effective_user.id, date, update.message.text.strip())
        await update.message.reply_text(
            f"✅ Комментарий к {pretty_date(date)} сохранён.",
            reply_markup=build_keyboard(update.effective_user.id, date),
        )
    else:
        await update.message.reply_text(
            "Используй /today чтобы отметить день или /month для отчёта."
        )


async def send_daily_reminder(context: ContextTypes.DEFAULT_TYPE):
    date = today_str()
    for user_id in all_users():
        try:
            await context.bot.send_message(
                user_id,
                "🌙 Время отметить сегодняшний отчёт:\n\n" + today_text(date),
                reply_markup=build_keyboard(user_id, date),
            )
        except Exception:
            pass


# ---------------------- HTTP-СЕРВЕР (для Render) ----------------------
class _HealthHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"OK")
    def do_HEAD(self):
        self.send_response(200)
        self.end_headers()
    def log_message(self, *args):
        pass

def start_health_server():
    port = int(os.environ.get("PORT", 8080))
    server = HTTPServer(("0.0.0.0", port), _HealthHandler)
    threading.Thread(target=server.serve_forever, daemon=True).start()


# ---------------------- ЗАПУСК ----------------------
async def run_bot():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", cmd_start))
    app.add_handler(CommandHandler("today", cmd_today))
    app.add_handler(CommandHandler("month", cmd_month))
    app.add_handler(CallbackQueryHandler(on_callback))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, on_text))

    if app.job_queue is not None:
        app.job_queue.run_daily(
            send_daily_reminder,
            time=datetime.time(hour=REMIND_HOUR, minute=REMIND_MINUTE, tzinfo=TZ),
        )

    async with app:
        await app.start()
        await app.updater.start_polling(drop_pending_updates=True)
        print("Bot started. Press Ctrl+C to stop.", flush=True)
        await asyncio.Event().wait()


def main():
    init_db()
    start_health_server()
    while True:
        try:
            asyncio.run(run_bot())
            break
        except Exception as e:
            print(f"Bot crashed: {e}. Restarting in 65s...", flush=True)
            time.sleep(65)


if __name__ == "__main__":
    main()
