"""Build the Blog, its legacy Notes routes and the Off duty collection."""

import json
from datetime import datetime
from html import escape
from pathlib import Path


SOURCE = Path(__file__).resolve().parents[1] / "src"
BLOG = SOURCE / "blog"


def month_label(date):
    # The original articles record their month of publication.
    return f'<time datetime="{escape(date)}">{datetime.strptime(date, "%Y-%m"):%B %Y}</time>'


def blog_index(posts):
    categories = dict.fromkeys(post["category"] for post in posts)
    sections = []
    for category in categories:
        entries = []
        for post in posts:
            if post["category"] == category:
                entries.append(f"""
                    <li class="blog-entry">
                        <div class="writing-meta">{month_label(post["published"])}<span>{escape(post["topic"])}</span></div>
                        <div>
                            <h3><a href="/blog/{escape(post["slug"])}/">{escape(post["title"])}</a></h3>
                            <p>{escape(post["summary"])}</p>
                        </div>
                    </li>""")
        sections.append(f"""
            <section class="blog-group">
                <h2>{escape(category)}</h2>
                <ul class="blog-list">{''.join(entries)}</ul>
            </section>""")
    return f"""
        <main id="main" class="writing-page">
            <div class="page-hero"><div class="container">
                <h1>Blog</h1>
                <p class="lead">The first entries come from my research on cloud systems.
                    This is also a home for travel journals and notes on books.</p>
            </div></div>
            <div class="page-body"><div class="container">{''.join(sections)}</div></div>
        </main>"""


def blog_article(post):
    body = (BLOG / (post["slug"] + ".html")).read_text(encoding="utf-8")
    revised = f' · Revised {month_label(post["revised"])}' if post.get("revised") else ""
    return f"""
        <main id="main" class="writing-page">
            <article class="blog-article container">
                <header>
                    <nav class="writing-crumb" aria-label="Breadcrumb"><a href="/blog/">Blog</a>
                        <span aria-hidden="true"> / </span>{escape(post["category"])}</nav>
                    <h1>{escape(post["title"])}</h1>
                    <p class="lead">{escape(post["summary"])}</p>
                    <p class="writing-byline">Ming Chen · {month_label(post["published"])}{revised}</p>
                </header>
                <div class="prose">{body}</div>
                <footer class="writing-back"><a href="/blog/">All blog posts</a></footer>
            </article>
        </main>"""


def off_duty():
    return """
        <main id="main" class="writing-page">
            <div class="page-hero"><div class="container">
                <h1>Off duty</h1>
                <p class="lead">A little poetry and nonsense for a coffee break.</p>
            </div></div>
            <div class="page-body"><div class="container">
                <figure class="off-duty-poem">
                    <img src="/assets/lear-apulia.gif" width="356" height="161"
                        alt="Edward Lear’s drawing of twenty identical sons in a line and their father offering a plate of buns.">
                    <figcaption>
                        <h2>A limerick by Edward Lear</h2>
                        <blockquote><p>There was an Old Man of Apulia,<br>
                            Whose conduct was very peculiar;<br>
                            He fed twenty sons upon nothing but buns,<br>
                            That whimsical Man of Apulia.</p></blockquote>
                        <p class="writing-source">Verse and drawing from <cite>A Book of Nonsense</cite>,
                            1894 illustrated edition.
                            <a href="https://www.gutenberg.org/files/13646/13646-h/13646-h.htm#rhyme1_32">Read the collection</a></p>
                    </figcaption>
                </figure>
            </div></div>
        </main>"""


def moved_page(path, title, origin):
    target = escape(path)
    label = escape(title)
    return f"""<!doctype html>
<html lang="en-AU"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{label} | Ming Chen</title>
<meta name="description" content="Read {label} on Ming Chen’s blog.">
<link rel="canonical" href="{escape(origin)}{target}">
<meta http-equiv="refresh" content="0;url={target}">
</head><body><main id="main"><h1>{label}</h1><p>This page has moved to the blog.</p>
<a href="{target}">Continue to {label}</a></main></body></html>"""


def write_writing(write_page, layout):
    origin = json.loads((SOURCE / "content.json").read_text(encoding="utf-8"))["site_url"].rstrip("/")
    posts = json.loads((BLOG / "posts.json").read_text(encoding="utf-8"))
    posts.sort(key=lambda post: post["published"], reverse=True)
    write_page("blog/index.html", layout("Blog", "Ming Chen’s writing on technology, starting with cloud systems and repeatable experiments.", blog_index(posts), "blog", contact=False))
    write_page("notes/index.html", moved_page("/blog/", "Blog", origin))
    for post in posts:
        path = "blog/" + post["slug"] + "/"
        write_page(path + "index.html", layout(post["title"], post["summary"], blog_article(post), "blog", contact=False))
        if post.get("legacy_note"):
            write_page("notes/" + post["slug"] + "/index.html", moved_page("/" + path, post["title"], origin))
    write_page("off-duty/index.html", layout("Off duty", "A coffee-break collection of poetry and nonsense.", off_duty(), "off-duty", contact=False))
