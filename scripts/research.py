"""Project case studies and the publication index, built from the same paper records."""

from html import escape


TOPICS = (
    ('cloud', 'Cloud and edge systems', ('idynamics', 'trade', 'adascale', 'taxonomy', 'enbeats')),
    ('ai', 'AI and geospatial data', ('agentfair',)),
    ('telecom', 'Telecommunications', ('lbnn', 'dcsa')),
    ('finance', 'Financial machine learning', ('spfd', 'gan')),
    ('robotics', 'Robotics and speech', ('nao',)),
)


def link(url, label):
    return f'<a href="{escape(url, quote=True)}">{escape(label)}</a>'


def paper_links(paper):
    label = 'Read preprint' if paper['status'] == 'Preprint' else 'Read paper'
    links = [link(paper['paper'], label)]
    if paper.get('pdf'):
        links.append(link(paper['pdf'], 'Author PDF'))
    if paper.get('preprint'):
        links.append(link(paper['preprint'], 'Open preprint'))
    if paper.get('code'):
        links.append(link(paper['code'], 'Source code'))
    if paper.get('archive'):
        links.append(link(paper['archive'], 'Software archive'))
    return ''.join(links)


def authors(paper):
    return escape(paper['authors']).replace('Ming Chen', '<strong>Ming Chen</strong>')


def figure(paper):
    filename, width, height, alt, caption, source = paper['figure']
    uri = '/assets/figures/' + filename
    return f'''<figure class="rs-figure">
      <a href="{escape(uri)}" aria-label="View full-size figure from {escape(paper['name'])}">
        <img src="{escape(uri)}" alt="{escape(alt)}" width="{width}" height="{height}"></a>
      <figcaption>{escape(caption)} {link(paper['paper'], source + ' in the paper')}</figcaption></figure>'''


def case_page(paper, layout):
    decisions = ''.join(f'<div><h3>{escape(title)}</h3><p>{escape(body)}</p></div>'
                        for title, body in paper['decisions'])
    metadata = (
        ('Research area', paper['tag']), ('Evaluation setting', paper['setup']),
        ('Measurement', paper['measure']), ('Tools and methods', ', '.join(paper['technologies']))
    )
    facts = ''.join(f'<dt>{escape(label)}</dt><dd>{escape(value)}</dd>' for label, value in metadata)
    source = escape(paper['evaluation_source'])
    dashboard = ''
    if paper.get('screenshot'):
        url = escape(paper['screenshot'])
        dashboard = f'''<figure class="rs-dashboard"><a href="{url}" aria-label="View full-size dashboard">
            <img loading="lazy" width="2714" height="1480" src="{url}"
            alt="AgentFAIR dashboard displaying the evidence and scores for one dataset"></a>
            <figcaption>The public dashboard displays the score and evidence for one dataset.
            {link(paper['code'], 'Dashboard source')}</figcaption></figure>'''
    body = f'''<main id="main" class="research-page"><header class="rs-hero">
      <div class="container"><nav aria-label="Breadcrumb" class="rs-breadcrumb">
      {link('/#work', 'Selected work')}<span aria-hidden="true">/</span>{escape(paper['tag'])}</nav>
      <div class="rs-case-intro"><div><p class="rs-meta">{escape(paper['venue'])} · {escape(paper['name'])}</p>
      <h1>{escape(paper['title'])}</h1><p class="rs-intro">{escape(paper['summary'])}</p>
      <div class="rs-links">{paper_links(paper)}</div></div>{figure(paper)}</div></div></header>
      <div class="container rs-case-grid"><aside class="rs-facts" aria-label="Study details">
        <dl>{facts}</dl></aside>
      <article class="rs-article"><section><h2 id="problem">The problem</h2><p>{escape(paper['problem'])}</p></section>
        <section><h2 id="contribution">My contribution</h2><p>{escape(paper['contribution'])}</p>
        </section>
        <section><h2 id="decisions">Design decisions</h2><div class="rs-decisions">{decisions}</div></section>
        <section><h2 id="evaluation">Evaluation</h2><p>{escape(paper['result'])}</p>
        <p class="rs-evidence">{link(paper['paper'], 'Evaluation in the paper')} · {source}</p>
        {dashboard}</section>
        <section><h2 id="limitations">Scope of the results</h2><p>{escape(paper['limitation'])}</p></section>
        <section class="rs-source"><h2 id="resources">Paper and resources</h2>
        <p class="rs-paper-title">{escape(paper['paper_title'])}</p><p>{authors(paper)}</p>
        <p class="rs-evidence">{escape(paper['venue'])} · {escape(paper['status'])}</p>
        <div class="rs-links">{paper_links(paper)}</div><div class="rs-back">
        {link('/publications/#' + paper['id'], 'Publication and citation')}{link('/#work', 'More work')}</div>
        </section></article></div></main>'''
    return layout(paper['name'], paper['summary'], body, 'work')


def publication_row(paper):
    case = link(paper['case_url'], 'Project details') if paper.get('case_url') else ''
    author_note = ' · Equal contributions. Ming Chen is corresponding author.' if paper['id'] == 'agentfair' else ''
    tag = 'Preprint' if paper['status'] == 'Preprint' else 'Peer reviewed'
    cite_id = 'cite-' + paper['id']
    return f'''<article id="{escape(paper['id'])}" class="rs-pub">
      <p class="rs-pub-meta">{escape(paper['venue'])} <span>·</span> {tag}</p>
      <h3>{link(paper['paper'], paper['paper_title'])}</h3>
      <p class="rs-authors">{authors(paper)}{author_note}</p>
      <p class="rs-pub-summary">{escape(paper['featured_text'])}</p>
      <div class="rs-links">{case}{paper_links(paper)}</div>
      <details class="rs-citation"><summary>BibTeX</summary><pre id="{cite_id}">{escape(paper['bibtex'])}</pre>
      <button type="button" data-copy-citation="{cite_id}" aria-label="Copy citation for {escape(paper['name'])}">Copy citation</button>
      </details></article>'''


def publication_page(data, papers, layout):
    topics = []
    contents = []
    for anchor, name, ids in TOPICS:
        topics.append(link('#topic-' + anchor, name))
        rows = ''.join(publication_row(papers[paper_id]) for paper_id in ids)
        contents.append(f'<section class="rs-topic" aria-labelledby="topic-{anchor}"><h2 id="topic-{anchor}">{name}</h2>{rows}</section>')
    thesis = data['thesis']
    topics.append(link('#thesis', 'PhD thesis'))
    thesis_links = link(thesis['url'], 'University record') + link(thesis['pdf'], 'Thesis PDF')
    body = f'''<main id="main" class="research-page"><header class="rs-hero"><div class="container">
      <p class="rs-meta">Research</p><h1>Publications</h1>
      <p class="rs-intro">Papers, preprints and my doctoral thesis, from speech interaction for robots to scheduling microservices and evaluating geospatial data.</p>
      <div class="rs-links">{link(data['scholar'], 'Google Scholar')}{link(data['orcid'], 'ORCID')}</div>
      </div></header><div class="container rs-library"><nav class="rs-topic-nav" aria-label="Publication topics">
      <h2>Browse by topic</h2>{''.join(topics)}</nav><div class="rs-records">{''.join(contents)}
      <section class="rs-topic rs-thesis" aria-labelledby="thesis"><h2 id="thesis">PhD thesis</h2>
      <p class="rs-pub-meta">{escape(thesis['institution'])} · December {escape(thesis['year'])}</p>
      <h3>{link(thesis['url'], thesis['title'])}</h3><p class="rs-authors"><strong>Ming Chen</strong></p>
      <p class="rs-pub-summary">{escape(thesis['summary'])}</p><div class="rs-links">{thesis_links}</div>
      </section></div></div></main>'''
    return layout('Publications', 'Papers, preprints and doctoral thesis by Ming Chen in cloud systems, AI, telecom, financial machine learning and robotics.', body, 'publications')


def write_research(write_page, layout, data):
    records = data['projects'] + data['additional_preprints'] + data['earlier_publications']
    papers = {paper['id']: paper for paper in records}
    for paper in records:
        if paper.get('case_url'):
            write_page(paper['case_url'].strip('/') + '/index.html', case_page(paper, layout))
    write_page('publications/index.html', publication_page(data, papers, layout))
