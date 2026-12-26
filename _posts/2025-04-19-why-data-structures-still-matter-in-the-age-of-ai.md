---
title: 'Why Data Structures Still Matter in the Age of AI'
excerpt: "Why students still need data structures when AI writes code: two correct lines that take three minutes, the set that repairs them, and AI as a second voice."
date: 2025-04-19
permalink: /posts/2025/04/why-data-structures-still-matter-in-the-age-of-ai/
tags:
  - algorithms
  - artificial-intelligence
  - education
---

Suppose a shop wants to send a letter to its customers, but not to those who have unsubscribed. You ask an AI assistant for the code, and a second later you have it:

```python
def recipients(customers, unsubscribed):
    return [c for c in customers if c not in unsubscribed]
```

It is short, readable and correct. You try it with ten addresses, and it works. I sometimes hear a simple question: if AI can write code like this, do students still need to learn data structures? I think they do, maybe even more than before, and these two lines are a good place to see why.

## Two brackets and three minutes

The interesting part is `not in`. If `unsubscribed` is a list, Python has no better way than to walk through it from the beginning for each customer. With ten customers nobody notices. With 1,000 customers and 1,000 other addresses, it means up to a million comparisons, which take a few hundredths of a second. With 100,000 of each it means up to ten billion, and on an ordinary PC the two lines need more than three minutes.

Now change one thing:

```python
def recipients(customers, unsubscribed):
    blocked = set(unsubscribed)
    return [c for c in customers if c not in blocked]
```

A set is a hash table. It calculates from the address itself where that address should be, and looks there, so the average time does not depend on how many addresses are stored. The same 100,000 customers are now finished in less than a tenth of a second.

Both versions give the same answer, and every small test accepts both. The difference appears when the shop has grown and the program is in use, which is the most expensive time to discover it. The assistant may well give you the good version at once. But if it gives you the first, the variable names will be just as good and the comments just as confident. Clean code is where a poor choice of structure hides best, and only somebody who knows what a list has to do when it is asked `in` will stop at that line.

## The same question in other places

This is why I do not see data structures as a collection of exam topics. Each of them is an answer to a question about what the program will need to do often.

If the last thing to arrive must be the first to leave, you want a stack. The undo command of your editor works like this, and so do function calls in nearly every programming language. If waiting should be fair, you want a queue, as in the print jobs of an office or the messages between two servers.

If you need things in order and must also find them quickly, you want a tree. A balanced search tree with a million entries finds any of them in about twenty comparisons, because every comparison throws away half of what is left. Most databases keep their indexes in a relative of this tree. The hash table from our example would be faster for one address, but it cannot tell you which address comes next in the alphabet. And if the connections are the problem itself, as in a road map or in packages that depend on other packages, you have a graph.

An assistant can write any of these for you. It cannot know that your shop will ask for the customers in alphabetical order next month, unless you know that it is worth saying.

## A second voice

I do not think students should avoid AI tools. It would not be realistic, and it would waste an opportunity. I prefer to use them as a second voice.

Take the first version of `recipients` and ask what happens when the input grows from one thousand to one million. Ask for another solution and compare the two. Ask why a heap is better than a sorted array for a priority queue. Then do not believe the answer yet. Run it with larger and larger inputs and watch the time. Trace a small case by hand, change the input and see what breaks.

Some of it still has to be slow. Five boxes drawn on paper sometimes explain an array better than a long piece of code. A rotation in a tree is much easier to remember when you have drawn it yourself than when you have read about it in a textbook. The [Data Structures course](/teaching/data-structures/?lang=en) on this site has interactive simulators for [hash tables](/files/data_structures/slides/Chapter_12_Hash_Table_Simulator.html) and [binary search trees](/files/data_structures/slides/Chapter_10_Binary_Search_Tree_Simulator.html), if you want to watch the structures at work, but I would keep the paper next to them.

The tools will go on changing, and the syntax is easier to get than it has ever been. I still believe in teaching the fundamentals, because the habit of asking what a program will have to do a million times lasts longer than any particular tool. In our example it takes one extra line, but somebody has to know that the line is missing.
