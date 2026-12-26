---
title: 'The Skills Computer Science Students Need Beyond Coding'
excerpt: "Beyond writing code: reading others' code, debugging, writing, estimating and working in a team, the skills that make CS students effective."
date: 2026-06-28
permalink: /posts/2026/06/the-skills-computer-science-students-need-beyond-coding/
tags:
  - computer-science
  - students
  - career
  - education
---

Imagine that you have just graduated and started your first job. You know two or three programming languages, you did well in algorithms, and on Monday morning you receive this message: "The export is broken. Some students are missing."

That is the complete specification. Computer science students spend most of their effort on languages, frameworks and algorithms, which is understandable, because these can be taught, practised and shown to other people. This message needs very little of that. The repair will turn out to be one line. Everything that stands between you and the line is a skill that exams rarely measure, and courses seldom teach on purpose.

## A question before the code

A textbook exercise tells you everything you need. A real request does not, usually because the person who wrote it does not know what you need either. Students who are used to clean problem statements often freeze here, as if the missing information were a sign that something had gone wrong.

It is only the normal beginning. You are allowed not to know yet. The way out is usually small: ask one precise question, or make an assumption and say it aloud, or build the simplest thing that can be tested. Here a question is enough. Which student is missing, and from which file? The answer comes back with a file attached, a class list as CSV, the format in which every line is a row and commas separate the columns. The student is not missing. Her surname is in one column, her first name in the next, and her grade has moved to where nobody was looking for it.

## Reading what somebody else wrote

Now you have to find the code that writes the file, and you did not write it. Much professional programming is like this. Reading is harder than writing, because the program follows another person's way of thinking, and often that of several people, one after another. The habit can be practised before you have a job: take a function from an open-source project, follow every branch, and follow the data from where it enters to where it leaves.

The export function is eight lines long, neat and well named. Perhaps a colleague wrote it, or perhaps an AI assistant did, since assistants now write a large share of first drafts. In both cases your job is to judge it, and good manners in the code prove nothing. Generated programs are often tidy and confident when they are wrong. Does this one handle an empty class? Does it close the file? Does it do what was asked, or something close to it? A student who can write code but cannot judge it will find that the easier half of the job has been automated.

## One comma

You could start changing things until the file looks right. That works in small programs, and it teaches you nothing, so it stops working when the programs grow. Investigating is slower at first. Write down what you expected and what you got, make a guess that could turn out to be false, and design a test for it.

One student's name was stored as "Surname, First name", with a comma in it. The guess is that the comma does the damage. So export two students, one with a comma and one without. If both come out badly, the guess was wrong and you have lost two minutes. If only the first one does, you have it: the function joins the fields with commas and never puts quotation marks around a field that already contains one.

If you are stuck before this point, there are two old remedies. *The Pragmatic Programmer* (1999) recommends explaining the code line by line to somebody, even to a rubber duck on the desk. "Here it puts a comma between the fields," you tell the duck, and then you stop talking. The other remedy is `git bisect`. If the export worked last week, it searches the commits by halves, and even among 500 of them it finds the guilty one in about nine steps.

## Writing it down

The repair is one line. The explanation is a little longer: names containing a comma split into two columns, fields are now quoted, and a test with such a name has been added. This takes two minutes to write. It saves the reviewer from guessing, and it answers the person who, three years from now, wonders why the quotation marks are there and would like to remove them.

Compare it with the message from Monday morning. If that had said which file, which student and what was expected, you would have saved an hour. Neither text needs elegant prose. They need to say what is true, without ambiguity, and leave out the rest. Most programs treat this kind of writing as optional, and I do not think it is.

## The person with the file

There is one visit left. Go to the person who reported the problem and watch while the file is used, without helping. This is uncomfortable and informative in about equal measure. You may discover that the file is opened, sorted by hand, and typed line by line into another system. The code is correct now, all the tests are green, and what this person needed was never a CSV file at all. No unit test could have told you that.

Languages and tools will go on changing, and Monday's message will look much the same. If I had to choose only one of these skills, I would choose writing. A clear bug report or a good commit message shows that the person has understood the problem, and in my experience the other skills tend to follow from that understanding. It is also the one that our curricula leave most to chance, and I think we should change that.
