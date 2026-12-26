---
title: 'Justified True Belief and the Gettier Problem'
date: 2026-05-10
description: "Gettier's cases, fake barns and the stopped clock show justified true belief can fall short, prompting causal, sensitivity, safety and virtue accounts."
permalink: /nature/333-justified-true-belief-and-the-gettier-problem/
chapter: 18
chapter_title: 'Belief, Patterns, and Uncertainty'
order: 333
tags:
   - justification
   - belief
   - knowledge
   - epistemology
---

For a long time, many philosophers were content with a neat definition: knowledge is **justified true belief**. S knows P if S believes P, P is true, and S is justified in believing it. Each part has a clear job, as [the previous essay](/nature/332-belief-is-not-knowledge/) showed. Belief means you accept the claim, truth means the claim actually holds, and justification means you have good grounds rather than a lucky guess. It is hard to see what could be missing.

Then in 1963 Edmund Gettier, a young philosopher at Wayne State University, published "Is Justified True Belief Knowledge?" in the journal *Analysis*. The paper is about three pages long and contains two examples. Its lesson is simple and was very hard to repair: a belief can be justified and true and still fail to be knowledge.

## Gettier's cases

In the first case, Smith and Jones have both applied for the same job. Smith has strong evidence that Jones will get it; the company president has told him so. Smith has also counted the coins in Jones's pocket a few minutes ago: there are ten. He infers that the man who will get the job has ten coins in his pocket. What Smith does not know is that he himself will get the job, and that he also, by chance, has ten coins in his pocket. His conclusion is true. He believes it, and he reached it by valid reasoning from good evidence. Yet it seems wrong to say he knows it. His evidence was all about Jones, and the conclusion came out true because of facts about Smith that he had no idea of.

The second case has the same shape. Smith has good evidence that Jones owns a Ford, and from this he validly infers the disjunction "either Jones owns a Ford or Brown is in Barcelona", picking the city at random. In fact Jones does not own a Ford, but Brown happens to be in Barcelona. Again the belief is justified and true, and again it is not knowledge.

The common structure is easy to state. You have good evidence for a false claim A. You validly infer a broader claim B from A. B turns out true, but for reasons unrelated to your evidence. Justification points one way, and coincidence makes the conclusion true. The name for what has gone wrong is **epistemic luck**: the belief is true despite a defect in how the truth was reached.

Later examples showed that the problem does not depend on inference. In the "fake barn" case, which Alvin Goldman published in 1976 and credited to Carl Ginet, Henry drives through a region where the locals have put up many barn facades, flat fronts that look exactly like barns from the road. He happens to look at the one real barn and thinks, "That is a barn." His perception is working normally, there is no false premise, and the belief is true. But he could just as easily have been looking at a facade and would have believed the same thing. Here the luck is in the environment, not in the reasoning. An even older example comes from Bertrand Russell in 1948. A man looks at a clock that stopped exactly twelve hours ago and reads the correct time. His belief is true and, given that clocks are usually reliable, justified, but the clock does not track time at all. A practical version is a broken instrument that always reads 100, used on a sample that happens to measure exactly 100.

## Attempts at a fourth condition

The first responses tried to add a fourth condition to JTB. Michael Clark proposed in 1963 that the justification must not rest on any false belief, a "no false lemmas" rule. That handles Smith, whose reasoning ran through the false premise that Jones would get the job. It does not handle Henry in barn country, who infers nothing false.

A second idea was the **causal theory**, developed by Goldman in 1967: the fact you know must play the right part in causing your belief. If you know there is a tree, the tree should be part of the reason you believe it. This works well for perception but badly for mathematics, future events and general laws, where it is unclear what causes what. **Defeasibility** theories, such as that of Keith Lehrer and Thomas Paxson (1969), said a belief is knowledge only if no true information exists that would defeat the justification. Smith's belief is defeated by the fact he lacks: Jones will not get the job. The difficulty is saying which hidden facts count. A rule that is too broad makes knowledge almost impossible, while a narrow one lets Gettier cases through.

The most influential responses describe how a belief behaves across possible situations. Robert Nozick, in *Philosophical Explanations* (1981), proposed that knowledge must **track** the truth. His central condition is **sensitivity**: if P were false, you would not believe P. The stopped clock fails this test, because at any other time you would still believe what it shows. But sensitivity has a serious cost. You seem to know that you are not a brain in a vat, yet if you were one, your experiences would be the same and you would still believe you were not. Sensitivity therefore says you do not know it, while you do know that you have hands, a conclusion [the essay on skepticism](/nature/335-skepticism-can-we-know-anything/) takes up.

**Safety**, defended by Ernest Sosa, Timothy Williamson and Duncan Pritchard among others, reverses the direction. A belief is safe if, in nearby possible situations where you form it in the same way, it would still be true. Henry's barn belief is unsafe: in a very close situation he looks a few degrees to the left, sees a facade and believes the same thing falsely. A brain-in-a-vat world, on the other hand, is far from the actual one, so your ordinary belief can be safe even if it is not sensitive. Reliabilists reach a similar verdict: perception in barn country is not reliable *there*, even if it is reliable in general.

**Virtue epistemology** approaches the problem through ability. Sosa compares belief to an archer's shot, which can be *accurate* (it hits the target), *adroit* (it shows skill) and *apt* (it hits because of the skill). A wind gust that pushes a poor shot onto the bullseye produces accuracy without aptness. Knowledge, on this view, is apt belief: true because it was competently formed, so that the believer deserves credit for getting it right. Sosa also separates "animal knowledge", reliable competence without reflection, from "reflective knowledge", which includes awareness of one's own competence. Alvin Plantinga offered a related account in terms of cognitive faculties working properly in the environment they were designed for.

Timothy Williamson, in *Knowledge and Its Limits* (2000), drew a more radical conclusion. Decades of patching and counterexample suggested to him that knowledge cannot be broken into simpler parts. Instead of defining knowledge as belief plus extras, he treats knowledge as a basic mental state and explains belief and evidence in terms of it. This "knowledge first" approach reverses the traditional method.

## What the problem taught

None of these proposals has won general agreement. Each captures something real, and each has faced new counterexamples. What Gettier showed, though, is clear: truth and justification must be connected in the right way. Justification is relative to a person's perspective, while truth depends on the world, and knowledge has to bridge the two. Smith's confidence does not help him, because his problem is not a lack of certainty but the accidental way his belief became true.

This creates a tension. Internalists stress the reasons a person can access, but Gettier cases show that excellent internal reasons can still be unlucky. That pushes toward external conditions like reliability and safety. But then a person may know without knowing why they know, which many find unsatisfying. Note also that luck cannot be removed completely. Nobody chose their good eyesight or a friendly environment. The aim is to rule out the wrong kind of luck, and that is why modal ideas about nearby possibilities became so central.

The problem is not only for philosophers. A flawed experiment can produce the right result for the wrong reason, and replication and an understood mechanism are ways of reducing that luck. Machine learning offers a striking version. In a 2016 study, Marco Ribeiro and colleagues trained a classifier to tell wolves from husky dogs using photos in which the wolves were shown in snow. It got many answers right, but their explanation method revealed that it was mostly detecting snow in the background. It tracked the wrong feature and would fail on a husky in the snow. A system that really "knows" should succeed when conditions change, because it tracks the relevant structure. Explanations help, although they can be invented after the fact, so testing the mechanism still matters. In science as a whole, institutions such as peer review, replication and calibration make knowledge more robust collectively than any single researcher could.

So knowledge is not simply justified true belief. JTB names the right ingredients but not the way they must be joined: a belief has to be true **because of** its proper connection to reality, not alongside it by coincidence. If justification carries this much weight, we need a closer look at what good justification is, how much evidence is enough, and whether certainty is ever possible. Gettier's examples did not remove the old ingredients. They showed how much had been hidden in the word "justified".
