---
title: 'JavaScript Frameworks And The Search For Order'
excerpt: "Backbone, AngularJS, Ember and React compared in 2013, the problems they all try to solve, and why understanding those problems outlasts any framework."
date: 2013-12-08
permalink: /posts/2013/12/javascript-frameworks-and-the-search-for-order/
tags:
  - javascript
  - web
  - software
---

Imagine that you are writing a mail program that lives in the browser. The user clicks on an unread message. The message has to open, its line in the list must change from bold to normal, the number of unread messages at the top must go from 5 to 4, and the address in the browser should change so that the back button works.

In plain JavaScript you write a function that runs at the click and does these four things one after another. It works. Then you add a "mark all as read" button, and new mail arriving from the server. A month later the counter says 3, the list shows four bold lines, and nobody knows which function forgot to tell which.

Many web applications have reached this point. Gmail, Google Maps and Trello behave like desktop programs, and a collection of event handlers no longer holds such a thing together. Several frameworks promise order, and the easiest way to compare them is to ask each one the same question: who changes the 5 into a 4?

## Backbone: you do, but in the right place

Backbone.js, which Jeremy Ashkenas released in 2010, is the smallest of them. It asks you to separate the data from the screen. The messages are Models, the inbox is a Collection of them, and the counter is a View. When a message is marked as read, it announces the change, and every View that has asked to hear about it draws itself again. A Router connects the addresses to the states of the application.

You still write the code which listens and the code which draws. In return, you can understand all of it, and when the counter is wrong you know where to look.

## AngularJS and Ember: the framework does

Google's AngularJS, also from 2010, goes the opposite way. You write in the HTML that here stands the number of unread messages, and the framework keeps it correct. This is two-way data binding: a change in the model appears on the page, and what the user types on the page goes back into the model. Much code disappears. In exchange you must learn a vocabulary of directives, scopes, services and providers. And when the 5 does not become a 4, the mistake is harder to find, because the line that should have changed it is not yours.

Ember.js, which Yehuda Katz started in 2011, also does much of the work itself, but it follows Rails in preferring convention to configuration: there is an Ember way to arrange routes, state and components, and if you accept it, a hundred small decisions have already been made. Its community is the smallest of the three, though its set of opinions is arguably the most coherent.

## React: draw everything again

Facebook released React only seven months ago, in May, and its answer is the strangest. Nobody changes the 5 into a 4. You write a component that says what the inbox looks like for a given state, and when the state changes, the component describes the whole inbox again. React keeps a copy of the page in memory, the virtual DOM, compares the new description with the old one and touches only what is different on the real page. The counter cannot disagree with the list if both have just been drawn from the same data.

Outside Facebook and Instagram few people use React so far, but the idea of building an interface out of such components is being discussed seriously.

## What to learn first

A developer can easily spend more time comparing these four than building the mail program. Each has its enthusiasts, and also a critical essay by somebody who has just left it. The field is changing so fast that the right choice may look different in two years.

I would therefore spend the time on the inbox. Where does the state live, and is there only one copy of it? How do the other parts learn that it has changed? How does an address lead back to the same screen? Can it be tested without clicking? These questions are older than JavaScript and come up in every large program. Somebody who has once repaired that counter by hand will quickly understand what a new framework offers, and what it asks for in return.
