# -*- coding: utf-8 -*-
"""Algorithms with Python kitabi: 11 ders notu + sozluk eki (Ingilizce)."""
import notes_book

PREFACE = '''
<p>Two algorithms can solve the same problem, and one of them may finish in a second while the other
needs a day. This book explains where that difference comes from. It shows how to argue that an
algorithm is correct, how to work out the time and memory it needs, and which method to pick for
sorting, searching, graphs and strings. The examples are in Python.</p>

<p>The book has three parts. __PARTS__</p>

<p>You should be able to write functions and classes in Python and know lists, dictionaries, stacks and
queues. <em>Programming with Python</em> and <em>Data Structures with Python</em> cover these.</p>

<p>Each chapter opens with what you should be able to do by the end of it. Definitions, theorems,
worked examples and common mistakes are set in named boxes. Below the code you will find the output
it really produces, and step-by-step traces show how each result comes about. A chapter closes with
a summary, <em>Test Yourself</em> questions with their answers, and references. A glossary at the
end of the book explains the terms, one sentence each.</p>
'''

notes_book.setup(
    globals(),
    lang='en',
    folder='alg_python',
    course_page='algorithms-with-python.md',
    glossary='Dictionary.html',
    title='Algorithms with Python',
    subtitle='Design, Analysis and Practice',
    extra_css=['../python/slides/deck/python.css'],
    output='alg_python/Algorithms-with-Python.pdf',
    meta={'/Author': 'Sercan Külcü',
          '/Subject': 'A textbook on algorithms in Python: complexity, sorting, searching, graph algorithms and string algorithms',
          '/Keywords': 'algorithms, Python, complexity, sorting, searching, graphs, strings, textbook'},
    preface=PREFACE,
    colophon='''<p>The slides, the study questions, the simulators and the notes that run code in the browser are on that page.</p>''',
)
