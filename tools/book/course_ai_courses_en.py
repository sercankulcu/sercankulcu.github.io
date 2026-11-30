# -*- coding: utf-8 -*-
"""Guide to AI and Data Courses (English): 40 chapters, 40 lecture notes + glossary appendix.

On the course page Chapter 1 sits under "## Course Map" and Chapter 40 under "## Wrap-Up"
(neither is a part). In the book Chapter 1 opens the contents before Part I (like the course
maps of the other books) and Chapter 40 closes it as "Part VII · Wrap-Up".
"""
import notes_book

PREFACE = '''
<p>There is no single course in AI and data. From machine learning to computer vision, from
data mining to information theory, there are dozens of courses that build on one another,
overlap, and often use the same methods to answer different questions. This book is a map for
students who want to see the field as a whole before choosing their electives. It is made from
the notes of the Guide to AI and Data Courses at the Department of Computer Engineering,
Giresun University.</p>

<p>The book groups thirty-eight courses into six parts; a seventh, one-chapter part closes it. __PARTS__ The first chapter introduces
the map of the field, the kinds of relation between courses and the criteria used to compare
them; the last chapter puts all courses side by side, separates the pairs that are often
confused and suggests roadmaps by interest.</p>

<p>Every course chapter follows the same layout. It opens with the question the course asks,
a short history and its core concepts. The course's three central ideas follow, each with a
worked example small enough to trace by hand; <em>Common mistake</em> boxes show the most
frequent misconceptions. Then come how the course is taught, its prerequisites, where it
overlaps with and differs from its neighbors, its applications, risks and tools. The chapter
closes with a summary, <em>Test Yourself</em> questions with their answers and references. The
glossary at the end of the book defines each key term in a sentence and names the chapter
that introduces it.</p>

<p>This book does not replace the courses: each chapter covers what a student learns in the
first week of a course and where that course sits on the map. To learn a course in depth, use
the references at the end of its chapter. The slides of every chapter, with their interactive
example, are on the course page.</p>
'''

notes_book.setup(
    globals(),
    lang='en',
    folder='ai_courses',
    course_page='ai-courses.md',
    # Chapter 1 (map of the field): at the top of the contents, before Part I
    intro=[('notes/Chapter_01_Map_of_the_Field_Lecture_Notes.html', 'harita')],
    glossary='Dictionary.html',
    title='Guide to AI and Data Courses',
    subtitle='A Map of the Field, Its Courses and Roadmaps',
    output='ai_courses/Guide-to-AI-and-Data-Courses.pdf',            # under courses-pdfs/
    meta={'/Author': 'Sercan Külcü',
          '/Subject': 'A textbook introducing thirty-eight AI and data courses: the question each asks, '
                      'its core ideas, its relation to neighboring courses, and roadmaps',
          '/Keywords': 'artificial intelligence, machine learning, data science, deep learning, course guide, textbook'},
    preface=PREFACE,
    colophon='''<p>The slides, their interactive examples and the glossary are on that page.</p>''',
)

notes_book.add_closing_part(COURSE, 'Wrap-Up')    # noqa: F821  (defined by setup())
