# Tracking hub

One folder or private repo per owner that checks their websites every day and keeps the history. To start one, copy seo-report-page's `assets/hub/`. Keep real readings in a **private** repo. Run `git pull --rebase` first: the daily job saves there.

- `python tracker/check.py <site>`: site check. GitHub already runs it daily; run it by hand only after a release.
- `python tracker/record.py <site> search|ai|outcome`: save a reading from JSON on stdin. It refuses impossible or duplicate rows. `--correct` replaces a wrong row and keeps the old one.
- `python tracker/report.py <site>`: build the report page with the two-road explanation.
- `sites/<site>/site.json`: pages, robots and the fixed AI questions. Do not reword a question; that breaks the trend. Add a new id instead.
- `sites/<site>/actions.json`: next steps, with owner and finish line.
- Weekly steps: `docs/WEEKLY-RUN.md` in the repo.

Never put keys, customer names, messages or raw private exports in the repo. The daily job proves that our rules let robots in; it does not prove that a robot came.
