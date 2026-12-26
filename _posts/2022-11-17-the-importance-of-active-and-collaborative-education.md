---
title: 'The Importance Of Active And Collaborative Education'
excerpt: "One small question about bubble sort shows what a lecture hides: Mazur's Peer Instruction, evidence from Hake and Freeman, and why group work fails."
date: 2022-11-17
permalink: /posts/2022/11/the-importance-of-active-and-collaborative-education/
tags:
  - education
---

A teacher explains bubble sort. The list is on the board, neighbours are compared, the larger one moves to the right. The students follow every step, and a few of them nod. Then the teacher asks a small question: the list is 5, 2, 4, 1, 3. What does it look like after the first pass?

Imagine that the class answers by raising cards, and three answers appear:

- A: 2, 4, 1, 3, 5
- B: 2, 5, 1, 4, 3
- C: 1, 2, 4, 5, 3

A minute ago everybody understood. Now it turns out that they understood different things.

## What the nodding hides

The correct answer is A. The 5 is compared with each neighbour in turn and travels all the way to the end. A student who chose B has treated the list as separate pairs: 5 and 2 change places, then 4 and 1, and the 3 is left alone. A student who chose C has moved the smallest number to the front, which is a step from a different algorithm, selection sort.

Neither of them was asleep. Following an explanation means walking behind somebody else's thinking, and that is comfortable and even useful, because it saves you from many wrong paths. But the same person may not be able to start alone. Usually this is discovered in the exam, when a student who felt safe in every lecture does not know how to begin, and by then it is late. The question on the board discovers it in two minutes, while there is still something to be done.

## Turn to your neighbour

What should the teacher do next? The natural reaction is to explain again, more slowly. Eric Mazur, a physics professor at Harvard, found something better. In the 1990s he noticed that his students could solve the standard calculations but failed simple conceptual questions about the same material. His answer was a method he called Peer Instruction. The students first answer a question alone. Then they discuss it with the people next to them, and then they answer again. The second result is typically better than the first, although the teacher has said nothing in between.

In our example, A and B now have to talk. "Why did you stop with the 5?" is a question that a lecture never asks. The student who chose B must go through the comparisons aloud, and somewhere around the 5 and the 4 will probably hear the mistake. The one who chose A learns something as well. It is easy to follow an explanation and feel confident, but it is hard to explain a thing with a hole in the middle. Teaching something often improves the understanding of the person who teaches it, an observation known as the Protégé Effect.

There is a quieter advantage too. In a lecture, confusion is private, and everyone who is lost believes they are the only one. When a third of the cards say B, it becomes a subject one can talk about.

## Does it work outside the example?

There is good evidence. In 1998 Richard Hake compared 62 physics courses with about 6,000 students. In courses where the students were regularly made to do something and got an immediate reaction, the gains on conceptual tests were about twice as large as in traditional ones. In 2014 Freeman and his colleagues brought together 225 studies. With active learning, exam scores were about 6% higher on average, and students in traditional lectures were 1.5 times more likely to fail.

Six percent does not sound like a revolution. For the students near the border between passing and failing, it is a large number.

## When a group is only one person

Working together can also go wrong, and everyone who has been in a group project knows how. One student does the work, one makes the cover page, and the others learn mainly that the first one is reliable. It is tempting to blame the lazy ones, but I think the fault is usually in the task. If a task can be finished by one person, it will be.

The two minutes over the bubble sort avoid this without any speech about responsibility. Everybody has already shown a card, and there is no time to wait for the strongest student. Longer work needs the same idea in its design. One member can write a function, another look for inputs that break it, and a third explain the result. In a jigsaw activity each student studies a different part of the topic and teaches it to the others, so the group cannot go on without any of them.

## The lecture stays

None of this makes the lecture an enemy. The students could not have argued about the first pass if nobody had explained what a pass is, and after the discussion somebody has to say clearly why B is wrong. A new idea needs a good explanation, and so does a mistake that half of the class shares.

A lecture is like a map, and nobody should be sent out without one. But in a computer science course the aim is to build things that work, not to recognise a correct description of them. So the explanation should stop regularly, and well before the exam, to let the students take a few steps alone. With the list 5, 2, 4, 1, 3, it costs about five minutes.
