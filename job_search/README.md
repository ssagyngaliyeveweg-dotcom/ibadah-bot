# Job search automation (Prague)

Tools for the daily vacancy search, tailored resumes and jobs.cz / prace.cz applications.

Restore into the working path the scripts expect:

    S=/tmp/claude-0/s/703186887634/scratchpad
    mkdir -p $S && cp -r job_search/tools job_search/pw job_search/data job_search/img $S/ && mkdir -p $S/det $S/ext

- tools/jobs1d.py "<query>"... -> data/list_1d.json (jobs.cz, last 24h, Praha)
- tools/prace.py <out.json> "<query>"... -> prace.cz listing
- tools/det.py <ids> -> det/<id>.txt (size 0 = external application)
- tools/cv_base.py with VACS=vacsN.py OUTDIR=... -> DOCX resumes; soffice converts to PDF
- pw/apply_cv.js (jobs.cz /jof/<id>/) and pw/apply_prace.js (prace.cz form) submit with CV-attached check
- data/applied_ids.txt: every vacancy id already applied to
