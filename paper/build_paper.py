"""Build the paper from Markdown; figures are vector objects in the PDF."""
from pathlib import Path
import json, math, re, html
import fitz
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY, TA_LEFT, TA_CENTER, TA_RIGHT
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, KeepTogether
from reportlab.graphics.shapes import Drawing, Rect, Line, String, Polygon, Circle
from reportlab.graphics import renderPDF

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
CASE = ROOT / 'cases/discovery-loop/2026-12-08'
OUT = ROOT / 'output/pdf'
FIG = HERE / 'figures'
OUT.mkdir(parents=True, exist_ok=True)
FIG.mkdir(exist_ok=True)
for face, file in [('Charter','Charter Regular.ttf'), ('Charter-Bold','Charter Bold.ttf'),
                   ('Charter-Italic','Charter Italic.ttf'), ('Charter-BoldItalic','Charter Bold Italic.ttf')]:
    pdfmetrics.registerFont(TTFont(face, str(HERE/'assets/fonts'/file)))
pdfmetrics.registerFontFamily('Charter', normal='Charter', bold='Charter-Bold', italic='Charter-Italic', boldItalic='Charter-BoldItalic')
pdfmetrics.registerFont(TTFont('Math', str(HERE/'assets/fonts/STIXGeneral.ttf')))

INK = colors.HexColor('#20252a')
GRAY = colors.HexColor('#59636b')
LINE = colors.HexColor('#c7ced3')
PALE = colors.HexColor('#f4f6f7')
BLUE = colors.HexColor('#345b75')
# Platypus frames include 6 pt padding on either side. Match tables and
# drawings to the actual paragraph measure instead of overhanging it.
W = A4[0] - 124.72 - 12

styles = {
    'body': ParagraphStyle('body', fontName='Charter', fontSize=10.8, leading=14.5,
        textColor=INK, alignment=TA_JUSTIFY, spaceAfter=7, allowWidows=0, allowOrphans=0),
    'h2': ParagraphStyle('h2', fontName='Charter-Bold', fontSize=13, leading=16,
        textColor=INK, spaceBefore=14, spaceAfter=7, keepWithNext=True),
    'h3': ParagraphStyle('h3', fontName='Charter-Bold', fontSize=11.2, leading=14.5,
        textColor=INK, spaceBefore=10, spaceAfter=5, keepWithNext=True),
    'caption': ParagraphStyle('caption', fontName='Charter', fontSize=9.2, leading=12.2,
        textColor=GRAY, spaceBefore=5, spaceAfter=9),
    'cell': ParagraphStyle('cell', fontName='Charter', fontSize=9.1, leading=11.7, textColor=INK),
    'ref': ParagraphStyle('ref', fontName='Charter', fontSize=9.4, leading=12.2,
        textColor=INK, leftIndent=17, firstLineIndent=-17, spaceAfter=7),
    'equation': ParagraphStyle('equation', fontName='Math', fontSize=12, leading=20,
        alignment=TA_CENTER, spaceBefore=7, spaceAfter=10),
    'code': ParagraphStyle('code', fontName='Courier', fontSize=8.7, leading=12.8,
        backColor=PALE, borderPadding=9, spaceBefore=5, spaceAfter=12),
}

def inline(text):
    text = html.escape(text)
    text = re.sub(r'\[([^\]]+)\]\((https?://[^)]+)\)', r'<link href="\2" color="#345b75">\1</link>', text)
    text = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', text)
    text = re.sub(r'(?<!\*)\*([^*]+)\*(?!\*)', r'<i>\1</i>', text)
    text = re.sub(r'`([^`]+)`', r'<font name="Courier">\1</font>', text)
    return text

def p(text, style='body'):
    return Paragraph(inline(text), styles[style])

def label(d, x, y, text, size=9, font='Charter', color=INK):
    d.add(String(x, y, text, fontName=font, fontSize=size, fillColor=color))

def arrow(d, x1, y1, x2, y2, color=GRAY):
    d.add(Line(x1,y1,x2,y2,strokeColor=color,strokeWidth=.8))
    angle=math.atan2(y2-y1,x2-x1)
    pts=[x2,y2,x2-5*math.cos(angle-.45),y2-5*math.sin(angle-.45),x2-5*math.cos(angle+.45),y2-5*math.sin(angle+.45)]
    d.add(Polygon(pts,fillColor=color,strokeColor=color))

def workflow():
    d=Drawing(W,236)
    rows=[('01  SOURCE RECORD','Value, unit, date, provenance, status',
           ['Company statement / reported talks', 'Observation / assumption / unavailable']),
          ('02  MODEL CHECK','Boundary, units, applicable process',
           ['Identity / contract / response hypothesis', 'Match the input to the requested output']),
          ('03  PERMITTED OUTPUT','Compute only within declared conditions',
           ['This case: conditional return hurdles', 'Fair value and probabilities remain null']),
          ('04  NEXT MEASUREMENT','Specify what would change the result',
           ['Contracts, costs, customers, benchmarks', 'Revise the ledger; rerun the scoped model'])]
    for i,(title,sub,right) in enumerate(rows):
        y=184-i*57
        d.add(Rect(1,y,225,44,fillColor=PALE,strokeColor=LINE,strokeWidth=.6))
        label(d,11,y+28,title,9.1,'Charter-Bold')
        label(d,11,y+12,sub,8.5)
        label(d,244,y+27,right[0],8.8)
        label(d,244,y+12,right[1],8.8,color=GRAY)
        if i<3: arrow(d,113,y,113,y-13)
    return d

def transmission():
    d=Drawing(W,246)
    rows=[('TECHNICAL OUTPUT','Accepted useful results', ['Matched baseline and review', 'All-in cost, failures, external transfer']),
          ('CUSTOMER BENEFIT','Verified improvement in use', ['Deployment and error costs', 'Benefit that can actually be captured']),
          ('COMPANY CASH','Receipts less obligations', ['Paid contracts, collection, delivery cost', 'Research spend, runway, financing']),
          ('INVESTOR RECEIPT','Dated allocation to a holder', ['Entry price, dilution, class rights', 'Debt, senior claims, liquidity event'])]
    label(d,9,235,'PROCESS BOUNDARY',8.2,'Charter-Bold',GRAY)
    label(d,216,235,'EVIDENCE NEEDED AT THE CONNECTION',8.2,'Charter-Bold',GRAY)
    for i,(title,sub,right) in enumerate(rows):
        y=178-i*56
        d.add(Rect(1,y,193,44,fillColor=PALE,strokeColor=LINE,strokeWidth=.6))
        label(d,11,y+28,title,9,'Charter-Bold')
        label(d,11,y+12,sub,9)
        label(d,216,y+27,right[0],9)
        label(d,216,y+12,right[1],9,color=GRAY)
        if i<3: arrow(d,97,y,97,y-12)
    return d

def chart():
    d=Drawing(W,216)
    x0,y0,pw,ph=48,38,320,150
    label(d,x0,203,'Required distributable exit equity (USD billions)',9,'Charter-Bold')
    for tick in (0,100,200,300):
        y=y0+tick/320*ph
        d.add(Line(x0,y,x0+pw,y,strokeColor=LINE,strokeWidth=.5))
        label(d,19,y-3,str(tick),8.5,color=GRAY)
    for v in (10,20,30,40,50):
        x=x0+(v-10)/40*pw
        label(d,x-5,y0-15,str(v),8.5,color=GRAY)
    label(d,x0+53,5,'Hypothetical entry post-money (USD billions)',9)
    for retained,col,dash in [(1,GRAY,[2,2]),(.7,BLUE,None),(.5,INK,[6,3])]:
        x1,x2=x0,x0+pw
        y1=y0+(10*1.25**5/retained)/320*ph
        y2=y0+(50*1.25**5/retained)/320*ph
        line=Line(x1,y1,x2,y2,strokeColor=col,strokeWidth=1.3)
        if dash: line.strokeDashArray=dash
        d.add(line)
        for v in (10,25,50):
            x=x0+(v-10)/40*pw;y=y0+(v*1.25**5/retained)/320*ph
            d.add(Circle(x,y,2,fillColor=col,strokeColor=col))
        label(d,x2+10,y2-3,f'{retained:.0%} retained',8.6,color=col)
    return d

def potential_layers():
    d=Drawing(W,214)
    label(d,1,199,'INVESTOR FRAME: RESOURCES, HORIZON, OBLIGATIONS',8.8,'Charter-Bold',GRAY)
    entries=[('SEED','Useful configuration',['Components + arrangement','Task outcome vs. baseline','Customer benefit vector']),
             ('GROWTH','Feasible organization',['Delivery + adoption','Survival + recovery','Replication at quality']),
             ('HARVEST','Investor-specific outcome',['Terms + retained rights','Cash + residual claims','Loss, liquidity and time'])]
    for i,(name,title,rows) in enumerate(entries):
        x=i*155
        d.add(Rect(x,65,144,112,fillColor=PALE,strokeColor=LINE,strokeWidth=.6))
        label(d,x+9,157,name,10,'Charter-Bold')
        label(d,x+9,140,title,9.1,'Charter-Bold')
        for j,row in enumerate(rows):label(d,x+9,118-17*j,row,8.7)
        if i<2:arrow(d,x+144,124,x+155,124)
    label(d,1,41,'Twelve inquiry groups supply questions and evidence across these layers.',9)
    label(d,1,22,'Separate profiles; no universal potential score or automatic conversion to value.',9,color=GRAY)
    return d

def recursion():
    d=Drawing(W,233)
    rows=[('FRAME','Whose outcome, resources, comparison and time?'),
          ('MAP','Source analogy -> bounded target correspondence'),
          ('DECOMPOSE','Input -> process hypothesis -> output consumer'),
          ('MEASURE','Definition, unit, source, counterexample, uncertainty'),
          ('REVISE','Keep, modify or reject; retain the evidence trace')]
    for i,(title,sub) in enumerate(rows):
        y=191-i*44
        d.add(Rect(1,y,368,34,fillColor=PALE,strokeColor=LINE,strokeWidth=.6))
        label(d,11,y+21,title,8.6,'Charter-Bold');label(d,11,y+8,sub,8.8)
        if i<4:arrow(d,185,y,185,y-10)
    d.add(Line(369,31,426,31,strokeColor=GRAY,strokeWidth=.7,strokeDashArray=[3,2]))
    d.add(Line(426,31,426,208,strokeColor=GRAY,strokeWidth=.7,strokeDashArray=[3,2]))
    arrow(d,426,208,369,208)
    label(d,382,125,'Next',8.7,color=GRAY);label(d,382,111,'revision',8.7,color=GRAY)
    return d

def investment_process():
    d=Drawing(W,284)
    def box(x,y,w,title,sub):
        d.add(Rect(x,y,w,42,fillColor=PALE,strokeColor=LINE,strokeWidth=.6))
        label(d,x+9,y+26,title,9,'Charter-Bold');label(d,x+9,y+11,sub,8.6)
    box(16,228,234,'COMPANY RESOURCES','Investor funding, retained cash, people, inputs')
    box(16,173,234,'PRODUCTION AND DISTRIBUTION','Transform resources; deliver and reach customers')
    box(16,118,234,'CUSTOMER USE AND PAYMENT','Experienced benefit; adoption and collection')
    box(16,63,234,'CASH AND CONTINUATION','Pay obligations; continue, fund, sell or close')
    for y in (228,173,118):arrow(d,133,y,133,y-13)
    box(286,228,170,'OWNERSHIP AND RIGHTS','Entry terms, dilution, class claims')
    box(286,63,170,'ALLOCATION TO INVESTOR','Cash receipt or unrealized claim')
    arrow(d,371,228,371,105)
    label(d,304,176,'Contractual',9,color=GRAY);label(d,304,162,'transformation',9,color=GRAY)
    arrow(d,250,84,286,84)
    label(d,251,112,'Exit pool',8.2,color=GRAY)
    d.add(Line(16,84,4,84,strokeColor=GRAY,strokeWidth=.7,strokeDashArray=[3,2]))
    d.add(Line(4,84,4,249,strokeColor=GRAY,strokeWidth=.7,strokeDashArray=[3,2]))
    arrow(d,4,249,16,249)
    label(d,16,36,'Return path: retained resources and new evidence enter the next period.',9,color=GRAY)
    label(d,16,18,'Company receipts, company value and investor receipts remain distinct.',9,color=GRAY)
    return d

def synthetic_cash():
    d=Drawing(W,220)
    source=json.loads((ROOT/'results/scenario_results.json').read_text())
    cases={s['id']:s for s in source['scenarios']}
    x0,y0,pw,ph=48,34,350,154
    maxcash=max(row['closing_cash'] for s in [cases['base_sale'],cases['weak_demand_no_follow_on']] for row in s['trace'])
    top=math.ceil(maxcash/500000)*500000
    label(d,48,203,'Closing company cash (USD millions) - synthetic',9,'Charter-Bold')
    for i in range(5):
        value=top*i/4;y=y0+ph*i/4
        d.add(Line(x0,y,x0+pw,y,strokeColor=LINE,strokeWidth=.4))
        label(d,12,y-3,f'{value/1e6:.2f}',8.5,color=GRAY)
    for month in (0,12,24,36,48,60):label(d,x0+month/60*pw-5,y0-14,str(month),8.5,color=GRAY)
    label(d,202,3,'Month',9)
    for key,col in [('base_sale',BLUE),('weak_demand_no_follow_on',INK)]:
        values=[(0,200000)]+[(row['month'],row['closing_cash']) for row in cases[key]['trace']]
        for (m1,c1),(m2,c2) in zip(values,values[1:]):
            d.add(Line(x0+m1/60*pw,y0+c1/top*ph,x0+m2/60*pw,y0+c2/top*ph,strokeColor=col,strokeWidth=1.3))
        m,c=values[-1];d.add(Circle(x0+m/60*pw,y0+c/top*ph,2.4,fillColor=col,strokeColor=col))
    label(d,300,174,'Base operations',8.7,color=BLUE)
    label(d,x0+16/60*pw+7,y0+8,'Weak: closed at month 16',8.3)
    return d

FIGURES={'potential-layers':potential_layers(),'theory-recursion':recursion(),
         'investment-process':investment_process(),'synthetic-cash':synthetic_cash()}
for name,drawing in FIGURES.items():
    renderPDF.drawToFile(drawing,str(FIG/(name+'.pdf')))
    with fitz.open(FIG/(name+'.pdf')) as doc:
        doc[0].get_pixmap(matrix=fitz.Matrix(2,2),alpha=False).save(FIG/(name+'.png'))

EQUATIONS={
    1:'x<sub>t+1</sub> = F(x<sub>t</sub>, u<sub>t</sub>, z<sub>t</sub>; θ), &nbsp; y<sub>t</sub> = H(x<sub>t</sub>; η). &nbsp; (1)',
    2:'ΔR = R<sub>variant</sub> - R<sub>baseline</sub>. &nbsp; (2)',
    3:'n<sub>j,t+1</sub> = ∑<sub>i</sub> n<sub>i,t</sub> q<sub>ij,t</sub>, &nbsp; q<sub>ij,t</sub> ≥ 0, &nbsp; ∑<sub>j</sub> q<sub>ij,t</sub> = 1. &nbsp; (3)',
    4:'L<sub>t</sub> = min(M<sub>t</sub>, A<sub>t</sub> / c<sub>t</sub>), &nbsp; N<sub>t</sub><super>ret</super> = N<sub>t-1</sub>(1 - h<sub>t</sub>). &nbsp; (4a)',
    5:'N<sub>t</sub><super>new</super> = min(L<sub>t</sub> q<sub>t</sub>, max(0, K<sub>t</sub> - N<sub>t</sub><super>ret</super>)),<br/>N<sub>t</sub> = N<sub>t</sub><super>ret</super> + N<sub>t</sub><super>new</super>, &nbsp; M<sub>t+1</sub> = M<sub>t</sub> - L<sub>t</sub>. &nbsp; (4b)',
    6:'C<sub>t</sub><super>*</super> = C<sub>t-1</sub> + B<sub>t</sub> + N<sub>t</sub>(p<sub>t</sub> - v<sub>t</sub>)<br/>- F<sub>t</sub> - A<sub>t</sub> - X<sub>t</sub> - Tax<sub>t</sub> - W<sub>t</sub>. &nbsp; (5)',
    7:'a<sub>t+</sub> = (a<sub>t-</sub> V<sub>pre,t</sub> + J<sub>t</sub>) / (V<sub>pre,t</sub> + B<sub>t</sub>). &nbsp; (6)',
    8:'E<sub>T</sub> = max(0, EV<sub>T</sub> + C<sub>T</sub> - Debt<sub>T</sub> - Unpaid<sub>T</sub> - ExitCost<sub>T</sub>). &nbsp; (7)',
    9:'ROI<sub>cash</sub> = (R - O) / O, &nbsp; MOIC<sub>principal</sub> = R / ∑<sub>t</sub> J<sub>t</sub>. &nbsp; (8a)',
    10:'NPV<sub>cash</sub>(r) = ∑<sub>t</sub> CF<sub>t</sub> / (1 + r)<super>t/12</super>. &nbsp; (8b)',
    11:'E[NPV] = ∑<sub>s</sub> p<sub>s</sub> NPV<sub>s</sub>, &nbsp; p<sub>s</sub> ≥ 0, &nbsp; ∑<sub>s</sub> p<sub>s</sub> = 1. &nbsp; (9)',
    12:'E<sub>T</sub><super>*</super> = V<sub>post</sub> (1 + r)<super>T</super> / d. &nbsp; (10)',
}

def make_table(lines):
    cells=[[c.strip() for c in line.strip('|').split('|')] for line in lines]
    rows=[cells[0]]+cells[2:]
    n=len(rows[0])
    if n==3:
        widths=[W*.24,W*.39,W*.37] if rows[0][0]=='Evidence' else [W*.24,W*.46,W*.30]
    elif n==4: widths=[W*.34,W*.22,W*.22,W*.22]
    else: widths=[W*.28,W*.19,W*.17,W*.18,W*.18]
    numeric=ParagraphStyle('numeric',parent=styles['cell'],alignment=TA_RIGHT)
    values=[[Paragraph(('<b>'+inline(c)+'</b>') if i==0 else inline(c),numeric if n>=4 and j>0 else styles['cell']) for j,c in enumerate(row)] for i,row in enumerate(rows)]
    t=Table(values,colWidths=widths,repeatRows=1,hAlign='LEFT')
    t.setStyle(TableStyle([
        ('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),6),
        ('RIGHTPADDING',(0,0),(-1,-1),6),('TOPPADDING',(0,0),(-1,-1),6),
        ('BOTTOMPADDING',(0,0),(-1,-1),6),('BACKGROUND',(0,0),(-1,0),PALE),
        ('LINEABOVE',(0,0),(-1,0),.8,INK),('LINEBELOW',(0,0),(-1,0),.5,LINE),
        ('LINEBELOW',(0,1),(-1,-1),.35,LINE),('LINEBELOW',(0,-1),(-1,-1),.8,INK),
    ]))
    return t

def footer(c,doc):
    c.saveState()
    c.setFillColor(GRAY);c.setFont('Charter',8)
    c.drawString(62.36,A4[1]-38,'Startup Investment as a System')
    c.drawRightString(A4[0]-62.36,A4[1]-38,'Kevin T.N  /  Working paper')
    c.setStrokeColor(LINE);c.setLineWidth(.4)
    c.line(62.36,43,A4[0]-62.36,43)
    c.drawString(62.36,29,'8 December 2026')
    c.drawRightString(A4[0]-62.36,29,str(doc.page))
    c.restoreState()

class PaperDoc(SimpleDocTemplate):
    def afterFlowable(self,flow):
        if isinstance(flow,Paragraph) and flow.style.name=='h2':
            key='section-'+str(len(self._bookmarks))
            self.canv.bookmarkPage(key)
            self.canv.addOutlineEntry(flow.getPlainText(),key,0,False)
            self._bookmarks.append(key)

def main():
    lines=(HERE/'paper.md').read_text(encoding='utf8').splitlines()
    story=[];i=0;eq=0;refs=False
    while i<len(lines):
        line=lines[i].strip()
        if not line: i+=1;continue
        if line.startswith('# '):
            st=ParagraphStyle('title',fontName='Charter-Bold',fontSize=23,leading=27,textColor=INK,spaceAfter=7)
            story.append(Paragraph(inline(line[2:]),st));i+=1;continue
        if line=='## From Seed, Growth, and Harvest to Measurable Investor Exposure':
            st=ParagraphStyle('subtitle',fontName='Charter',fontSize=14,leading=18,spaceAfter=13,textColor=INK)
            story.append(Paragraph(line[3:],st));i+=1;continue
        if line=='**Kevin T.N**':
            st=ParagraphStyle('author',fontName='Charter',fontSize=10.5,leading=14,spaceAfter=12,textColor=INK)
            story.append(Paragraph('<b>Kevin T.N</b><br/>Epistemologist, Vietnam<br/>8 December 2026 | Working paper, version 3.0',st))
            i+=3;continue
        if line.startswith('## '):
            refs=line=='## References';story.append(p(line[3:],'h2'));i+=1;continue
        if line.startswith('### '):
            story.append(p(line[4:],'h3'));i+=1;continue
        if line.startswith('!['):
            match=re.search(r'\]\(figures/(.+)\.png\)',line)
            drawing=FIGURES[match.group(1)]
            i+=1
            while i<len(lines) and not lines[i].strip():i+=1
            caption=p(lines[i].strip().strip('*'),'caption');i+=1
            story.append(KeepTogether([Spacer(1,6),drawing,caption]));continue
        if line.startswith('|'):
            block=[]
            while i<len(lines) and lines[i].startswith('|'):block.append(lines[i]);i+=1
            story.append(make_table(block));story.append(Spacer(1,9));continue
        if line=='$$':
            equations=[]
            while i<len(lines) and lines[i].strip()=='$$':
                i+=1
                while lines[i].strip()!='$$':i+=1
                i+=1;eq+=1;equations.append(Paragraph(EQUATIONS[eq],styles['equation']))
                while i<len(lines) and not lines[i].strip():i+=1
            lead=[]
            if story and isinstance(story[-1],Paragraph) and story[-1].style.name=='equationlead':
                lead.insert(0,story.pop())
                if story and isinstance(story[-1],Paragraph) and story[-1].style.name in ('h2','h3'):
                    lead.insert(0,story.pop())
            story.append(KeepTogether(lead+equations));continue
        if line.startswith('```'):
            i+=1;block=[]
            while not lines[i].startswith('```'):block.append(html.escape(lines[i]));i+=1
            i+=1;story.append(Paragraph('<br/>'.join(block),styles['code']));continue
        block=[line];i+=1
        while i<len(lines) and lines[i].strip():block.append(lines[i].strip());i+=1
        text=' '.join(block)
        if text.startswith('**Table '):
            st=ParagraphStyle('tablecaption',parent=styles['caption'],keepWithNext=True,textColor=INK)
            story.append(Paragraph(inline(text),st))
        else:
            para=p(text,'ref' if refs else 'body')
            if text.endswith(':'):
                lead=ParagraphStyle('equationlead',parent=styles['body'],keepWithNext=True)
                para=Paragraph(inline(text),lead)
            story.append(para)
    # Keep this short bibliography as one unit instead of leaving a few
    # references alone on the final page.
    reference_start=next((j for j,flow in enumerate(story) if isinstance(flow,Paragraph) and flow.style.name=='h2' and flow.getPlainText()=='References'),None)
    if reference_start is not None:
        story=story[:reference_start]+[KeepTogether(story[reference_start:])]
    output=OUT/'startup-investment-framework.pdf'
    doc=PaperDoc(str(output),pagesize=A4,rightMargin=62.36,leftMargin=62.36,
        topMargin=64,bottomMargin=60,title='Modeling Startup Investment as a System of Transformations',
        author='Kevin T.N',subject='Seed, growth, harvest, system decomposition and conditional investor exposure',
        creator='Startup Investment Framework paper builder',pageCompression=1)
    doc._bookmarks=[]
    doc.build(story,onFirstPage=footer,onLaterPages=footer)
    with fitz.open(output) as pdf:
        print(json.dumps({'pdf':output.name,'pages':len(pdf),'figures':len(FIGURES),'equations':eq}))

if __name__=='__main__':main()
