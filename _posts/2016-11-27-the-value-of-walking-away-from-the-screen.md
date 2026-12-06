---
title: 'The Value Of Walking Away From The Screen'
excerpt: "Why stepping away from a stubborn bug helps: focused versus diffuse thinking, how long sessions fix a wrong frame, and which problems benefit from a break."
date: 2016-11-27
permalink: /posts/2016/11/the-value-of-walking-away-from-the-screen/
tags:
  - life
  - programming
  - productivity
---

Programmers have a particular relationship with difficult problems. When something does not work, the instinct is to stay. One more test. One more search. One more change to the configuration. An hour later the problem is unchanged, and the mind is worse equipped to solve it than it was when the session started.

I have lost count of how many times I have found the answer to a problem during a walk, a shower, or the first minutes of trying to sleep. The solution was not hidden in a new search query. It was somewhere I could only reach by stopping.

## Two modes of thinking

Barbara Oakley, in her book *A Mind for Numbers* and the popular online course *Learning How to Learn*, describes two modes of thinking: focused and diffuse. Focused thinking is what happens at the screen: directed attention and careful reasoning inside a narrow frame. You cannot read a stack trace without it. Diffuse thinking is what happens when attention is released. The mind keeps working on the problem in the background and makes looser connections that focused attention does not look for.

The terms are a simplification, but the effect behind them is well studied. Psychologists call it incubation: setting a problem aside for a while and coming back to it. A 2009 review by Ut Na Sio and Thomas Ormerod, which combined the results of over a hundred experiments, found a real if modest benefit from incubation periods, strongest for open problems with many possible answers, and larger when people had worked hard on the problem before the break. That matches my own experience. A walk does not solve problems by magic. It gives the mind a chance to work in a mode that two hours of staring had crowded out.

## The trap of the fixed frame

Long focused sessions create a specific trap: you stop seeing what is actually there and start seeing what you expect to be there.

After two hours with the same function, the eye slides past an error it has seen a hundred times. The assumption that parameter `x` is always positive has been in your head so long that you no longer notice it is an assumption. A cause that would have looked obvious an hour ago is now invisible, because your model of the problem has settled around the wrong hypothesis.

A break disrupts this. Coming back after twenty minutes, you are outside the old frame. The invisible line becomes obvious, and the assumption that felt like a fact starts to look like a question. Rubber duck debugging, named after a story in *The Pragmatic Programmer*, works in a similar way: explaining the code out loud forces you to state your assumptions, and one of them is often wrong.

## Which problems need distance

Not every hard problem benefits from stepping away.

If you need a specific syntax, the behaviour of a library function, or the line that throws an exception, keep going, or ask someone who knows. These are knowledge problems. The answer exists and needs to be found.

Design questions are different: how two components should depend on each other, the root cause of an intermittent failure, or why a program is slow only under certain conditions. These are reasoning problems, and the frame you are working in may itself be the obstacle. Those are the ones to walk away from.

The difficult part is telling the two apart, and that gets harder as frustration and fatigue build up together.

## The plain reason

There is also a simpler argument that needs no psychology. Eyes get tired. The back starts to hurt slowly enough that you do not notice. A person who has been at a screen for six hours without a real break makes worse decisions than at hour two. The problem did not get harder. The instrument doing the thinking got worse.

Some problems need more effort; others need a little distance. I am still learning to notice which one I am facing before the hour of diminishing returns has already passed.

**Sources:** [Sio, U. N. and Ormerod, T. C. (2009), Does incubation enhance problem solving? A meta-analytic review, Psychological Bulletin 135(1)](https://doi.org/10.1037/a0014212), [Learning How to Learn (Coursera)](https://www.coursera.org/learn/learning-how-to-learn)
