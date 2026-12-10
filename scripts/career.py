"""Professional experience, HOPE Ring, training study and web CV pages."""
from html import escape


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
    return '<div class="career-teaching">' + ''.join(
        f'''<article><p class="career-meta">{escape(item['date'])}</p><h3>{escape(item['course'])}</h3>
          <p>{escape(item['role'])} · {escape(item['institution'])}</p><p>{escape(item['summary'])}</p></article>'''
        for item in data['teaching']
    ) + '</div>'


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
      <aside class="career-aside"><h3>Reproducible Transformer training</h3>
        <p>An engineering study across 197 runs, with checks on configuration, gradients and numerical reproducibility.</p>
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


def training(data):
    study = data['engineering_study']
    parts = ''.join(f'<div><dt>{escape(name)}</dt><dd>{escape(method)} {escape(purpose)}</dd></div>'
                    for name,method,purpose in study['components'])
    return f'''<main id="main" class="career-page">
      {hero(study['title'], 'I ran 197 seven-epoch Transformer experiments to compare changes to model architecture and optimisation under a fixed training budget.', back='<div class="career-back">'+link('/experience/','Experience')+' / Mainrun assessment study</div>')}
      <div class="container career-content career-case"><section id="question"><h2>What changed between two runs?</h2>
      <p>A change in validation performance can come from the model, the optimiser, the data or the evaluation code. I wanted to be able to trace a difference back to the run that produced it.</p></section>
      <section id="implementation"><h2>What I built</h2><dl class="career-workstreams">{parts}</dl></section>
      <section id="verification"><h2>What I verified</h2><p>I reproduced the selected CUDA model, optimiser and scheduler states. I also checked gradient transformations and parameter routing, and documented numerical differences when running on a CPU.</p></section>
      <section id="scope"><h2>Interpreting the results</h2><p>I kept the seed, split and evaluation procedure fixed throughout the assessment. I reused the validation set while developing the model, so the reported comparisons describe those development runs. An estimate of generalisation would need a separate test set.</p>
      <p>{link('/projects/enbeats/', 'Related research on forecasting cloud resource demand')}</p></section></div></main>'''


def selected_papers(data):
    result = list(data['projects']) + list(data['additional_preprints'])
    return [item for item in result if item.get('paper_title') and item.get('paper')]


def cv_publication(item):
    citation_id = 'cite-' + item['id']
    code = link(item['code'], 'Public code') if item.get('code') else ''
    citation = ''
    if item.get('bibtex'):
        citation = f'''<details><summary>BibTeX</summary>
            <pre id="{escape(citation_id)}">{escape(item['bibtex'])}</pre>
            <button type="button" data-copy-citation="{escape(citation_id)}" aria-label="Copy BibTeX for {escape(item['name'])}">Copy citation</button></details>'''
    return f'''<li>{link(item['paper'],item['paper_title'])}<br>{escape(item['authors'])}<br>
        <span class="career-meta">{escape(item['venue'])}</span>
        <div class="career-citation">{code}{citation}</div></li>'''


def cv(data):
    papers = ''.join(cv_publication(item) for item in selected_papers(data))
    thesis = data['thesis']
    awards = ''.join(f'<li>{escape(item["year"])} · {escape(item["title"])} · {escape(item["context"])}</li>' for item in data['recognition'])
    profiles = ' · '.join(link(data[key],name) for key,name in [('github','GitHub'),('linkedin','LinkedIn'),('scholar','Google Scholar'),('orcid','ORCID')])
    partners = ''.join(f'<li><strong>{escape(item["partner"])}</strong> · {escape(item["summary"])}</li>' for item in data['collaborations'])
    actions = '<div class="career-actions"><a class="button button-primary" href="/downloads/ming-chen-cv.pdf" download>Download CV (PDF)</a><button type="button" class="button" data-print>Print CV</button></div>'
    return f'''<main id="main" class="career-page career-cv">
        {hero('Ming Chen, PhD', 'Lead Data Scientist at CyterX · Melbourne, Australia', actions, '<p class="career-meta">Curriculum vitae</p>')}
        <div class="container career-content"><section><h2>Profile</h2><p>{escape(data['research_profile'])}</p>
        <p>{link('mailto:'+data['email'],data['email'])}<br>{profiles}</p></section>
        <section><h2>Experience</h2>{role_listing(data)}</section>
        <section><h2>Education</h2><h3>PhD in Engineering and IT (Computer Science)</h3><p>The University of Melbourne · March 2022–April 2026</p>
        <p><em>{link(thesis['url'], thesis['title'])}.</em> Supervised by Rajkumar Buyya, Maria Rodriguez Read and Muhammed Tawfiqul Islam.</p>
        <h3>BEng (Hons) in Intelligence Science and Technology</h3><p>Hunan University · September 2012–June 2016 · Outstanding Undergraduate Thesis</p></section>
        <section><h2>Selected publications and preprints</h2><ul class="career-paper-list">{papers}</ul><p>{link('/publications/', 'All publications and research summaries')}</p></section>
        <section><h2>Industry supervision</h2><ul>{partners}</ul></section><section><h2>Teaching</h2>{teaching_listing(data)}</section>
        <section><h2>Selected engineering study</h2><h3>{link('/engineering/reproducible-training/', 'Reproducible Transformer training')}</h3><p>Completed 197 seven-epoch experiments with pinned inputs, configuration validation and CPU/CUDA numerical checks.</p></section>
        <section><h2>Technical skills</h2><p><strong>Programming and platforms</strong> · Python, Swift, Java, C/C++, MATLAB, Linux, Docker, Kubernetes, ROS.</p>
        <p><strong>Data and research</strong> · Wearable sensing, time-series forecasting, PyTorch, telemetry analysis, ensemble learning, LLM workflows and reproducible experiments.</p></section>
        <section><h2>Selected recognition</h2><ul>{awards}</ul></section></div></main>'''


def write_career(write_page, layout, data):
    pages = [
        ('experience', 'Experience', 'Ming Chen’s work in wearable sensing, cloud systems, robotics and industry data science, with teaching and supervised partner projects.', experience(data), 'experience'),
        ('projects/hope-ring', 'HOPE Ring', 'Ming Chen’s development work at CyterX across ring firmware, sensor capture, fall detection, the iOS app and backend services.', hope(), 'experience'),
        ('engineering/reproducible-training', 'Reproducible Transformer training', 'A 197-run assessment study in reproducible Transformer training and software verification.', training(data), 'experience'),
        ('cv', 'Curriculum vitae', 'Ming Chen’s professional and research experience, education, publications and teaching. Read the CV online or download the PDF.', cv(data), 'cv'),
    ]
    for path, title, description, body, active in pages:
        write_page(path + '/index.html', layout(title, description, body, active, contact=active != 'cv'))
