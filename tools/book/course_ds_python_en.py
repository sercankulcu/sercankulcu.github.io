# -*- coding: utf-8 -*-
"""Data Structures with Python kitabi: 14 ders notu + sozluk eki (Ingilizce)."""
import notes_book

PREFACE = '''
<p>How fast a program runs often depends on how it stores its data. This book presents the basic ways
of arranging data and shows which operations each of them makes fast. The examples are in Python. We
build each structure from scratch first, and then compare it with the tools Python already has:
<code>list</code>, <code>dict</code>, <code>set</code>, <code>deque</code> and
<code>heapq</code>.</p>

<p>The book has four parts. __PARTS__</p>

<p>You should be able to write functions, lists, dictionaries and classes in Python. The first eleven
chapters of <em>Programming with Python</em> cover all of this.</p>

<p>Each chapter opens with what you should be able to do by the end of it. Definitions, theorems,
worked examples and common mistakes are set in named boxes. Below the code you will find the output
it really produces, and step-by-step traces show how each result comes about. A chapter closes with
a summary, <em>Test Yourself</em> questions with their answers, and references. A glossary at the
end of the book explains the terms, one sentence each.</p>
'''

notes_book.setup(
    globals(),
    lang='en',
    folder='ds_python',
    course_page='data-structures-with-python.md',
    glossary='Dictionary.html',
    title='Data Structures with Python',
    subtitle='Design, Analysis and Practice',
    extra_css=['../python/slides/deck/python.css'],
    output='ds_python/Data-Structures-with-Python.pdf',
    meta={'/Author': 'Sercan Külcü',
          '/Subject': 'A textbook on data structures in Python: algorithm analysis, arrays, linked lists, stacks, queues, trees, heaps, hash tables and graphs',
          '/Keywords': 'data structures, Python, algorithm analysis, trees, graphs, textbook'},
    preface=PREFACE,
    colophon='''<p>The slides, the study questions, the simulators and the notes that run code in the browser are on that page.</p>''',
)
