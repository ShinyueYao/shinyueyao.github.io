"""Build the homepage's one-page CV. Requires reportlab. Run from any directory."""
from pathlib import Path
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib import colors
from reportlab.lib.enums import TA_RIGHT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable, KeepTogether

FONT_DIR = Path('/System/Library/Fonts/Supplemental')
for name, filename in [('CVSerif','Times New Roman.ttf'), ('CVSerif-Bold','Times New Roman Bold.ttf'), ('CVSerif-Italic','Times New Roman Italic.ttf'), ('CVSerif-BoldItalic','Times New Roman Bold Italic.ttf'), ('CVSans','Arial.ttf')]:
    pdfmetrics.registerFont(TTFont(name, str(FONT_DIR / filename)))
pdfmetrics.registerFontFamily('CVSerif',normal='CVSerif',bold='CVSerif-Bold',italic='CVSerif-Italic',boldItalic='CVSerif-BoldItalic')

ROOT = Path(__file__).resolve().parents[1]
INK = colors.HexColor('#252525')
BLUE = '#235b8e'
MUTED = colors.HexColor('#626262')
WIDTH = A4[0] - 112
styles = {
    'body': ParagraphStyle('Body', fontName='CVSerif', fontSize=10.5, leading=12.5, textColor=INK),
    'name': ParagraphStyle('Name', fontName='CVSerif', fontSize=25, leading=28, textColor=INK, spaceAfter=6),
    'contact': ParagraphStyle('Contact', fontName='CVSans', fontSize=9, leading=12, textColor=MUTED),
    'section': ParagraphStyle('Section', fontName='CVSerif', fontSize=13.5, leading=17, textColor=INK),
    'date': ParagraphStyle('Date', fontName='CVSerif', fontSize=10, leading=12.5, textColor=MUTED, alignment=TA_RIGHT),
    'small': ParagraphStyle('Small', fontName='CVSerif', fontSize=10, leading=12, textColor=MUTED),
}
def p(text, style='body'):
    return Paragraph(text, styles[style])
def link(url, text):
    return f'<a href="{url}" color="{BLUE}">{text}</a>'
story = []
def section(title):
    story.extend([Spacer(1, 9), p(title, 'section'), Spacer(1, 3), HRFlowable(width='100%', thickness=.45, color=colors.HexColor('#cccccc')), Spacer(1, 5)])
def entry(title, dates, details):
    table = Table([[p(f'<b>{title}</b>'), p(dates, 'date')]], colWidths=[WIDTH-123,123])
    table.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),0),('RIGHTPADDING',(0,0),(-1,-1),0),('TOPPADDING',(0,0),(-1,-1),0),('BOTTOMPADDING',(0,0),(-1,-1),0)]))
    story.append(KeepTogether([table, *[p(d) for d in details], Spacer(1,5)]))

story.extend([p('Xinyue Yao','name'),p('M.Phil. Student in Computer Science<br/>The Chinese University of Hong Kong, Shenzhen'),Spacer(1,6)])
story.append(p(' &nbsp; | &nbsp; '.join([
    link('mailto:xinyue.yao.cs@gmail.com','xinyue.yao.cs@gmail.com'),
    link('https://shinyueyao.github.io/','shinyueyao.github.io'),
    link('https://scholar.google.com/citations?user=ZOf_esUAAAAJ','Google Scholar'),
]), 'contact'))
section('Research Interests')
story.extend([p('<b>3D/4D Generation.</b> Generating articulated objects and dynamic 3D scenes.'),Spacer(1,4),p('<b>Simulation &amp; Embodied AI.</b> Learning robot manipulation from video and simulated demonstrations.')])
section('Education')
entry('The Chinese University of Hong Kong, Shenzhen','2025 - 2027 (expected)', ['M.Phil. in Computer Science &nbsp; | &nbsp; GPA: 3.5/4.0', 'Advisor: Prof. '+link('https://scholar.google.com/citations?user=Mf9VHRcAAAAJ','Kui Jia')])
entry('Zhejiang University','2021 - 2025', ['B.E. in Robotics Engineering &nbsp; | &nbsp; GPA: 3.69/4.0','Chu Kochen Honors College; College of Control Science and Engineering'])
section('Publications')
# Abstract sources are recorded in cv/README.md; publication links are omitted from the PDF.
publications = [
    ('DemoFoundry: Toward Scalable Photorealistic Robot Data with Coding Agents and Generative Rendering',
     'R. Wang*, <b>X. Yao*</b>, X. Zhou*, Y. Deng, Y. Su, K. Jia &nbsp;&nbsp; <i>* Equal contribution</i>',
     'Preprint, arXiv:2611.34671, 2026',
     'Coding agents generate robot demonstrations in simulation. A video model renders photorealistic observations synchronized with the simulated actions and robot states.'),
    ('ZAP: Zero-Shot Assembly Planning with Vision-Language Models',
     'L. Peng, Y. Wang, C. Lv, W. Jiang, L. Xu, J. Mei, <b>X. Yao</b>, Y. Liu',
     'European Conference on Computer Vision (ECCV), 2026',
     'A vision-language model infers how parts fit together from multiple views and plans a robot assembly sequence without a task-specific CAD model or assembly manual.'),
    ('PAct: Part-Decomposed Single-View Articulated Object Generation',
     'Q. Liu, <b>X. Yao</b>, S. Zhang, Y. Deng, G. Liu, Z. Liu, K. Jia',
     'ACM SIGGRAPH Asia, 2026',
     'Generates articulated 3D assets from a single image using part-aware latent representations, jointly modeling geometry and motion. Enables fast inference without per-instance optimization.'),
    ('GAT-Grasp: Gesture-Driven Affordance Transfer for Task-Aware Robotic Grasping',
     'R. Wang, H. Zhou, <b>X. Yao</b>, G. Liu, K. Jia',
     'IEEE/RSJ International Conference on Intelligent Robots and Systems (IROS), 2025',
     'Uses hand gestures to guide task-specific grasp poses by retrieving affordance knowledge from human-object interaction videos. Generalizes to unseen objects and clutter without object priors.'),
]
for title, authors, venue, summary in publications:
    details = [p('<b>'+title+'</b>'), p(authors), p('<i>'+venue+'</i>','small')]
    if summary:
        description = p(summary)
        _, height = description.wrap(WIDTH, 1000)
        assert height <= styles['body'].leading * 2 + .1, 'Publication summary exceeds two lines'
        details.extend([Spacer(1, 2), description])
    story.append(KeepTogether([*details, Spacer(1, 6)]))
section('Experience')
entry('DexForce Technology Co., Ltd.','Aug. 2026 - Present',['Embodied AI Research Intern'])
entry('The Chinese University of Hong Kong, Shenzhen','Aug. 2025 - Present',['M.Phil. Student'])
entry('The Chinese University of Hong Kong, Shenzhen','Sept. 2024 - June 2025',['Research Intern'])
entry('APRIL Lab, Zhejiang University','Mar. 2024 - Aug. 2024',['Research Intern'])

def footer(canvas, doc):
    canvas.saveState()
    canvas.setStrokeColor(colors.HexColor('#dedede'))
    canvas.setLineWidth(.4)
    canvas.line(50, 36, A4[0]-50, 36)
    canvas.setFont('CVSans',8)
    canvas.setFillColor(MUTED)
    canvas.drawString(50,23,'Xinyue Yao')
    canvas.drawRightString(A4[0]-50,23,str(doc.page))
    canvas.restoreState()

doc = SimpleDocTemplate(str(ROOT/'CV.pdf'), pagesize=A4, rightMargin=50,leftMargin=50,topMargin=38,bottomMargin=47,title='Xinyue Yao - Curriculum Vitae',author='Xinyue Yao')
doc.build(story,onFirstPage=footer,onLaterPages=footer)
print(ROOT/'CV.pdf')
