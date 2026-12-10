"""Professional experience, HOPE Ring and academic curriculum vitae."""
from html import escape
import re


def link(url, label):
    return f'<a href="{escape(url, quote=True)}">{escape(label)}</a>'


def hero(title, lead, actions='', back=''):
    return f'''<header class="career-hero"><div class="container">
      {back}<h1>{escape(title)}</h1><p>{escape(lead)}</p>{actions}
    </div></header>'''


def jump_links(items):
    return '<nav class="career-jumps" aria-label="On this page">' + ''.join(
        link('#' + anchor, label) for anchor, label in items
    ) + '</nav>'


def role_listing(data, expanded=False):
    related = {
        'wearables': ('/projects/hope-ring/', 'HOPE Ring development'),
        'supervision': ('#partners', 'Supervised partner projects'),
        'monash': ('#teaching', 'Mathematics teaching and unit handbooks'),
        'phd': ('/projects/idynamics/', 'Inside the iDynamics testbed'),
        'telecom': ('/publications/', 'Telecom and finance papers'),
        'robotics': ('/publications/', 'Robotics paper'),
    }
    rows = []
    for item in data['experience']:
        role_id = item['id']
        detail = f'<p>{escape(item["detail"])}</p>' if expanded and role_id != 'supervision' else ''
        more = '<div class="career-related">' + link(*related[role_id]) + '</div>' if expanded else ''
        rows.append(f'''<article class="career-role" id="{escape(role_id)}">
          <div class="career-role-meta"><p>{escape(item['date'])}</p><span>{escape(item['type'])}</span></div>
          <div><h3>{escape(item['role'])}</h3><p class="career-org">{escape(item['organization'])}</p>
          <p>{escape(item['summary'])}</p>{detail}{more}</div></article>''')
    return ''.join(rows)


def teaching_listing(data):
    cards = []
    for item in data['teaching']:
        title = ' '.join(part for part in (item.get('code'),item['course']) if part)
        handbook = link(item['url'], 'Monash unit handbook') if item.get('url') else ''
        cards.append(f'''<article><p class="career-meta">{escape(item['date'])}</p><h3>{escape(title)}</h3>
          <p>{escape(item['role'])} · {escape(item['institution'])}</p><p>{escape(item['summary'])}</p>{handbook}</article>''')
    return '<div class="career-teaching">' + ''.join(cards) + '</div>'


def experience(data):
    nav = jump_links([('career','Career timeline'),('partners','Industry projects'),('teaching','Teaching'),('translation','Research translation')])
    partners = []
    for item in data['collaborations']:
        resource = link(item['link'], item['link_label']) if item.get('link') else ''
        partners.append(f'''<article id="partner-{escape(item['id'])}" class="career-partner">
          <p class="career-meta">{escape(item['partner'])}</p><h3>{escape(item['title'])}</h3>
          <p>{escape(item['work'])}</p>{resource}</article>''')
    return f'''<main id="main" class="career-page">
      {hero('Experience', 'At CyterX I lead data science for HOPE Ring. Earlier, I designed cloud scheduling methods at the University of Melbourne and built telecom analytics and multi-robot systems in Shenzhen.', nav)}
      <div class="container career-content"><section id="career"><h2>Career timeline</h2>{role_listing(data, True)}</section>
      <aside class="career-aside"><h3>Mainrun · Language-model training</h3>
        <p>Across 197 seven-epoch experiments on Hacker News titles, I tested changes to a GPT-style language model and reproduced the selected CUDA run. The study documents the training recipe and the limits of a reused validation set.</p>
        {link('/engineering/reproducible-training/', 'Read the training study')}</aside>
      <section id="partners"><h2>Industry projects I supervised</h2>
        <p class="career-intro">At the University of Melbourne, I helped master’s teams and their partners agree on a question, test candidate methods and hand over a prototype. These are five of the partnerships behind the ten projects.</p>
        <div class="career-partners">{''.join(partners)}</div></section>
      <section id="teaching"><h2>Teaching</h2>{teaching_listing(data)}</section>
      <section id="translation"><h2>Research translation</h2><p>As part of the QuantumVIO team, I took part in CSIRO ON Prime and helped communicate the project's application to potential users. Our team received the Facilitator Prize in 2025.</p>
        <p>{link('https://quantumvio.com/', 'QuantumVIO')}</p></section></div></main>'''


def hope():
    return f'''<main id="main" class="career-page">
      {hero('HOPE Ring', 'A smart ring designed to flag a possible fall and let someone in the wearer’s care circle know to check in.', back='<div class="career-back">'+link('/experience/#wearables','Experience')+' / CyterX</div>')}
      <div class="container career-content career-case">
        <dl class="career-facts"><div><dt>My role</dt><dd>Lead Data Scientist</dd></div><div><dt>Organisation</dt><dd>CyterX Pty Ltd</dd></div>
        <div><dt>Stage</dt><dd>In development</dd></div></dl>
        <section><h2>Reading motion at the hand</h2>
          <p>A dropped ring can register an impact even when nobody has fallen. Everyday hand movements can also produce sharp changes in acceleration. To interpret a possible fall, I look at the motion around the event, whether the ring was being worn and when each sample arrived.</p>
          <p>I customise the firmware and build a Bluetooth dashboard to record accelerometer and gyroscope readings together. During a recording, an observer can label what happened without seeing the detector’s prediction. I can then replay the same motion through different detection methods, compare their results with the observation and inspect what happened when samples went missing.</p></section>
        <section><h2>From the ring to the care circle</h2>
          <dl class="career-workstreams"><div><dt>Ring firmware</dt><dd>Customise the device software so that we can collect the motion signals needed for experiments.</dd></div>
          <div><dt>Dashboard and detection</dt><dd>Build tools to inspect and replay recordings. Compare candidate events with observed motion and check whether timing gaps change the result.</dd></div>
          <div><dt>iOS companion</dt><dd>Develop the native app for the wearer and their family, including check-ins and sharing with the people they choose.</dd></div>
          <div><dt>Backend services</dt><dd>Design and test the services that connect app accounts, invitations and care-circle check-ins.</dd></div></dl></section>
        <section><h2>Current work</h2><p>I’m developing and testing the firmware, dashboard, detection methods, iOS app and backend together. The product site describes the intended wearer and family experience and provides early-access information.</p>
          <p>{link('https://hopering.com.au/', 'Visit the HOPE Ring product site')}</p></section>
      </div></main>'''


def write_career(write_page, layout, data):
    pages = [
        ('experience', 'Experience', 'Ming Chen’s work in wearable sensing, cloud systems, robotics and industry data science, with teaching and supervised partner projects.', experience(data), 'experience'),
        ('projects/hope-ring', 'HOPE Ring', 'Ming Chen’s development work at CyterX across ring firmware, sensor capture, fall detection, the iOS app and backend services.', hope(), 'experience'),
        ('cv', 'Academic curriculum vitae', 'Ming Chen’s professional and research experience, education, publications and teaching. Read the CV online or download the PDF.', cv(data), 'cv'),
    ]
    for path, title, description, body, active in pages:
        write_page(path + '/index.html', layout(title, description, body, active, contact=active != 'cv'))


def publication_groups(data):
    papers = {item['id']:item for item in data['projects'] + data['additional_preprints'] + data['earlier_publications']}
    return [(name,[papers[key] for key in keys]) for name,keys in (
        ('Journal articles',('idynamics','trade')),
        ('Conference papers and proceedings chapters',('enbeats','lbnn','dcsa','spfd','gan','nao')),
        ('Preprints',('adascale','agentfair','taxonomy')))]


def venue_line(item):
    """Compose the citation from the publisher's verified BibTeX record."""
    fields = dict((key.lower(),value) for key,value in re.findall(r'\b(\w+)\s*=\s*\{([^{}]*)\}',item['bibtex']))
    if item['status']=='Preprint':
        return 'arXiv:'+fields['eprint']+' ('+item['year']+')'
    venue = fields.get('journal') or fields['booktitle']
    if 'volume' in fields:
        venue += ', '+fields['volume']+('('+fields['number']+')' if 'number' in fields else '')
    if 'pages' in fields:
        venue += ', pp. '+fields['pages']
    if item['year'] not in venue:
        venue += ' ('+item['year']+')'
    if item['status']=='Early Access':
        venue += ' · Early Access'
    return venue


def cv_publication(item):
    citation_id = 'cite-' + item['id']
    pdf = item.get('local_pdf') or item.get('pdf')
    resources = [(pdf,item['download_label'])] if pdf else []
    if item.get('code'): resources.append((item['code'],'Public code'))
    links = ' · '.join(link(*ref) for ref in resources)
    authors = escape(item['authors']).replace('Ming Chen','<strong>Ming Chen</strong>')
    return f'''<li><p>{authors}. {link(item['paper'],item['paper_title'])}.</p>
        <p class="academic-venue">{escape(venue_line(item))}.</p><div class="career-citation">{links}
        <details><summary>BibTeX</summary><pre id="{escape(citation_id)}">{escape(item['bibtex'])}</pre>
        <button type="button" data-copy-citation="{escape(citation_id)}" aria-label="Copy BibTeX for {escape(item['name'])}">Copy citation</button></details></div></li>'''


def cv_entry(item, extra=''):
    desc=''.join(f'<p>{escape(text)}</p>' for text in item['cv_points'])
    return f'''<article class="academic-entry" id="{escape(item['id']) if 'id' in item else 'degree-'+('phd' if item['role'].startswith('PhD') else 'beng')}">
      <div class="academic-entry-head"><h3>{escape(item['role'])}</h3><span>{escape(item['date'])}</span></div>
      <p class="academic-institution">{escape(item['organization'])}</p>{extra}{desc}</article>'''


def paired_list(rows):
    return '<dl class="academic-list">'+''.join('<div><dt>'+escape(k)+'</dt><dd>'+escape(v)+'</dd></div>' for k,v in rows)+'</dl>'


def cv(data):
    ac=data['academic_cv']; thesis=data['thesis']; roles={r['id']:r for r in data['experience']}
    profile_links=' · '.join(link(data[key],name) for key,name in [('github','GitHub'),('linkedin','LinkedIn'),('scholar','Google Scholar'),('orcid','ORCID')])
    thesis_links=link(thesis['url'],thesis['title'])+' · '+link(thesis.get('local_pdf',thesis['pdf']),'Thesis PDF')
    education=cv_entry(ac['education'][0],'<p><em>'+thesis_links+'</em></p>')+cv_entry(ac['education'][1])
    appointments=cv_entry(roles['supervision'])+cv_entry(roles['monash'])
    research=''.join(cv_entry(roles[k]) for k in ('wearables','phd','telecom','robotics'))
    bibliography=''.join('<h3 class="academic-group">'+escape(title)+'</h3><ol class="academic-papers">'+''.join(cv_publication(item) for item in rows)+'</ol>' for title,rows in publication_groups(data))
    reports=''.join('<li><strong>'+escape(report['title'])+'</strong> · '+escape(report['date'])+' · '+escape(str(report['pages']))+' pages. '+escape(report['summary'])+' '+(link(report['local_pdf'],'Report PDF') if report.get('local_pdf') else '')+'</li>' for report in data.get('reports',[]))
    outputs=''.join(f'<li><strong>{link(url,title)}</strong> · {escape(subject)}. {escape(desc)}</li>' for title,subject,desc,url in ac['research_outputs'])
    partners=''.join(f'<li><strong>{escape(item["partner"])}</strong> · {escape(item["summary"])}</li>' for item in data['collaborations'])
    awards=''.join(f'<li><time>{escape(a["year"])}</time> <span>{escape(a["title"])} · {escape(a["context"])}</span></li>' for a in ac['awards'])
    sections=[('profile','Academic profile',f"<p>{escape(ac['profile'])}</p>"+paired_list(ac['interests'])),('education','Education',education),('appointments','Academic appointments',appointments),('research-experience','Research and professional experience',research),('publications','Publications and preprints',bibliography),('reports','Technical reports','<p>Ming Chen. <em>'+link('/engineering/reproducible-training/',data['reports'][0]['paper_title'])+'</em>.</p><ol class="academic-reports">'+reports+'</ol>'),('systems','Selected research and engineering contributions','<ul>'+outputs+'</ul>'),('supervision-projects','Industry supervision and collaboration','<p>Master of Data Science, University of Melbourne · 10 industry-partner projects across approximately 50 students.</p><ul>'+partners+'</ul>'),('teaching','Teaching portfolio','<p>'+escape(ac['teaching_approach'])+'</p>'+teaching_listing(data)),('translation','Research translation','<p>'+escape(ac['translation'])+'</p>'),('skills','Technical skills',paired_list(ac['skills'])+'<p>'+escape(ac['languages'])+'</p>'),('recognition','Awards and recognition','<ul class="academic-awards">'+awards+'</ul>')]
    index = jump_links([(key,title) for key,title,_ in sections])
    body=''.join(f'<section id="{key}"><h2>{escape(title)}</h2>{content}</section>' for key,title,content in sections)
    return f'''<main id="main" class="career-page academic-cv"><div class="container academic-wrap">
      <header class="academic-mast"><p class="academic-kicker">Academic curriculum vitae</p><h1>Ming Chen, PhD</h1>
      <p class="academic-affiliation">Lead Data Scientist, CyterX · PhD, University of Melbourne</p><p>Melbourne, Australia · {link('mailto:'+data['email'],data['email'])}</p>
      <p>{profile_links}</p><div class="career-actions"><a class="button button-primary" href="/downloads/ming-chen-cv.pdf" download>Download academic CV (PDF)</a><button class="button" data-print type="button">Print CV</button></div></header>
      <div class="academic-document"><div class="academic-contents"><h2>Contents</h2>{index}</div><div class="academic-sections">{body}</div></div></div></main>'''
