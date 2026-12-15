# -*- coding: utf-8 -*-
"""Writes the two-page CV PDF: ../courses-pdfs/Sercan_Kulcu_CV.pdf

    python tools/make_cv_pdf.py

The text is a shorter, resume-style version of _pages/cv.md and lives in this file; when the
CV page changes, change the matching entry here and run the script. A4, Arial, ReportLab.
"""
import os

from reportlab.lib.colors import HexColor
from reportlab.lib.enums import TA_JUSTIFY
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (HRFlowable, KeepTogether, Paragraph, SimpleDocTemplate,
                                Spacer, Table, TableStyle)

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(os.path.dirname(REPO), 'courses-pdfs', 'Sercan_Kulcu_CV.pdf')

FONTS = 'C:/Windows/Fonts' if os.name == 'nt' else '/usr/share/fonts/truetype/msttcorefonts'
pdfmetrics.registerFont(TTFont('Arial', os.path.join(FONTS, 'arial.ttf')))
pdfmetrics.registerFont(TTFont('Arial-Bold', os.path.join(FONTS, 'arialbd.ttf')))
pdfmetrics.registerFont(TTFont('Arial-Italic', os.path.join(FONTS, 'ariali.ttf')))
pdfmetrics.registerFontFamily('Arial', normal='Arial', bold='Arial-Bold', italic='Arial-Italic')

NAVY = HexColor('#1f3864')
INK = HexColor('#1a1a1a')
GREY = HexColor('#5a5a5a')
RULE = HexColor('#c8c8c8')

NAME = ParagraphStyle('name', fontName='Arial-Bold', fontSize=20, leading=24, textColor=NAVY)
SUB = ParagraphStyle('sub', fontName='Arial', fontSize=10.5, leading=14, textColor=GREY)
CONTACT = ParagraphStyle('contact', fontName='Arial', fontSize=8.5, leading=12, textColor=GREY)
BODY = ParagraphStyle('body', fontName='Arial', fontSize=8.7, leading=11.6, textColor=INK, alignment=TA_JUSTIFY)
ENTRY_BODY = ParagraphStyle('entry', parent=BODY, leftIndent=6)
SECTION = ParagraphStyle('section', fontName='Arial-Bold', fontSize=10.5, leading=13, textColor=NAVY,
                         spaceBefore=9, spaceAfter=2)
TITLE = ParagraphStyle('title', fontName='Arial-Bold', fontSize=9.5, leading=12, textColor=INK)
WHEN = ParagraphStyle('when', fontName='Arial', fontSize=8.0, leading=12, textColor=GREY, alignment=2)
BULLET = ParagraphStyle('bullet', parent=BODY, alignment=0, leftIndent=16, bulletIndent=6, spaceAfter=2.5)
NOTE = ParagraphStyle('note', parent=BODY, fontName='Arial-Italic', fontSize=8.3, alignment=0, spaceBefore=3)

HEADER = [
    ('Sercan Külcü, Ph.D.', NAME),
    ('Assistant Professor of Computer Engineering · Giresun University', SUB),
    ('Giresun, Türkiye  |  sercankulcu@gmail.com  |  sercankulcu.github.io', CONTACT),
    ('ORCID 0000-0002-4871-709X  |  Google Scholar: Vd6pE1cAAAAJ  |  GitHub: sercankulcu', CONTACT),
]

SUMMARY = ('Assistant Professor of Computer Engineering with professional software engineering experience '
           'dating back to 2005, combining academic teaching and research with extensive hands-on experience '
           'in embedded, real-time and distributed software systems. Ph.D. research focused on low-power '
           'wireless communication technologies; current research spans deep learning based object detection '
           'in radar and sonar imagery, biomedical and agricultural image analysis, and wireless network protocols.')

EXPERIENCE = [
    ('Assistant Professor, Giresun University', '2023 – Present',
     'Teach Operating Systems, Data Structures and Algorithms, Microprocessors, Algorithmic Game Theory, '
     'Object-Oriented Programming with Java, and Introduction to Programming with Java. '
     'Prepare and continuously improve lectures, practical exercises, laboratory activities, assignments and '
     'examinations, combining theoretical instruction with hands-on programming practice. Assess student '
     'progress through coursework and examinations and provide constructive feedback.'),
    ('Teaching Assistant, Giresun University', '2015 – 2023',
     'Taught and developed course materials for Object-Oriented Programming with Java, Professional '
     'Mathematics and Professional English. Conducted tutorials and laboratory sessions, prepared exercises '
     'and assessments, and evaluated student performance.'),
    ('Leader Software Engineer, SDT Space and Defence Technologies', '2011 – 2015',
     'Developed digital data recorder systems based on real-time Linux distributions. Integrated software '
     'with multiple communication and avionics interfaces including MIL-STD-1553B, ARINC 429, CAN and '
     'Ethernet. Customized and optimized Linux kernels to meet project-specific functional and performance '
     'requirements, supporting system integration, testing and performance analysis.'),
    ('Senior Software Engineer, SDT Space and Defence Technologies', '2008 – 2011',
     'Developed embedded simulation software using VxWorks, C and C++. Researched guidance and control '
     'systems to improve the accuracy and reliability of simulation models, particularly for missile-system '
     'applications. Applied mathematical modeling techniques to simulation, guidance and control problems '
     'and designed software for resource-constrained embedded platforms.'),
    ('Software Engineer, SDT Space and Defence Technologies', '2005 – 2008',
     'Designed and implemented tactical environment simulation software with cross-functional teams. '
     'Developed software for Linux-based systems and integrated distributed simulations using High-Level '
     'Architecture and Distributed Interactive Simulation protocols. Established software testing procedures '
     'and participated in every stage of the software development lifecycle.'),
]

EDUCATION = [
    ('Ph.D. in Computer Engineering', 'Karadeniz Technical University, 2022',
     'Developed a simulation framework using the Cooja network simulator, incorporating a steerable smart '
     'antenna model, the 6TiSCH protocol and a configurable traffic generator, evaluated on throughput, '
     'energy consumption, reliability, packet delivery ratio, end-to-end delay and network lifetime. Also '
     'researched computer vision techniques for food science using Python and OpenCV.'),
    ('Ph.D. studies in Computer Engineering (not completed)', 'TOBB ETU, 2014 – 2017',
     'Worked on social media analysis: a web application that classifies Turkish tweets as positive or '
     'negative with five Weka models and a majority vote, with a labeled set of 6,000 Turkish tweets; and a '
     'semantic social network analysis system that models a Twitter user\'s network in RDF and OWL with '
     'Apache Jena and finds its communities. Course assignments also included a Connect Four game with a '
     'minimax computer player.'),
    ('M.S. in Information Systems', 'Hacettepe University, 2010',
     'Built a web-based collaborative dictionary platform in PHP and MySQL, and, as a course assignment, a '
     'C++ program in which the computer plays a three-card patience (solitaire) game.'),
    ('B.S. in Computer Engineering', 'Hacettepe University, 2006',
     'Projects included a Tetris game in x86 assembly, a B+ tree based file system in C++, a Java Swing '
     'client-server chat application, a Java web application for managing student records, and a computer '
     'vision application for license plate detection and vehicle speed estimation.'),
]

RESEARCH = [
    ('Object detection in radar and sonar imagery', 'deep learning models for maritime targets and '
     'autonomous surface vehicles, including tiled training and slice-aided inference.'),
    ('Biomedical image analysis', 'brain tumor classification, nucleus segmentation and automated colony counting.'),
    ('Food and agricultural image analysis', 'hazelnut grading and meat freshness classification, including '
     'interpretability and bias mitigation.'),
    ('Low-power wireless networks and IoT', 'the IETF 6TiSCH protocol, steerable smart antennas, scheduling and routing.'),
    ('Embedded and real-time systems', 'avionics software, simulation and resource-constrained platforms.'),
]

ARTICLES = [
    'Külcü, S. (2026). Enhancing Radar PPI-Based Maritime Object Detection Using Hybrid Preprocessing and '
    'Deep Learning Approach. <i>IEEE Access</i>, 14, 111715–111730.',
    'Külcü, S., &amp; Balpetek Külcü, D. (2026). Overcoming resolution constraints in automated colony '
    'counting via a high-performance deep learning framework using SAHI. <i>Scientific Reports</i>, 16, 24516.',
    'Külcü, S. (2026). High-Precision Marine Radar Object Detection Using Tiled Training and SAHI Enhanced '
    'YOLOv11-OBB. <i>Sensors</i>, 26(3), 942.',
    'Külcü, S. (2026). Radar image-based object detection and tracking for autonomous surface vehicles. '
    '<i>Turkish Journal of Maritime and Marine Sciences</i>, 12(1), 35–47.',
    'Külcü, S., Görmüş, S., &amp; Jin, Y. (2021). Integration of Steerable Smart Antennas to IETF 6TiSCH '
    'Protocol for High Reliability Wireless IoT Networks. <i>IEEE Access</i>, 9, 147780–147790.',
    'Görmüş, S., &amp; Külcü, S. (2019). Enabling space time division multiple access in IETF 6TiSCH '
    'protocol. <i>Turkish Journal of Electrical Engineering and Computer Sciences</i>, 27(6), 4151–4166.',
]

SKILLS = [
    ('Languages', 'C, C++, Java, Python, PHP, x86 assembly'),
    ('Embedded and real-time', 'VxWorks, real-time Linux, kernel customization'),
    ('Avionics and data buses', 'MIL-STD-1553B, ARINC 429, CAN, Ethernet'),
    ('Simulation', 'High-Level Architecture, Distributed Interactive Simulation, Cooja'),
    ('Data and vision', 'OpenCV, MySQL'),
]

LEFT, RIGHT, TOP, BOTTOM = 20 * mm, 20 * mm, 17 * mm, 18 * mm
WIDTH = A4[0] - LEFT - RIGHT


def rule(space_before=2, space_after=4):
    return HRFlowable(width='100%', thickness=0.6, color=RULE, spaceBefore=space_before, spaceAfter=space_after)


def section(title):
    return [Paragraph(title.upper(), SECTION), rule(1, 5)]


def entry(title, when, text):
    head = Table([[Paragraph(title, TITLE), Paragraph(when, WHEN)]], colWidths=[WIDTH * 0.68, WIDTH * 0.32])
    head.setStyle(TableStyle([('LEFTPADDING', (0, 0), (-1, -1), 0), ('RIGHTPADDING', (0, 0), (-1, -1), 0),
                              ('TOPPADDING', (0, 0), (-1, -1), 0), ('BOTTOMPADDING', (0, 0), (-1, -1), 1),
                              ('VALIGN', (0, 0), (-1, -1), 'BOTTOM')]))
    return KeepTogether([head, Paragraph(text, ENTRY_BODY), Spacer(1, 6)])


def footer(canvas, doc):
    canvas.saveState()
    canvas.setFont('Arial', 7.5)
    canvas.setFillColor(GREY)
    canvas.drawString(LEFT, 11 * mm, 'Sercan Külcü — Curriculum Vitae')
    canvas.drawRightString(A4[0] - RIGHT, 11 * mm, 'Page %d' % doc.page)
    canvas.restoreState()


def build():
    story = [Paragraph(t, s) for t, s in HEADER]
    story += [rule(6, 8), Paragraph(SUMMARY, BODY)]
    story += section('Professional Experience')
    story += [entry(*e) for e in EXPERIENCE]
    story += section('Education')
    story += [entry(*e) for e in EDUCATION]
    story += section('Research Interests')
    story += [Paragraph('<b>%s</b> — %s' % r, BULLET, bulletText='•') for r in RESEARCH]
    story += section('Selected Journal Articles')
    story += [Paragraph(a, BULLET, bulletText='•') for a in ARTICLES]
    story.append(Paragraph('Full publication list, including conference proceedings and theses: '
                           'sercankulcu.github.io/publications/', NOTE))
    story += section('Skills')
    story += [Paragraph('<b>%s</b> — %s' % s, BULLET, bulletText='•') for s in SKILLS]

    doc = SimpleDocTemplate(OUT, pagesize=A4, leftMargin=LEFT, rightMargin=RIGHT, topMargin=TOP,
                            bottomMargin=BOTTOM, title='Sercan Kulcu - Curriculum Vitae',
                            author='Sercan Kulcu', subject='Academic CV', invariant=1)
    doc.build(story, onFirstPage=footer, onLaterPages=footer)
    print('wrote', OUT)


if __name__ == '__main__':
    build()
