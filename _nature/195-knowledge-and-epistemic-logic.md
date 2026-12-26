---
title: 'Knowledge and Epistemic Logic'
date: 2025-12-23
description: "Hintikka's possible-worlds view treats knowledge as ruling out alternatives, leading to common knowledge, the muddy children, coordinated attack and Gettier."
permalink: /nature/195-knowledge-and-epistemic-logic/
chapter: 11
chapter_title: 'Logic and Reasoning'
order: 195
tags:
   - epistemic-logic
   - knowledge
   - agency
   - possible-worlds
   - reasoning
---

Logic usually asks whether a proposition is true. Epistemic logic asks who knows it. A fact may be true; one person may know it; another may not; and a third may know that the second does not know. Knowledge comes in layers, and epistemic logic is the attempt to reason about those layers with the same precision we use for truth. The field was founded by the Finnish philosopher Jaakko Hintikka, whose book *Knowledge and Belief* (1962) applied the possible-worlds method of modal logic to knowledge.

## Knowledge as Ruling Out Worlds

The basic notation is

$$
K_a P
$$

meaning that agent $$a$$ knows that P. For example,

$$
K_{Alice}(DoorOpen)
$$

means that Alice knows the door is open. Two simple observations shape the whole subject. First, truth does not imply knowledge: if P is true, it does not follow that anyone knows it, because reality can exceed what anyone knows. Second, knowledge is usually treated as **factive**:

$$
K_a P
$$

implies

$$
P
$$

If Alice knows P, then P is true. Belief has no such guarantee, and that difference is what separates this logic from [the logic of belief](/nature/196-belief-and-doxastic-logic/).

The semantics uses possible worlds. From an agent's point of view, several worlds may be indistinguishable given the information she has. Each agent has her own accessibility relation: world $$w_1$$ accesses $$w_2$$ for Alice if, as far as Alice can tell, $$w_2$$ might be the actual world. Alice knows P when P is true in every world she cannot rule out. Knowledge, on this picture, is the elimination of alternatives, and it depends on perspective, since different agents rule out different worlds.

Suppose a coin has been tossed and covered. Alice does not know whether it landed heads or tails, so her information leaves at least two worlds open, an H-world and a T-world. She knows only what is true in both, such as "the coin landed on one side". Now the coin is uncovered. One world disappears, and her knowledge grows because the set of open possibilities has shrunk. If instead someone truthfully announces "the coin landed heads" to a whole room, everyone who hears and trusts the announcement removes the T-worlds together, and each also learns that the others have done so. The study of how announcements and observations change these models is called **dynamic epistemic logic**: information does not just add a fact, it reshapes the model.

## Knowledge About Knowledge

Epistemic operators can be nested:

$$
K_a K_b P
$$

means that agent a knows that agent b knows P. Nesting is where the subject becomes interesting, because coordination between people depends on it.

Sometimes it is not enough that everyone knows P. Everyone may also need to know that everyone knows P, and to know that everyone knows that everyone knows it, and so on without end. When every level of this hierarchy holds, P is **common knowledge**. The philosopher David Lewis used the idea in *Convention* (1969) to explain how conventions such as driving on the right can be stable, and the economist Robert Aumann gave it a precise mathematical form in 1976. Two friends who agree by message to meet at noon may each know the time and place, but if each is unsure whether the other received the confirmation, neither can be confident the other will come.

Computer science found a sharp version of this problem. In the **coordinated attack problem**, two generals on opposite hills must attack together or not at all, and they can communicate only by messengers who may be captured. The first general sends "attack at dawn"; the second confirms; the first confirms the confirmation; and so on. Joseph Halpern and Yoram Moses showed in the 1980s that no finite number of messages over an unreliable channel can create common knowledge, because the last message might always have been lost, and so the attack can never be guaranteed. The result explains why distributed systems use timeouts and probabilistic guarantees instead of perfect agreement.

The **muddy children puzzle** shows the opposite effect: a single public statement can create common knowledge and trigger a chain of reasoning. Several children have been playing, and some have mud on their foreheads. Each can see the others' faces but not his own. Their father says, "At least one of you is muddy," and then asks repeatedly, "Do you know whether you are muddy?" If exactly k children are muddy, then all say no for the first k minus 1 rounds, and in round k the muddy children all answer yes. The surprising part is that when k is at least 2, every child already knew what the father said, because each could see a muddy face. What the announcement added was common knowledge. Each round of "no" is also informative: ignorance, once announced, tells the others something. If Alice says "I don't know whether P", Bob may learn a great deal from that.

## Idealized Knowers

Standard epistemic logic makes strong assumptions about the knower. **Positive introspection** says that if an agent knows P, she knows that she knows it:

$$
K_a P \rightarrow K_a K_a P
$$

**Negative introspection** says that if she does not know P, she knows that she does not know it:

$$
\neg K_a P \rightarrow K_a \neg K_a P
$$

Together with factivity, these principles give the modal system S5, in which the accessibility relation is an equivalence relation. Real people often violate them. Negative introspection is especially doubtful: we are frequently ignorant of our own ignorance. Introspection also makes knowledge self-referential: a sentence such as "I know that I am uncertain" combines a claim about the world with a claim about one's own mind, the kind of self-reference that keeps returning throughout this series.

The best-known difficulty is **logical omniscience**. If an agent knows some premises, the standard semantics says she knows every logical consequence of them, since the consequences are true in all the same worlds. Anyone who knows the axioms of arithmetic would then know every theorem of arithmetic. Real agents have limited memory, time and computing power, and they may have all the information needed for a conclusion without ever deriving it. Models of resource-bounded knowledge try to separate having information from being able to use it, which links epistemic logic to complexity theory.

## Knowledge, Justification and Gettier

Traditional epistemology analysed knowledge as justified true belief: you know P if P is true, you believe it, and you have good reason to believe it. In a three-page paper in 1963, Edmund Gettier showed that this is not enough. In one of his cases, Smith has strong evidence that Jones will get a job and that Jones has ten coins in his pocket, so he concludes that the man who will get the job has ten coins in his pocket. In fact Smith gets the job, and, without knowing it, Smith also has ten coins in his pocket. His belief is true and justified, but it is true by luck, and few would call it knowledge.

Epistemic logic mostly sets this debate aside. The operator $$K_a$$ is defined by the worlds an agent can rule out, not by an analysis of justification, so the logic describes how knowledge claims relate to one another without saying what knowledge ultimately is. The same caution applies when we say a database or a process "knows" something. In computer science this is a useful operational way of talking: a process knows P if P holds in every global state consistent with its local state. Whether that counts as knowledge in the philosopher's sense, which may require belief and understanding, is a separate question.

## Where Layered Knowledge Matters

The operational reading is very productive. In distributed computing, a process may need to know whether a message arrived, whether another process knows that it arrived, or whether consensus has been reached, and correctness proofs can be written in terms of these knowledge states. Security protocols aim for epistemic goals: the authorized parties should come to know a secret key, and an attacker watching the messages should not. Game theory assumes that players know the rules and payoffs and often that these facts are common knowledge; Aumann's 1976 result that agents with a common prior cannot "agree to disagree" once their opinions are common knowledge came out of exactly this setting.

Ordinary social life runs on the same structure. Secrets, promises, reputation and embarrassment all depend on who knows what about whom. An awkward fact that everyone privately knows can be quite different from the same fact once it has been said aloud, because only then is it common knowledge. Epistemic logic does not capture everything about knowing, and its ideal agents know far more than any of us. But it shows that knowing is not just holding a true sentence in one's head. It is a position in a network of information, defined by what one can rule out and by what one knows about what others can rule out.
