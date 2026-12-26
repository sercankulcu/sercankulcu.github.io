---
title: 'AI Coding Assistants Are Becoming Part Of The Editor'
excerpt: "How AI assistants like Copilot became part of the editor by 2024: where they help, where they guess, and why reading code now matters more than writing it."
date: 2024-03-24
permalink: /posts/2024/03/ai-coding-assistants-are-becoming-part-of-the-editor/
tags:
  - artificial-intelligence
  - programming
  - software
---

You open a Python file and type one line:

```python
def find_user(conn, name):
```

Before you have decided what comes next, the rest appears in grey:

```python
    return conn.execute(
        f"SELECT id, email FROM users WHERE name = '{name}'"
    ).fetchall()
```

You press Tab and it is yours. The example is made up, but the scene is ordinary by now. GitHub Copilot, which works like this, was a technical preview in June 2021 and opened to everybody a year later. Microsoft reports more than 1.3 million paid subscribers and over 50,000 organizations. In other windows, people ask ChatGPT or Claude to explain a function or write one, and Cursor, an editor made from VS Code, builds the whole program around such a conversation.

## Is the grey code any good?

Test it with the name Alice, and the function returns the right row.

Now try O'Brien. The apostrophe in the name closes the SQL string too early, and the database reports a syntax error. That is the lucky case. If somebody types `' OR '1'='1` into the search field, there is no error at all: the condition becomes true for every row, and the function hands over the whole table. This is SQL injection, one of the oldest holes in the book. The repair takes a few characters:

```python
    return conn.execute(
        "SELECT id, email FROM users WHERE name = ?", (name,)
    ).fetchall()
```

An assistant will often write the second version, and it will give you either of them in the same calm grey. The models learned from code that people had published, and people have published a lot of the first kind. Passwords in the source and unchecked input come from the same school.

## Where it saves time

The tool is far from useless. A real project seldom needs a complete program from a machine. It needs one function, a test for something that already exists, a regular expression, a database migration, or an explanation of old code. For such pieces, the assistant is very good.

It is best where thousands of people have written nearly the same thing before: a new class with its usual methods, or a standard interface. It is also quicker than the documentation when you have forgotten how to parse a date in JavaScript, or how to group and sum a table in pandas. It produces a first set of tests in seconds. Somebody still has to read them, because a test can agree with a wrong function very politely.

What these cases have in common is that you can see quickly whether the answer is right.

## Where it guesses

The trouble begins where you cannot see it. Sometimes the assistant calls a function that does not exist. The name is plausible, but the library has never heard of it. This is common with libraries that have changed between versions, and it is the harmless kind, since the program stops as soon as it gets there.

The more expensive guesses concern your own project. The model usually sees only a small part of it. Ask for a page where users can change their settings, and you may get a good page that checks the login in a different way from the other forty pages. It does not know what your team agreed on in the autumn, or why. Nothing in the code looks wrong.

## The cost of reading

All this moves the work from one place to another. Writing code has become cheaper. Reading it has not: understanding what those three lines really do, and not what they seem to do, takes as long as before. Nor has deciding whether they belong in the system at all.

A strong programmer gains from this, since a glance at the quotation marks around `{name}` is enough. A beginner receives the same lines and has no reason to stop. Weak code often used to look untidy, but now it arrives well formatted.

And how does one learn to give that glance? Mostly by having written such a function, seen it fail and found out why. A student who asks for the solution before trying the problem skips the part in which judgement is made. The same tool can also do the opposite. It can explain an idea in smaller steps, or show a simpler example and leave the exercise alone.

I expect that we will soon stop talking about these assistants. Autocomplete was once a feature worth mentioning, and today it is a part of typing. The grey text will probably go the same way, and nobody will ask any more whether you use it. The apostrophe in O'Brien will still be there, and somebody will have to think of it before pressing Tab.
