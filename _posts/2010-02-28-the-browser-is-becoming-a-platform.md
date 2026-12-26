---
title: 'The Browser Is Becoming A Platform'
excerpt: "How Chrome's fast JavaScript, HTML5 features and Google Docs turned the browser into an application platform in 2010, and what it still could not do well."
date: 2010-02-28
permalink: /posts/2010/02/the-browser-is-becoming-a-platform/
tags:
  - web
  - javascript
  - technology
---

When people ask me what it means that the browser is becoming a platform, I show them Google Docs. Open a document in one browser window and the same document in another, and type a sentence in the first. After a short delay it appears in the second. Nothing has been installed. It could be a Windows machine here and a Mac on the other side of the world.

This was not possible in a browser a few years ago. The browser was a program for reading documents, HTML described the documents, and JavaScript was there for small touches: checking a form, opening a menu, changing a picture under the mouse. Whoever wanted a word processor bought a box with a disc in it. Now people write their reports in Google Docs every day, and they do not think of it as an experiment.

## The language that was too slow to improve

One part of the explanation is speed. JavaScript had a reputation for being slow, and the reputation kept itself alive. Since it was slow, nobody wrote large programs in it, and since nobody wrote large programs in it, there was little reason to make it faster.

Google had such a reason, because its own large programs run in the browser. When Chrome came out in September 2008, its V8 engine translated JavaScript into native machine code instead of interpreting it. In the early tests it was several times faster than Internet Explorer and clearly faster than the others. Mozilla and Opera answered, and Microsoft eventually did too. So even people who have never installed Chrome have a faster browser because of it.

## A sketchbook without an installer

The other part is what the browser is allowed to do. Suppose you wanted to write a simple sketching program for the web, where people draw with the mouse and keep their drawings.

Until recently the usual way was Flash. The draft of HTML5, which is not finished but already partly built into several browsers, has an element called **canvas**, an empty surface on which JavaScript can paint. That is your sheet of paper. When the user closes the window, the drawing should not disappear. Cookies are far too small for it, but **Web Storage** can keep data in the browser between visits.

Next you add a button that blurs the picture. The calculation takes three seconds, and for three seconds the whole page is frozen, because JavaScript normally does one thing at a time. With **Web Workers** the calculation runs in the background, and the user can go on drawing. The same draft also lets you put video and sound directly into a page, without a plug-in. With the user's permission, a related interface will even tell the page where the computer is, although I cannot think why a sketchbook should want to know.

What you have at the end is a small application. You did not write an installer, and there are no separate versions for Windows, Mac OS X and Linux. When you find a mistake, you correct it once on the server, and tomorrow everybody has the corrected program without having heard of the mistake.

## Then you show it to somebody

The trouble begins when a friend tries it in Internet Explorer 8. This is a browser from last year, many people use it, and it supports very little of the above. There is no canvas, so there is no paper. You can now give up the new features, or write the program a second time in another way for the older browsers. Many developers do the second and are not happy about it.

The next friend opens it on a train. Without a connection most web applications do not even start. HTML5 has an answer called the Application Cache, which keeps the program's files on the computer, but not every browser supports it yet, and it has serious limitations of its own.

And if the sketchbook is a success, somebody will ask for layers, large photographs and proper filters. Here the desktop is still far ahead. Nobody edits a film in a browser, and professional graphics, sound production and scientific computing stay where they are for now. JavaScript has become fast compared with what it was, which is still some distance from what a native program can do.

## A line that is getting thinner

Desktop programs have been able to draw, save and calculate in the background for decades. What is new is that a page can do it, and a page reaches its user through a link.

It is becoming hard to say where a website ends and an application begins. In a few years, many of the tasks for which we now open separate programs may be done in a browser window. By then, nobody will be surprised when the sentence appears in the second one.
