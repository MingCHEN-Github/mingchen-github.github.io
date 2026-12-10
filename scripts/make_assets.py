#!/usr/bin/env python3
"""Build the printable academic CV from the site's verified records (ReportLab)."""
from html import escape
import json
from pathlib import Path
from urllib.parse import urljoin

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import HRFlowable, KeepTogether, PageBreak, Paragraph, SimpleDocTemplate, Table, TableStyle

from career import publication_groups, venue_line

ROOT = Path(__file__).resolve().parents[1]
DATA = json.loads((ROOT / 'src/content.json').read_text())
OUTPUT = ROOT / 'src/static/ming-chen-cv.pdf'
INK, MUTED, ACCENT, RULE = '#172133', '#455264', '#253e91', '#c9cfd8'
WIDTH = A4[0] - 96


def style(name,font,size,leading,color=INK,after=0,before=0,**kwargs):
    return ParagraphStyle(name,fontName=font,fontSize=size,leading=leading,textColor=colors.HexColor(color),
                          spaceAfter=after,spaceBefore=before,splitLongWords=True,**kwargs)


STYLES = {
    'name':style('name','Times-Bold',32,37,after=3,alignment=TA_CENTER),
    'subtitle':style('subtitle','Times-Italic',12.2,16,alignment=TA_CENTER),
    'contact':style('contact','Helvetica',8.9,13.2,MUTED,alignment=TA_CENTER),
    'section':style('section','Times-Bold',16.8,20,after=3,before=10,keepWithNext=True),
    'sub':style('sub','Helvetica-Bold',10.25,13,after=2,before=5.5,keepWithNext=True),
    'text':style('text','Times-Roman',11.1,14.0,after=4.1),
    'meta':style('meta','Helvetica',8.55,11.8,MUTED,after=4),
    'compact':style('compact','Times-Roman',10.45,13.0,after=3.1),
    'rowkey':style('rowkey','Helvetica-Bold',8.9,12.2),
    'rowvalue':style('rowvalue','Times-Roman',10.8,13.5),
    'reference':style('reference','Times-Roman',10.65,13.5,after=5,leftIndent=20,firstLineIndent=-20),
    'award':style('award','Times-Roman',10.3,12.4,after=1.5),
}


def para(text,kind='text'):
    return Paragraph(text,STYLES[kind])


def href(url,label):
    dest=escape(urljoin(DATA['site_url']+'/',url),quote=True)
    return f'<link href="{dest}" color="{ACCENT}"><u>{escape(label)}</u></link>'


def section(title):
    return KeepTogether([para(escape(title),'section'),
        HRFlowable(width='100%',thickness=.5,color=colors.HexColor(RULE),spaceAfter=5)])


def entry(item,extra=''):
    lines=[para(escape(item['role']),'sub'),
           para(escape(item['organization'])+'  ·  '+escape(item['date']),'meta')]
    if extra:lines.append(para(extra))
    lines.extend(para(escape(point)) for point in item['cv_points'])
    return KeepTogether(lines)


def key_values(rows):
    table=Table([[para(escape(k),'rowkey'),para(escape(v),'rowvalue')] for k,v in rows],
                colWidths=[112,WIDTH-112],hAlign='LEFT')
    table.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),0),
        ('RIGHTPADDING',(0,0),(-1,-1),6),('TOPPADDING',(0,0),(-1,-1),2.5),('BOTTOMPADDING',(0,0),(-1,-1),2.5)]))
    return table


def add_citation(item,index):
    authors=escape(item['authors']).replace('Ming Chen','<b>Ming Chen</b>')
    options=[href(item['paper'],'Record')]
    pdf = item.get('local_pdf') or item.get('pdf')
    if pdf:options.append(href(pdf,'PDF' if item.get('local_pdf') else 'Publisher PDF'))
    if item.get('code'):options.append(href(item['code'],'Code'))
    return para(f'[{index}] &nbsp; {authors}. {escape(item["paper_title"])}. '
                f'<i>{escape(venue_line(item))}</i>. &nbsp; '+ ' · '.join(options),'reference')


def footer(canvas,doc):
    canvas.saveState();right=A4[0]-42
    canvas.setStrokeColor(colors.HexColor(RULE));canvas.setLineWidth(.45)
    if doc.page>1:
        canvas.setFont('Helvetica',8.4);canvas.setFillColor(colors.HexColor(MUTED))
        canvas.drawString(42,A4[1]-27,'Ming Chen, PhD');canvas.drawRightString(right,A4[1]-27,'Academic curriculum vitae');canvas.line(42,A4[1]-34,right,A4[1]-34)
    canvas.line(42,38,right,38);canvas.setFillColor(colors.HexColor(MUTED));canvas.setFont('Helvetica',8.3)
    canvas.drawString(42,24,'December 2026');canvas.drawRightString(right,24,f'Ming Chen   /   {doc.page}');canvas.restoreState()


def create_cv():
    ac=DATA['academic_cv'];roles={r['id']:r for r in DATA['experience']};thesis=DATA['thesis']
    story=[para('Ming Chen, PhD','name'),para('Academic curriculum vitae','subtitle'),
           para('Lead Data Scientist, CyterX  ·  PhD, University of Melbourne','contact'),
           para('Melbourne, Australia  ·  '+href('mailto:'+DATA['email'],DATA['email'])+'  ·  '+href(DATA['site_url'],'Personal website'),'contact'),
           para('  ·  '.join(href(DATA[k],label) for k,label in [('scholar','Google Scholar'),('orcid','ORCID'),('github','GitHub'),('linkedin','LinkedIn')]),'contact'),
           section('Academic profile'),para(escape(ac['profile'])),section('Education')]
    thesis_line='<i>'+href(thesis['url'],thesis['title'])+'</i> · '+href(thesis.get('local_pdf',thesis['pdf']),'PDF')
    story.extend([entry(ac['education'][0],thesis_line),entry(ac['education'][1]),section('Academic appointments and teaching')])
    for key in ('supervision','monash'):story.append(entry(roles[key]))
    for t in DATA['teaching']:
        if t.get('code'):
            label=t['code']+' '+t['course'];story.append(para(href(t['url'],label)+'  ·  '+escape(t['date']),'compact'))
        else:
            story.append(KeepTogether([para(escape(t['role']+' · '+t['institution']),'sub'),
                para(escape(t['course']+'  ·  '+t['date']),'meta'),para(escape(t['summary']),'compact')]))
    story.extend([PageBreak(),section('Research interests'),key_values(ac['interests']),section('Research and professional experience')])
    for key in ('wearables','phd','telecom','robotics'):story.append(entry(roles[key]))
    story.append(section('Selected research and engineering contributions'))
    for name,topic,desc,url in ac['research_outputs']:
        story.append(para('<b>'+href(url,name)+'</b>  ·  '+escape(topic)+'. '+escape(desc),'compact'))
    story += [PageBreak(),section('Publications and preprints')]
    index=1
    for label,items in publication_groups(DATA):
        story.append(para(escape(label),'sub'))
        for paper in items:
            story.append(add_citation(paper,index));index+=1
    story += [section('Technical reports'),
              para('Ming Chen. <i>'+href('/engineering/reproducible-training/',DATA['reports'][0]['paper_title'])+'</i>.','compact')]
    for item in DATA.get('reports',[]):
        ref=href(item['local_pdf'],'PDF') if item.get('local_pdf') else ''
        story.append(para('<b>'+escape(item['title'])+'</b> · '+escape(item['date'])+' · '+escape(str(item['pages']))+' pages. '+escape(item['summary'])+' '+ref,'compact'))
    story += [PageBreak(),section('Industry supervision and collaboration'),para('Supervised 10 industry-partner projects with approximately 50 Master of Data Science students at the University of Melbourne. '+escape(ac['teaching_approach']),'compact')]
    for item in DATA['collaborations']:
        story.append(para('<b>'+escape(item['partner'])+'</b>. '+escape(item['summary']),'compact'))
    story += [section('Research translation'),para(escape(ac['translation'])+' '+href('https://quantumvio.com/','QuantumVIO'),'compact'),section('Technical skills'),key_values(ac['skills']),para(escape(ac['languages']),'compact'),section('Awards and recognition')]
    for item in ac['awards']:
        story.append(para('<b>'+escape(item['year'])+'</b> &nbsp; '+escape(item['title'])+' · '+escape(item['context']),'award'))
    doc=SimpleDocTemplate(str(OUTPUT),pagesize=A4,leftMargin=42,rightMargin=42,topMargin=44,bottomMargin=48,
                          title='Ming Chen | Academic curriculum vitae',author='Ming Chen',subject='Research, publications, teaching and professional experience')
    doc.build(story,onFirstPage=footer,onLaterPages=footer)


if __name__=='__main__':
    create_cv()
    print(OUTPUT)
