---
title: Node.js Gains Attention as Server-Side JavaScript
excerpt: "Node.js in 2010: the single-threaded event loop on libev, the C10K problem, callback hell, and how npm made Node the base of JavaScript tooling."
date: 2010-08-20
permalink: /posts/2010/08/node-js-gains-attention-as-server-side-javascript/
redirect_from:
  - /posts/2010/07/node-js-gains-attention-as-server-side-javascript/
tags:
  - javascript
  - web
  - software
  - computing-history
---

Node.js 0.2.0 was released today, August 20, 2010. A version number that starts with zero does not usually make news, but this is the first release that the project calls stable, and it comes after months in which Node has been one of the most discussed things in web development.

## Where it came from

Ryan Dahl first presented Node at JSConf EU in Berlin on November 8, 2009. The idea is simple to state: take V8, the fast JavaScript engine from Google Chrome, and put it on the server with a library for networking and files in which nothing blocks. Joyent, the hosting company where Dahl now works, sponsors the project. Around it a small ecosystem has grown quickly. Isaac Schlueter's npm package manager appeared in January 2010, and TJ Holowaychuk's Express, a small web framework in the style of Ruby's Sinatra, is already the usual way to write a Node web application.

## Why the event loop matters

The interesting part is not that the language is JavaScript. It is how Node handles many connections at once.

A typical PHP or Rails setup gives each request its own process or thread. When the code waits for a database query or a file read, that thread just sits there. This works well until you have thousands of open connections, many of them idle: long-polling chat clients, for example, or slow mobile users. Each waiting thread still costs memory and scheduling time. This is the old C10K problem, Dan Kegel's name for serving ten thousand clients at once on one machine.

Node runs your code in a single thread with an event loop. When you ask for I/O, you pass a callback and return immediately; when the data arrives, the loop calls your function. Underneath, Node uses the libev and libeio C libraries for the actual non-blocking work. Nginx has served HTTP this way since 2004, and Python's Twisted and Ruby's EventMachine offer similar models. What Node adds is that the whole platform is non-blocking from the start, so you are much less likely to call a blocking database driver by accident and freeze the server, and the language is one that millions of web developers already know from the browser.

## What it costs

There is a real price. Everything is a callback, and a request that reads a file, queries a database and calls another service quickly becomes several levels of nested functions. Error handling has to be done by hand at every level, because an exception thrown in a callback does not reach the code that started the operation. Early Node versions had a simple promise object, but it was removed earlier this year in favour of plain callbacks, so for now structure is the programmer's job.

The single thread is also a limit. One CPU-heavy calculation blocks every other connection, and using several cores means running several Node processes. Node is a good fit for servers that mostly wait: proxies, chat, real-time updates, APIs in front of other services. It is a poor fit for heavy computation.

## My view

I like Node more as an idea than as a finished product. The API still changes between releases, and I would not put a business-critical service on it yet. But the event loop model is worth learning even if you never ship Node code, because it makes you think about where your program actually spends its time: usually waiting. And a package manager that has been part of the community almost from the beginning may prove to be as important as the runtime itself.

## Afterwards

async/await arrived in ES2017 and made asynchronous code much easier to manage. npm's growth turned out to be the larger story: by 2015 it was the largest software registry in the world by package count, with over 200,000 packages, and by 2020 it had over 1.3 million. webpack, Babel, TypeScript and most browser-side build tools came to be distributed through npm, which made Node basic infrastructure for the whole JavaScript ecosystem, well beyond server-side applications.

**Sources:** [Node.js ChangeLog (version 0.2.0, 2010.08.20)](https://nodejs.org/download/docs/v0.2.0/changelog.html)
