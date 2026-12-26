---
title: 'What Makes a Good Programming Assignment?'
excerpt: "What makes a programming assignment teach: a clear learning goal, narrow scope, a small story, clear specifications, and designs that hold up in the age of AI."
date: 2025-09-27
permalink: /posts/2025/09/what-makes-a-good-programming-assignment/
tags:
  - education
  - programming
---

Here is an assignment that looks thorough. "Write a program that manages the members of a library using a hash table. Read the members from a file. Show a menu for adding, deleting, searching and listing. Check all input for errors. Print the list as a formatted table. Use classes."

A student who receives it will be busy for a week. Most of the week will go to the file, the menu, the columns of the table and the user who types a letter where a number was expected. The hash table takes perhaps an hour, and it could be replaced with a plain list without anybody noticing. The program would still pass. That is the flaw I would like to repair here, step by step.

## What should they understand on Friday?

The sentence that is missing from the assignment is the one the teacher should write first: after this task, the student understands something that he did not understand before. "Practice programming" is too vague to help. "See why a hash table finds a record without looking at all the others, and when it fails to do so" is a goal, and now the rest can be judged by it.

Then the problem has to need the idea. A library with twenty members does not need a hash table. So let there be 50,000 members, and let 50,000 cards be read at the gate in one run. With a list, a search looks at about 25,000 members on average, and the whole run costs about 1.25 billion comparisons. With a reasonable hash table, each search needs one or two. The student can feel the difference while he waits.

## A smaller task with a gate in it

Now most of the original text can go. The menu, the input checks and the formatted table are respectable topics, but they belong to another week. The members can come from a ready-made function. What remains is one structure and two operations, `insert` and `find`, and the student's time is spent there.

I would keep the library gate. A story of one or two sentences gives the structure a visible job, in the same way that a queue is easier to understand as people waiting at a service desk, and a stack as the undo command in an editor. Nobody needs to know the librarian's name.

What the short version needs is precision, because a misunderstanding in the first five minutes grows for the rest of the week. A small example prevents most of it:

```
members:  20250417  Elif
          20231102  Deniz

scan 20250417  ->  Elif
scan 20240001  ->  unknown card
```

Add what should happen when the same card is inserted twice, and when there are no members at all, and the student can stop guessing what the teacher meant. How to deal with collisions, how large to make the table and what to call the functions should stay open.

## The assistant has already solved it

There is one more difficulty. An AI assistant writes a correct hash table in seconds, and by now every student knows it. If the working program is all we ask for, we will collect working programs from people who cannot explain them. Forbidding the assistant does not change much. It is better to ask for something in which the program is only the beginning.

Our gate offers a nice possibility. The first four digits of a card are the year in which the member joined. Give the students a finished table whose hash function uses only those four digits, and tell them that the gate has become slow. The code is short and tidy, and every answer it gives is correct. But if the members joined over ten years, the 50,000 cards share ten places, and each search walks through some 2,500 members before it finds the right one. Ask them to find out why, to repair it, and to show with a count of comparisons that it is repaired. Then ask in which case the old function would have been good enough.

A student may still use an assistant for this, and may even learn from it. But he will have to run the program, count, compare and explain, and two minutes of conversation will show whether he has done so.

## The part you cannot assign

The new version is shorter than the old one and harder to finish without understanding it. It is also easier to mark, which teachers are allowed to enjoy.

The most satisfying result is one that no specification can demand. Now and then a student hands in something extra: a test with a strange case that nobody mentioned, or a comment explaining why he chose one table size and not another. It does not happen often. But for a moment the assignment has stopped being homework and has become the student's own problem, and I think a small, clear task leaves more room for that than a large one.
