# Ming Chen’s portfolio

The source for [mingchen-github.github.io](https://mingchen-github.github.io/) includes Ming’s research, professional experience, writing, and CV.

## Build and preview

Run these commands from the repository root with Python 3.9 or later.

```sh
python3 scripts/build.py
python3 scripts/check.py
python3 -m http.server 8000 --directory dist
```

Open http://localhost:8000. Pushing to `main` triggers the existing GitHub Pages workflow, which builds, checks, and publishes `dist/`.

## Edit the site

- Update roles, projects, paper records, evidence, teaching, and profile links in `src/content.json`.
- Edit shared navigation, homepage selections, and About in `scripts/build.py`. Research and career page templates are in `scripts/research.py` and `scripts/career.py`. The Mainrun case study and its homepage description are in `scripts/mainrun.py`.
- Add a Blog post as an HTML fragment in `src/blog/` and an entry in `src/blog/posts.json`. The Blog groups posts by their category. Legacy Notes URLs are generated for entries with `legacy_note`.
- Edit the Off duty categories in `scripts/writing.py`. To add a photo album, add the images under `src/static/galleries/` and an album in `src/galleries.json` with its title and photos. Each photo has a site-relative `src` under `/assets/galleries/`, alt text, a caption, and its width and height.
- Put research figures in `src/static/figures/` and record their source, caption, and dimensions with the paper. The homepage portrait comes from Ming's self-profile in the [2024 CLOUDS Lab annual report, page 17](https://clouds.cis.unimelb.edu.au/reports/CLOUDS-Lab-AnnualReport2024.pdf#page=17).
- Refresh the downloadable PDF with `python3 scripts/make_assets.py` (requires ReportLab). Ordinary builds use the included PDF.
