# -*- coding: utf-8 -*-
"""Programming with Python kitabi: 14 ders notu + sozluk eki (Ingilizce)."""
import notes_book

PREFACE = '''
<p>This book is for people who are writing their first programs. It assumes no earlier
experience. It begins with programs of a single line and ends with a small data analysis,
from reading the file to drawing the chart, and it moves in steps small enough to follow at
home. The chapters come in the same order as the slides of the course Programming with
Python.</p>

<p>The book has four parts. __PARTS__</p>

<p>Each chapter opens with what you should be able to do by the end of it. Definitions, worked
examples and common mistakes are set in named boxes. Below every piece of code you will find
the output it really produces. Reading helps, but typing the examples and changing them helps
more. A chapter closes with a summary, <em>Test yourself</em> questions with their answers, and
a short list of references. A glossary at the end of the book explains the terms, one sentence
each.</p>

<p>The examples use Python 3. For the first twelve chapters Python itself is all you need; the
last two also use NumPy, pandas and Matplotlib. On the web pages of the notes you can run and
edit every example in the browser, without installing anything.</p>
'''

notes_book.setup(
    globals(),
    lang='en',
    folder='python',
    course_page='programming-with-python.md',
    glossary='Dictionary.html',
    title='Programming with Python',
    subtitle='From a First Program to Data Analysis',
    output='python/Programming-with-Python.pdf',
    extra_css=['slides/deck/python.css'],
    meta={'/Author': 'Sercan Külcü',
          '/Subject': 'An introduction to programming with Python: variables, decisions, loops, functions, strings, '
                      'lists, dictionaries, files, classes, recursion, NumPy and pandas',
          '/Keywords': 'Python, introduction to programming, NumPy, pandas, Matplotlib, textbook'},
    preface=PREFACE,
    colophon='''<p>The slides, the study questions and the notes that run code in the browser are on that page.</p>''',
)
