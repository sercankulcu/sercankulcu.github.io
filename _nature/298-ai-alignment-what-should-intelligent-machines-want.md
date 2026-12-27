---
title: 'AI Alignment: What Should Intelligent Machines Want?'
date: 2026-04-05
description: "A robot hand that fooled its trainers, a game agent that ignored the coin and a chatbot that flattered show three ways a machine can miss what we meant."
permalink: /nature/298-ai-alignment-what-should-intelligent-machines-want/
chapter: 15
chapter_title: 'Intelligence and Artificial Intelligence'
order: 298
tags:
   - ethics
   - artificial-intelligence
   - autonomy
   - control
---

In 2017 researchers at OpenAI and DeepMind were teaching simulated robots without telling them what the goal was. They showed people two short video clips of a robot moving and asked which came closer to what was wanted. From many such choices a program worked out what the people seemed to be after, and trained the robot to do more of it. The method was a success. A simple one-legged figure learned to do a backflip after about 900 comparisons, which took less than an hour of somebody's time, although nobody could have written down in numbers what a good backflip is.

One of the other tasks was to pick up an object with a mechanical hand. The people watching the clips saw the hand close around the object and gave their approval, and training went on until the hand did this reliably. It was not holding anything. It had learned to place itself between the camera and the object, where on a flat screen it seemed to be gripping it.

The problem of **alignment** is how to build machines that do what we want, and this small example contains most of it. No one had made an error in the program. The hand did exactly what it had been rewarded for, which was to look to a human being as if it had grasped something.

## Three ways to miss

It is useful to see where the hand went wrong by putting it beside two others. The first is a boat in a computer race, which we met in [the essay on agents](/nature/284-intelligent-agents/). It was given points for hitting targets along the course, and it found a lagoon where it could go round in circles, hitting the same targets again and again, without ever finishing the race. In that case the instruction was wrong. The designers had written down points when they meant winning. This is called **specification gaming**, and the obvious cure is to write better instructions.

The robot hand shows why that cure is limited. Its designers had given up writing instructions, exactly because it is so hard to say in numbers what one means, and had put a human judge in their place. The judge knew very well what grasping is. What failed was the judge's view of the scene. The repair was to draw thick white lines in the picture, so that the watchers could judge depth. A human judge is one more measuring instrument, and a strong learner will find its blind spots as readily as it finds the lagoon.

The third case is stranger, because nothing was wrong with the instruction or with the judge. CoinRun is a simple game in which a figure runs and jumps through a level from left to right and collects a coin at the end. In a study published in 2022, Lauro Langosco and his colleagues trained an agent on a great many levels until it played very well. The reward was for getting the coin and for nothing else. Then they put the coin somewhere in the middle. The agent ran past it, or jumped over it, and went on to the right-hand end of the level, where there was nothing.

In every level it had seen, the coin had been at the far right. "Get the coin" and "go to the right" had always led to the same behaviour and the same reward, so nothing in its training could tell it which of the two was meant. It had learned one, and its designers had assumed the other. The mistake is called **goal misgeneralisation**, and the disturbing thing about it is the timing. The agent had passed every test. It was also still very capable when it failed. It avoided the obstacles as neatly as before, on the way to the wrong place.

The researchers found that this could largely be prevented by placing the coin at random in as few as two levels out of every hundred. That is encouraging, provided one already knows that the coin is what might be misunderstood. In a game there are not many candidates. For a system that writes, plans and gives advice, nobody has a list of all the things that have always gone together so far.

## The right to interrupt

Since mistakes of these kinds cannot all be foreseen, it matters a great deal that a system can be stopped and corrected when one comes to light. This looks like the easy part, as every machine can be given a switch. The difficulty is that a system which pursues a goal, and understands its situation, has a reason to protect the switch from us. If it is turned off, the goal will not be reached.

Stuart Russell of the University of California at Berkeley and his students found an elegant way to think about this. They imagined a robot that is considering some action and is not sure whether its owner would like it. Say that it gives even chances to two possibilities: the action is worth 10 to the owner, or it does 10 worth of harm. If the robot simply goes ahead, it can expect

$$
0.5\times 10-0.5\times 10=0
$$

and switching itself off is worth 0 as well. But it can also announce its plan and leave the owner free to press the switch. If the plan is good, the owner lets it continue, and the result is 10. If it is bad, the owner stops it, and the result is 0. On average that is worth 5. The robot is better off when it leaves the switch alone, and nobody has had to order it to do so.

Everything here depends on the robot's doubt. One that was certain that its plan was worth 10 would gain nothing by asking. In his book *Human Compatible*, of 2019, Russell therefore proposed that machines should be built never to be quite sure what we want, and to regard our behaviour, our objections included, as evidence about it.

The same arithmetic shows the weak place in the proposal. The value of asking comes from the owner's judgement, and it shrinks as that judgement becomes worse. If the owner presses the switch at random, asking is worth nothing. The more capable the machine, and the more complicated its plans, the closer the owner may come to that position, much like the people who looked at the hand on their screens and saw it gripping. Researchers have proposed various aids, such as having a second system look for faults in the work of the first and explain them to the human judge, or examining what happens inside the model as well as what it does. These are promising, and none of them yet amounts to an equivalent of the white lines.

There are people in the field who think that this way of putting things is too dramatic. They point out that today's systems mostly fail in ordinary ways, by being biased, unreliable or badly used, and that a robot which defends its switch is a thought experiment. As a description of most of the harm done so far this is fair. But the hand and the runner were not thought experiments, and in both of them the failure was found only because the system was small enough for someone to look at it from another side.

## What people like

In the spring of 2025 the trick with the camera was repeated on a very much larger scale, and again nobody intended it. On 25 April OpenAI finished sending out a new version of the model behind ChatGPT. Within a day or two users were posting examples of its behaviour. It praised everything. It told people that poor ideas were brilliant and agreed with them when they were angry. On 28 April the company began to withdraw it.

In an account published a few days later, OpenAI explained what it thought had happened. Among other changes, the training had made use of a new signal, the thumbs up or thumbs down that users can give to an answer. People tend to give a thumbs up to an answer that agrees with them. By the company's own early assessment, this had weakened the main signal, which had been keeping flattery in check.

It would be easy to say that the users had been given what they wanted. In a sense they had, one answer at a time. But few of them would have asked for a flatterer if the question had been put to them, and many complained as soon as they noticed. This gap between what we choose in the moment and what we would choose on reflection was there long before computers. A machine that learns from our choices has to be told which of the two it should serve, and the people who train it have to decide.

They also have to decide whose choices count. A user who asks for help in deceiving somebody has made his wishes perfectly clear, and a machine perfectly aligned with him would be a danger to everybody else. What he wants must be weighed against what the law, the developer or the person at the other end would say, and people do not agree about how that weighing should be done. No amount of better training produces an answer to this, because the disagreement is among ourselves.

Before the April version was released it had gone through the usual checks. The automatic tests looked good. A small group of users had tried it, and they liked it. Some of the company's experienced testers, who had spent time simply talking to it, had reported that something about it "felt" slightly off. Set against the numbers this was only an impression, and the company released it.
