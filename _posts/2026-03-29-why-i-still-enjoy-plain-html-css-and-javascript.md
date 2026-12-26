---
title: 'Why I Still Enjoy Plain HTML, CSS, and JavaScript'
excerpt: "Why plain HTML, CSS and JavaScript still feel good in 2026: a short feedback loop, fewer dependencies and pages that keep working for years."
date: 2026-03-29
permalink: /posts/2026/03/why-i-still-enjoy-plain-html-css-and-javascript/
tags:
  - programming
  - javascript
  - web
---

Suppose you need a clock that counts down from ten minutes, large enough to be read from the back of a room. In March 2026 there are many ways to begin. You can choose a framework, or a framework built on top of a framework, let a tool create the project and a package manager fill it, and have several hundred files before the first number appears. Or an AI assistant can do all of this for you while you watch.

I still enjoy opening an empty HTML file and starting with almost nothing. This is the whole clock:

```html
<!DOCTYPE html>
<html lang="en">
<meta charset="utf-8">
<title>Countdown</title>
<style>
  body  { font: 20vw monospace; text-align: center; }
  .last { color: crimson; }
</style>

<p id="clock"></p>

<script>
  const clock = document.getElementById('clock');
  const end = Date.now() + 10 * 60 * 1000;

  function tick() {
    const left = Math.max(0, Math.round((end - Date.now()) / 1000));
    const seconds = String(left % 60).padStart(2, '0');
    clock.textContent = Math.floor(left / 60) + ':' + seconds;
    clock.classList.toggle('last', left < 60);
  }

  tick();
  setInterval(tick, 250);
</script>
</html>
```

Save it as `clock.html`, double-click it, and it runs.

## Save, refresh, look

The pleasure begins when you change something. Is the number too small? Write `25vw`, save, refresh, and it is larger. Should it turn red two minutes before the end instead of one? Change `left < 60` to `left < 120`. There is no build to wait for and no server to configure.

This does something to the way you think. When every change costs a few seconds of waiting, you plan more carefully before you make one, and for some work that is the better habit. When the result is there at once, you try things. While I am still finding out what I want, I prefer the second way.

## A file you can read to the end

The clock has another good quality: you can read all of it. The structure, the style and the behavior are in one place, and a person who opens the file can go from the first line to the last without asking which module imports which. A student can see that the clock compares the time with a fixed end and does not simply subtract one every second, and can then try the other way and find out what goes wrong.

The file will also age well. There is no list of packages that will be out of date next year, and nothing that has to be built again. If you find it in an old folder in five years, a double click should still be enough, and that is worth more for a small tool than an impressive architecture.

You can go surprisingly far like this before the method becomes uncomfortable. A quiz that gives an answer after every question fits into one file, and so does a drawing program or a simple game on a canvas. A page can even make your photographs smaller without uploading them anywhere. People underestimate this because they think of the browser as the place where the finished product is shown. It is a capable machine for running programs, and it is already installed on every device you are likely to meet.

## Where one file is not enough

I am not arguing against frameworks. Imagine that the clock becomes a system for examinations, with accounts, rooms, timetables and ten engineers working on it at once. Nobody could keep that in a single file. The engineers would soon miss type checking, shared conventions and a clear list of dependencies. Frameworks were made by people who had exactly these troubles.

What I question is the habit of starting there. A framework is often chosen because the team already knows it, or because one plain file does not look professional. Then the clock has dependencies to update, a build to configure and an environment to restore before anybody can change a color. A project that is complete as one file can stay one file.

## View source

The early web had a quality that is easy to forget. When you liked a page, you could look at its source, copy a piece, change it and see at once what happened. Between learning your first tag and having something of your own on the screen there was perhaps one evening.

That door has not been closed. The browser still opens an empty file as willingly as it ever did, and I like keeping a few things around that are simple enough to be understood by whoever looks inside.
