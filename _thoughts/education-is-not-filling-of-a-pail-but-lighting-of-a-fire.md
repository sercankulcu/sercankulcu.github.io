---
title: 'Teaching Should Leave Something Unfinished'
date: 2021-07-21
description: "Good teaching explains enough to prevent helplessness and leaves enough open to keep curiosity alive. An open question carries the lesson home."
tags:
  - education
  - learning
---

"Education is not the filling of a pail, but the lighting of a fire." The line is usually credited to W. B. Yeats, but [there's no good evidence that he said it](https://quoteinvestigator.com/2013/03/28/mind-fire/). The idea is much older. In his essay [*On Listening*](https://penelope.uchicago.edu/Thayer/E/Roman/Texts/Plutarch/Moralia/De_auditu*.html), Plutarch wrote that the mind is less like a vessel to be filled than like wood that needs kindling, so that it can catch fire and go on searching for the truth by itself. I like the original better than the slogan, because it doesn't pretend the wood is unimportant. You can't light a fire without fuel.

So please don't read this as an argument against clear instruction. Students need fundamentals, and nobody can rediscover every theorem or algorithm from scratch. When I see a student lost in a topic, the usual cause is a basic idea that nobody explained well enough. Confusion isn't a teaching method.

And yet a lesson can be complete and leave nothing behind. The definitions were covered, the examples were solved, the students copied the notes, and the teacher walked out feeling that the hour had gone well. A few weeks after the exam, almost nothing of it survives. Other lessons, no better prepared, stay alive for years. I think the difference is often a question that the lesson didn't fully close. Why does this algorithm fail here? What would happen if we changed this assumption? A question like that comes back on the bus, or while the student is half asleep, and each time it brings part of the lesson back with it.

Take binary search, which every [algorithms course](/teaching/algorithms/) teaches in the first weeks. Once students can find a value in a sorted array, ask them what should happen when the same value appears several times. Finding any match and finding the first match are different tasks. Suddenly the familiar loop contains something the worked example didn't settle. Should the search stop when it finds the value, or keep going left? What happens to the boundaries? Most students who try this will write an off-by-one error at least once, and that error teaches them more about the loop than the clean version did.

There's an even better question hidden in the same ten lines. The textbook finds the middle of the array with `(low + high) / 2`, and it looks too simple to be wrong. It was also in Java's own library for about nine years. Then somebody used it on an array big enough for the sum to overflow, and the middle became a negative number. In 2006 Joshua Bloch, who had written that code, published a note with the title ["Nearly All Binary Searches and Mergesorts are Broken"](https://research.google/blog/extra-extra-read-all-about-it-nearly-all-binary-searches-and-mergesorts-are-broken/). You can give a class the correct formula and they'll copy it down. Or you can tell them the line has a bug in it, and stop there.

I find the stopping very hard. A student asks something at the end of class and I want to give the full answer before they leave, because clarity feels like success. Sometimes that's right. But if I settle every edge case in the last five minutes, the student goes home with a note instead of a question, and notes are easy to forget.

It's a strange double task. You have to explain enough that confusion doesn't become helplessness, and leave enough open that there's still something to do. The right balance differs for every group, and even for two students at the same desk. A productive puzzle for one is a wall for the other. Most weeks I don't get it right, and I find out afterwards, from the questions that do or don't arrive by email.

Projects help, because they don't close neatly. A student who has to make a program read a messy file, where half the lines have an extra comma, discovers that the subject is larger than the explanation. Beyond that, a teacher can't produce curiosity on command. We can leave some time for it, choose problems that reward a second look, and be visibly glad when someone asks "but what if?"

What if, for example, the array is empty?
