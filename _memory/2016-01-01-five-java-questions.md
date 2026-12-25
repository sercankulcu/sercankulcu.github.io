---
title: "Five Java Questions"
date: 2016-01-01
period: academia
description: "In 2016 I passed an academic exam with five short Java questions in it. All of them asked the same thing: what exactly does this program print?"
tags:
   - academia
   - programming
   - students
---

In 2016 I took an academic exam, and I passed it. Part of it was five short questions about Java. Each of them was only a few lines long, and each of them asked the same thing: what does this program print?

The first one took a line of text and turned it round. The answer was the same line, backwards. The strange part was the last line, `System.out.println(backup)`. It only works because Java has a special `println` for character arrays. If you join the same array to a string with a `+`, you get something like `[C@1b6d3586`.

In the second one there was an `if` and an `else if`. The first condition is false, so its two lines never run. If you're in a hurry, you run them anyway and get 12210. The right answer is 9900.

The third and the fourth added up the numbers below 1000, first with a `for` loop and then with a `while` loop. The answer is 499500 both times. If you got 500500, you added the 1000 as well.

The fifth one divided 32 by two until it was 1, and counted the steps. There are five. There was also a variable that did nothing at all. It was only there to worry you.

None of them is difficult. You only have to read the program that is on the paper, and not the one that you expect.

Now I [teach Java](/teaching/object-oriented-programming-with-java/) myself, and I ask my students the same question. If you'd like to try, the [five questions](https://github.com/sercankulcu/five-java-questions) are on GitHub. The answers are there too, so be careful where you look.
