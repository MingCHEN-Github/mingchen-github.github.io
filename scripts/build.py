#!/usr/bin/env python3
"""Build Ming Chen's portfolio with Python's standard library."""
import html
import json
import shutil
import tempfile
from pathlib import Path
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
OUT = ROOT / "dist"
DATA = json.loads((SRC / "content.json").read_text())
DESCRIPTION = "Ming Chen leads data science for HOPE Ring at CyterX and researches cloud systems, applied machine learning and robotics in Melbourne."
NAV = [
    ("work", "/#work", "Work"), ("experience", "/experience/", "Experience"),
    ("publications", "/publications/", "Publications"), ("blog", "/blog/", "Blog"),
    ("about", "/about/", "About"), ("cv", "/cv/", "CV"),
]
TOPICS = [
    ("all", "All work"), ("wearables", "Wearables"), ("systems", "Cloud systems"),
    ("ai", "AI & data"), ("robotics", "Robotics"),
]


def esc(text):
    return html.escape(str(text), quote=True)


def nav(active):
    items = []
    for key, url, name in NAV:
        current = ' aria-current="page"' if active == key else ""
        cls = ' class="cv-nav"' if key == "cv" else ""
        items.append(f'<a href="{url}"{cls}{current}>{name}</a>')
    return f"""
    <a class="skip-link" href="#main">Skip to content</a>
    <header class="site-header"><div class="container header-inner">
      <a class="home-brand" href="/" aria-label="Ming Chen homepage"><span class="monogram" aria-hidden="true">mc</span>Ming Chen</a>
      <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="primary-navigation">Menu</button>
      <nav class="nav-links" id="primary-navigation" aria-label="Main navigation">{''.join(items)}</nav>
    </div></header>"""


def footer():
    return f"""
    <footer class="site-footer"><div class="container footer-wrap">
      <div><a class="footer-name" href="/">Ming Chen</a><span class="footer-place">Melbourne, Australia</span></div>
      <nav aria-label="Contact and profiles"><a href="mailto:{esc(DATA['email'])}">Email</a>
      <a href="{esc(DATA['github'])}">GitHub</a><a href="{esc(DATA['linkedin'])}">LinkedIn</a>
      <a href="{esc(DATA['scholar'])}">Google Scholar</a><a href="/off-duty/">Off duty</a></nav>
    </div></footer>"""


def layout(title, description, body, active="", contact=True):
    name = title + " | Ming Chen" if title else "Ming Chen | Data scientist & systems researcher"
    profile = {
        "@context": "https://schema.org", "@type": "Person", "name": "Ming Chen",
        "url": DATA["site_url"], "jobTitle": "Lead Data Scientist",
        "worksFor": {"@type": "Organization", "name": "CyterX"},
        "sameAs": [DATA[k] for k in ("github", "linkedin", "scholar", "orcid")],
        "alumniOf": {"@type": "CollegeOrUniversity", "name": "The University of Melbourne"},
    }
    css = ['styles', 'portfolio']
    if active == "blog" or active == "off-duty":
        css.append('writing')
    if active in ("work", "publications"):
        css.append('research')
    if active in ("experience", "cv"):
        css.append('career')
    sheets = ''.join(f'<link rel="stylesheet" href="/assets/{key}.css">' for key in css if (SRC/f'{key}.css').is_file())
    return f"""<!doctype html>
<html lang="en-AU"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(name)}</title><meta name="description" content="{esc(description)}">
<meta name="theme-color" content="#253eab"><meta property="og:title" content="{esc(name)}">
<meta property="og:description" content="{esc(description)}"><meta property="og:type" content="website">
<meta property="og:image" content="{esc(DATA['site_url'])}/assets/social-preview.png">
<meta name="twitter:card" content="summary_large_image"><link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
{sheets}<script src="/assets/app.js" defer></script>
<script type="application/ld+json">{json.dumps(profile, ensure_ascii=False)}</script></head>
<body>{nav(active)}{body}{footer()}</body></html>"""


def poster():
    return """
    <figure class="portrait-poster">
      <div class="court-print" aria-hidden="true"><i></i><b></b></div>
      <div class="portrait-mat"><img fetchpriority="high" src="/assets/ming-chen-tennis.jpg"
        width="353" height="480" alt="Ming Chen holding a racket on a tennis court"></div>
    </figure>"""


def hero():
    return f"""
    <section class="intro"><div class="container intro-grid">
      <div class="intro-copy"><p class="location"><span aria-hidden="true"></span>Melbourne, Australia</p>
        <h1>Ming Chen<span>.</span></h1><p class="intro-role">Data scientist &amp; <br>systems researcher.</p>
        <p class="intro-text">I’m the Lead Data Scientist for <a href="/projects/hope-ring/">HOPE Ring at CyterX</a>.
        My PhD at the University of Melbourne explored how to keep cloud services responsive as demand and network conditions change.</p>
        <div class="intro-actions"><a class="button button-primary" href="#work">Explore my work</a>
        <a class="intro-cv" href="/cv/">View CV</a></div>
      </div>{poster()}
    </div></section>"""


def featured_work():
    from mainrun import MAINRUN_CARD

    papers = {paper['id']: paper for key in ('projects', 'additional_preprints', 'earlier_publications')
              for paper in DATA[key]}

    def paper_card(key, topics, title, description, url=None, meta=None):
        paper = papers[key]
        filename, width, height, alt = paper['figure'][:4]
        return dict(area=topics, url=url or paper['case_url'], meta=meta or paper['venue'],
                    title=title, summary=description, image=paper.get('thumbnail', '/assets/figures/' + filename),
                    width=width, height=height, alt=alt)

    hope_art = ('<div class="hope-art" role="img" aria-label="Illustration of a ring and a motion signal">'
                '<span class="hope-device"><i></i></span><div class="signal-path">'
                + '<b></b>' * 15 + '</div></div>')
    cards = [
        dict(area='wearables', url='/projects/hope-ring/', meta='CyterX · In development', title='HOPE Ring',
             summary='I customise ring firmware, build the dashboard, iOS app and backend, and evaluate fall detection.', art=hope_art),
        paper_card('idynamics', 'systems', 'iDynamics', 'An emulation framework for comparing microservice schedulers under repeatable conditions on a 46-node Kubernetes testbed.'),
        MAINRUN_CARD,
        paper_card('trade', 'systems', 'TraDE', 'A Kubernetes scheduler that uses service traffic and network delay to choose where each microservice should run.'),
        paper_card('agentfair', 'ai', 'AgentFAIR', 'An agent workflow that checks geospatial metadata against 13 FAIR criteria and records the evidence behind each assessment.'),
        paper_card('adascale', 'systems', 'AdaScale', 'A controller that decides how many service replicas to run and where to place them as demand and network delay change.'),
        paper_card('enbeats', 'systems ai', 'EN-Beats', 'An ensemble model that forecasts CPU, memory and other resource demands ten minutes ahead using cloud workload traces.'),
        paper_card('taxonomy', 'systems', 'Adaptive microservice management', 'A survey of 84 systems and 13 evaluation artefacts, organised by what changes each system detects, how it responds and how it was tested.', '/publications/#taxonomy'),
        paper_card('dcsa', 'ai', 'Telecom network analytics', 'At SIAT, I worked with telecommunications partners on alarm prediction and changes in core-network state.', '/experience/#telecom', 'SIAT · Industry R&D'),
        paper_card('gan', 'ai', 'Financial risk modelling', 'Two industry studies examined fraud detection with sparse labels and financial behaviour prediction with imbalanced data.', '/publications/#topic-finance', 'SIAT · Industry R&D'),
        dict(area='robotics', title='Cloud robotics', meta='SIAT · Systems integration', url='/experience/#robotics',
             summary='I connected multiple ROS robots to a central server that fused their sensor observations into a shared map.',
             image='/assets/figures/cloud-robotics-workflow.svg', width=560, height=248,
             alt='Workflow diagram showing two robots sending observations to a shared mapping server.'),
        paper_card('nao', 'robotics ai', 'Dialect speech for NAO', 'A speech interface that lets a person trigger robot behaviours with six spoken commands.'),
    ]
    items = []
    for card in cards:
        if 'art' in card:
            media = card['art']
        else:
            media = (f'<img src="{esc(card["image"])}" width="{card["width"]}" height="{card["height"]}" '
                     f'alt="{esc(card["alt"])}" loading="lazy" decoding="async">')
        items.append(f'''<article class="work-feature" data-project-area="{esc(card['area'])}"><a href="{esc(card['url'])}">
          <div class="work-image">{media}</div>
          <div class="feature-content"><p class="work-meta">{esc(card['meta'])}</p><h3>{esc(card['title'])}</h3>
          <p class="work-desc">{esc(card['summary'])}</p></div></a></article>''')
    return ''.join(items)


def home():
    filters = ''.join(f'<button type="button" data-filter="{key}" aria-pressed="{str(key=="all").lower()}">{label}</button>' for key, label in TOPICS)
    return layout("", DESCRIPTION, f"""<main id="main">{hero()}
    <section id="work" class="work-section portfolio-section"><div class="container">
      <div class="portfolio-head"><h2>Selected work</h2><a class="section-link" href="/experience/">Full experience</a></div>
      <div class="topic-filters" hidden role="group" aria-label="Filter work by topic">{filters}</div>
      <span class="sr-only" id="filter-status" role="status"></span>
      <div class="feature-grid">{featured_work()}</div>
    <aside class="partner-strip"><div><h3>Industry project supervision</h3>
      <p>I’ve supervised 10 University of Melbourne projects involving about 50 postgraduate students, with partners including AURIN, John Holland and Lithodat.</p></div>
      <a class="section-link" href="/experience/#partners">Explore the collaborations</a></aside>
    </div></section>
    <section class="portfolio-section home-reading"><div class="container reading-grid">
    <div><h2>From the blog</h2><a class="section-link" href="/blog/">All writing</a></div><div>
    <a class="reading-link" href="/blog/traffic-aware-placement/"><span class="work-meta">Microservices · Scheduling</span><h3>Why traffic volume alone cannot guide service placement</h3></a>
    <a class="reading-link" href="/blog/reproducible-scheduling-experiments/"><span class="work-meta">Systems · Experimentation</span><h3>Designing a repeatable microservice scheduling experiment</h3></a>
    </div></div></section></main>""")


def about():
    recognitions = ''.join(f'<li><span>{esc(item["year"])}</span><div><strong>{esc(item["title"])}</strong><p>{esc(item["context"])}</p></div></li>' for item in DATA['recognition'])
    return layout("About", "Ming Chen’s path from robotics and telecom research in Shenzhen to cloud systems, teaching and wearable sensing in Melbourne.", f"""
    <main id="main"><section class="page-hero"><div class="container"><p class="eyebrow">About</p>
    <h1>From Shenzhen<br>to Melbourne.</h1><p class="lead">I’m Ming, a data scientist and systems researcher. I started out making robots listen and share maps. Today I work on a ring that senses motion.</p></div></section>
    <div class="container about-layout"><aside class="about-facts"><h2>Ming Chen</h2>
    <p>Lead Data Scientist, CyterX<br>Melbourne, Australia</p><a class="button button-primary" href="/cv/">View CV</a>
    <a class="section-link" href="mailto:{esc(DATA['email'])}">Get in touch</a></aside>
    <article class="prose about-copy">
    <h2 id="research-interests">From sensors to systems</h2><p>As an engineering student at Hunan University, I worked on dialect speech interaction with a NAO robot. At the Shenzhen Institutes of Advanced Technology, Chinese Academy of Sciences, I connected ROS robots to a server that fused their sensor data into a shared map.</p>
    <p>I went on to lead telecommunications and smart-finance R&amp;D projects at SIAT. Working with operators meant interpreting alarms and network measurements alongside the people responsible for those systems.</p>
    <h2>Doctoral research</h2><p>At the University of Melbourne’s qCLOUDS Lab, I studied microservices under changing workloads and network conditions. My work moved from forecasting resource demand to deciding where services should run and building experiments that could replay those changes.</p>
    <p>My PhD was supervised by Rajkumar Buyya, Maria Rodriguez Read and Muhammed Tawfiqul Islam.</p><p><a href="/publications/">Read the papers and thesis</a></p>
    <h2>Work in Melbourne</h2><p>At CyterX I lead data science for HOPE Ring, working across firmware, sensor capture, the iOS app and backend services to develop and evaluate fall detection. I also teach at Monash University and supervise industry-partner data science projects at the University of Melbourne.</p>
    <p><a href="/experience/">Career, teaching and collaborations</a></p>
    <h2>Education</h2><dl class="degrees"><dt>PhD in Engineering and IT (Computer Science)</dt><dd>University of Melbourne · 2022–2026</dd><dt>BEng (Hons) in Intelligence Science and Technology</dt><dd>Hunan University · 2012–2016</dd></dl>
    <h2>Selected recognition</h2><ul class="honours">{recognitions}</ul>
    <h2>Outside work</h2><p>I enjoy tennis, table tennis, pool and running. There’s an <a href="/off-duty/">Off duty collection</a> for poetry, photography and puzzles.</p>
    </article></div></main>""", "about")


def build(target):
    from career import write_career
    from mainrun import mainrun_page
    from research import write_research
    from writing import write_writing

    pages = []

    def write_page(relative, content):
        path = target / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
        if path.name == "index.html" and not relative.startswith("notes/"):
            pages.append("/" + relative.removesuffix("index.html"))

    assets = target / "assets"
    assets.mkdir()
    for path in (SRC / "static").iterdir():
        if path.name == "ming-chen-cv.pdf":
            downloads = target / "downloads"
            downloads.mkdir(exist_ok=True)
            shutil.copy2(path, downloads / path.name)
        elif path.is_dir():
            shutil.copytree(path, assets / path.name)
        else:
            shutil.copy2(path, assets / path.name)
    for path in [*SRC.glob("*.css"), SRC / "app.js", SRC / "content.json"]:
        shutil.copy2(path, assets / path.name)
    write_page("index.html", home())
    write_page("about/index.html", about())
    write_research(write_page, layout, DATA)
    write_career(write_page, layout, DATA)
    write_page("engineering/reproducible-training/index.html", mainrun_page(layout))
    write_writing(write_page, layout)
    write_page("404.html", layout("Page not found", "Find your way back to Ming Chen’s portfolio.", """
        <main id="main"><section class="page-hero"><div class="container"><p class="eyebrow">404</p><h1>Page not found.</h1>
        <p class="lead">The page may have moved. Browse the work index or find an article in the blog.</p><div class="button-row">
        <a class="button button-primary" href="/#work">Selected work</a><a class="button" href="/blog/">Blog</a></div></div></section></main>"""))
    root = ElementTree.Element('urlset', xmlns='http://www.sitemaps.org/schemas/sitemap/0.9')
    for url in sorted(pages):
        ElementTree.SubElement(ElementTree.SubElement(root, 'url'), 'loc').text = DATA['site_url'] + url
    ElementTree.ElementTree(root).write(target / "sitemap.xml", encoding="utf-8", xml_declaration=True)
    write_page("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {DATA['site_url']}/sitemap.xml\n")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory(dir=ROOT) as tmp:
        target = Path(tmp)
        build(target)
        OUT.mkdir(exist_ok=True)
        shutil.copytree(target, OUT, dirs_exist_ok=True)
        for path in OUT.rglob("*"):
            if path.is_file() and not (target / path.relative_to(OUT)).exists():
                path.unlink()
    print(f"Built {sum(1 for _ in OUT.rglob('*.html'))} pages in {OUT}")
