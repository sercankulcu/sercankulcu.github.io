---
title: 'Kaizen Small Improvements Big Results'
excerpt: "Kaizen in practice: how tiny daily fixes add up, with gemba, PDCA and the five whys, from an assembly line to software releases and weekly meetings."
date: 2026-08-13
permalink: /posts/2026/08/kaizen-small-improvements-big-results/
tags:
  - manufacturing
  - productivity
  - engineering
---

A worker on an assembly line needs a part from a box that stands two steps away. Walking there and back takes about four seconds. The box could be moved closer, but nobody asks for it, since four seconds hardly sounds worth a conversation.

Suppose, however, that the worker does this 500 times in a shift. That is 2,000 seconds, a little over 33 minutes. If 20 people do the same job, the walk costs about 11 hours every day, and in 250 working days nearly 2,800 hours. All this time the problem was four seconds long.

There is a whole family of problems like this. They never stop production and never ruin a day, so we tolerate them today and again tomorrow. Kaizen is the habit of taking them seriously. The Japanese word is usually translated as "continuous improvement" or "change for the better". It became known through Japanese manufacturing and Lean production, but it fits any work that is repeated, and that includes ours.

## Fifteen minutes, forty times a month

Take a small software team that releases its application by hand. A developer connects to the server, copies the files, runs several commands, restarts a service, reads a log and checks that the application answers. It takes 15 minutes. At 40 releases a month, that makes ten hours.

One way to improve this is to tell the developer to do it in ten minutes. This happens in real life, and it has given continuous improvement a bad name in some offices. But it is only pressure. The work is the same as before, done in a hurry and with more mistakes. Kaizen leaves the developer alone and looks at the 15 minutes. Which steps are needed at all? Where does she wait, and what does she type that a machine already knows?

So somebody writes a script for the commands, and the job takes eight minutes. Automated tests replace some of the checking, and it takes five. Later most of it moves into a CI/CD pipeline and needs about two minutes of human attention. Nobody rebuilt the infrastructure in one heroic weekend, and still the ten hours a month have become an hour and twenty minutes.

Other repairs in software follow the same pattern. If people keep arguing about code style, an automatic formatter helps more than another meeting. If bug reports arrive without the steps to reproduce them, change the form on which they are written. It is wiser to make the right action easy than to hope that everybody will be careful every day.

## Go and look

How do you find such steps? You go to the place where the work is done. The Japanese word is gemba, and in a factory it is simply the factory floor. In software it may be the chair next to somebody who is using your program.

Suppose the statistics say that only 41 percent of visitors finish a registration form. A team can discuss this for days. Perhaps the button has the wrong color, or perhaps the page needs a new design. Then they watch a few people try it on a phone, and see that the keyboard covers the button. The number told them that something was wrong. It took a chair to find out what.

Looking also means not stopping at the first answer. A website goes down because the disk is full. The disk is full because of the log files, and those have grown because nobody removes old ones. Nobody removes them because log rotation was never set up, and it was never set up because the step is missing from the checklist for new servers. You can delete the logs and go home, and next year another server will have the same trouble. Or you can add a line to the checklist. This is the method of the Five Whys, though the number has no magic in it. Sometimes three are enough, and sometimes the causes branch in several directions.

Once you have the habit, you see waste in places where no factory manager ever walked. Lean has a name for it, muda, and a traditional list that includes waiting, unnecessary movement and too much stock. In an office, waiting is a request for review that nobody has opened for two days. Movement is the search for one document through email, chat and three other systems, and the stock is twenty finished features that were never released. The weekly meeting is the easiest to count. Ninety minutes with 15 people is 22.5 hours of work. If the status reports are sent round beforehand and the meeting shrinks to 45 minutes, the team wins back 11.25 hours a week, or 540 hours in 48 weeks.

## A standard is a place to stand

Not every idea is an improvement, so it has to be tested. The usual scheme is called PDCA: plan a change, do it on a small scale, check the result, and act on what you found. Imagine a shop where 62 percent of customers finish the payment page. The team suspects that its 14 fields are too many and shows some of the visitors a version with nine. In that group 68 percent finish, and neither failed payments nor calls for help increase. The shorter form then becomes the standard for everybody, and the next question is why it is only 68.

I like the way the word "standard" is used here. We often hear it as the opposite of improvement, something fixed by people who do not want to be disturbed. In Kaizen it is the best method known so far. Without it you would have nothing to compare a new idea with, and if it could never be changed, there would be no reason to have ideas.

The same patience works at home. Somebody who wants to read more can announce thirty books a year, or can put one book on the bedside table and leave the phone in another room. Five pages before sleep will not impress anyone. But they need no willpower to speak of, and after some time they become ten.

## When faster is not better

Kaizen has its limits, and one of them is easy to calculate. Work passes through three stages, `A → B → C`. B can handle 100 pieces an hour and C only 60. A project raises B to 130, and the team proudly reports 30 percent more productivity. The factory still delivers 60 pieces an hour, and the pile in front of C grows faster than before.

A wrong target can do more harm than that. A support department decides that its calls are too long, and so the employees learn to finish them quickly. The average falls nicely. But the customers call again, because their problem was not solved, and in the end there is more work and less satisfaction. Improvement has to be measured over the whole flow, however convenient the smaller number may be.

The other limit is that some things should not be improved at all. You can make a fax machine better every year without ever arriving at email. A team can polish an architecture for a long time before it admits that the architecture is the obstacle. Kaizen asks how to make this system better, and from time to time an engineer also has to ask whether the system should exist in this form.

## Back to the box

Most days, though, the question is smaller. There is a form field that nobody reads, a build that takes three minutes longer than it should, an approval added five years ago for a reason that everybody has forgotten. None of them will ever look important enough to become a project, and that is how they survive.

Choose one that you meet often. Measure it, change one thing and measure again, and if the new way is better, keep it. You might expect to see fewer problems after a few rounds, but you will probably see more, because your eye is getting better. Sooner or later you will be standing at an assembly line somewhere, counting the steps to the box.
