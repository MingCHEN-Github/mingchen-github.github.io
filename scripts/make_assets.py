#!/usr/bin/env python3
"""Generate the public, downloadable CV from the portfolio data (ReportLab)."""
from html import escape
import json
from pathlib import Path
from urllib.parse import urljoin

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import KeepTogether, PageBreak, Paragraph, SimpleDocTemplate

from career import selected_papers


ROOT = Path(__file__).resolve().parents[1]
DATA = json.loads((ROOT / 'src/content.json').read_text())
OUTPUT = ROOT / 'src/static/ming-chen-cv.pdf'
INK = '#151b24'
MUTED = '#505c67'
ACCENT = '#253eab'


def style(name, font, size, leading, color, before=0, after=0):
    return ParagraphStyle(name, fontName=font, fontSize=size, leading=leading,
                          textColor=colors.HexColor(color), spaceBefore=before, spaceAfter=after)


STYLES = {
    'name': style('name','Times-Bold',34,39,INK,0,3),
    'title': style('title','Times-Bold',24,30,INK,0,11),
    'role': style('role','Helvetica-Bold',12,17,ACCENT,0,7),
    'section': style('section','Times-Bold',16,21,INK,12,6),
    'sub': style('sub','Helvetica-Bold',10.6,14,INK,8,2),
    'body': style('body','Helvetica',9.8,14.2,INK,0,4),
    'meta': style('meta','Helvetica',9,12.5,MUTED,0,3),
}


def paragraph(markup, kind='body'):
    return Paragraph(markup, STYLES[kind])


def link(url, label):
    absolute = urljoin(DATA['site_url'], url)
    return f'<link href="{escape(absolute,quote=True)}" color="{ACCENT}"><u>{escape(label)}</u></link>'


def bundle(title, meta, description):
    return KeepTogether([paragraph(escape(title),'sub'),paragraph(escape(meta),'meta'),paragraph(escape(description))])


def footer(canvas, document):
    canvas.saveState()
    width = A4[0]
    canvas.setStrokeColor(colors.HexColor('#bdc9c5'))
    canvas.line(45,41,width-45,41)
    canvas.setFillColor(colors.HexColor(MUTED))
    canvas.setFont('Helvetica',8.4)
    canvas.drawString(45,26,'Ming Chen   /   Curriculum vitae   /   December 2026')
    canvas.drawRightString(width-45,26,str(document.page))
    canvas.restoreState()


def create_cv():
    story = [
        paragraph('Ming Chen, PhD','name'), paragraph('Lead Data Scientist, CyterX','role'),
        paragraph('Melbourne, Australia  ·  '+link('mailto:'+DATA['email'],DATA['email'])+'  ·  '+link(DATA['site_url'],'Portfolio'),'meta'),
        paragraph('  ·  '.join(link(DATA[key],label) for key,label in [('github','GitHub'),('linkedin','LinkedIn'),('scholar','Google Scholar'),('orcid','ORCID')]),'meta'),
        paragraph('Professional experience','section'),
    ]
    for item in DATA['experience']:
        story.append(bundle(item['role'], item['organization']+'  ·  '+item['date'], item['summary']))
    story += [paragraph('Education','section'),
        KeepTogether([paragraph('PhD in Engineering and IT (Computer Science)','sub'),
            paragraph('University of Melbourne  ·  March 2022–April 2026','meta'),
            paragraph(link(DATA['thesis']['url'],DATA['thesis']['title'])+'. Supervised by Rajkumar Buyya, Maria Rodriguez Read and Muhammed Tawfiqul Islam.')]),
        bundle('BEng (Hons) in Intelligence Science and Technology','Hunan University  ·  September 2012–June 2016','Outstanding Undergraduate Thesis.'),
        PageBreak(), paragraph('Selected research','title'), paragraph(escape(DATA['research_profile'])),
        paragraph('Publications and preprints','section')]
    for item in selected_papers(DATA):
        resources = [link(item['paper'],'Paper')]
        if item.get('code'):
            resources.append(link(item['code'],'Code'))
        story.append(KeepTogether([paragraph(escape(item['paper_title']),'sub'),
            paragraph(escape(item['authors']),'body'), paragraph(escape(item['venue'])+'  ·  '+'  ·  '.join(resources),'meta')]))
    story += [paragraph('Earlier publications','section'),paragraph('Co-authored work covers telecom alarm prediction and network-state changes, anti-fraud modelling and financial behaviour. My early robotics research studied dialect speech interaction with a NAO robot.'),paragraph(link('/publications/','Complete publication list and research summaries')),
        paragraph('Engineering study','section'), paragraph('In a Mainrun assessment I completed 197 seven-epoch Transformer training experiments, reproduced the selected CUDA states and checked differences on CPU. I reused the validation set during development. '+link('/engineering/reproducible-training/','Read the study')),
        PageBreak(),paragraph('Industry projects and teaching','title'),paragraph('As a supervisor in the University of Melbourne’s Master of Data Science program, I guided 10 industry projects involving approximately 50 postgraduate students.'),
        paragraph('Selected partner projects','section')]
    for partner in DATA['collaborations']:
        story.append(paragraph('<b>'+escape(partner['partner'])+'</b>  ·  '+escape(partner['summary'])))
    story.append(paragraph('Teaching appointments','section'))
    for item in DATA['teaching']:
        story.append(bundle(item['role']+' · '+item['institution'],item['date']+'  ·  '+item['course'],item['summary']))
    story += [paragraph('Technical skills','section'),
        paragraph('<b>Programming and systems</b>  ·  Python, Swift, Java, C/C++, MATLAB, Linux, Docker, Kubernetes, ROS.'),
        paragraph('<b>Data and research</b>  ·  Wearable sensing, time-series forecasting, PyTorch, telemetry analysis, ensemble learning, LLM workflows and reproducible experiments.'),paragraph('Selected recognition','section')]
    for item in DATA['recognition']:
        story.append(paragraph(escape(item['year']+'  ·  '+item['title']+'  ·  '+item['context']),'meta'))
    doc = SimpleDocTemplate(str(OUTPUT),pagesize=A4,rightMargin=45,leftMargin=45,topMargin=39,bottomMargin=54,
                            title='Ming Chen | Curriculum vitae',author='Ming Chen',subject='Professional and research experience')
    doc.build(story,onFirstPage=footer,onLaterPages=footer)


if __name__ == '__main__':
    create_cv()
    print(OUTPUT)
