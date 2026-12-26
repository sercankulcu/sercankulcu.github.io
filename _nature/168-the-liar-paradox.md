---
title: 'The Liar Paradox'
date: 2025-11-26
description: "Tarski's levels, Kripke's gaps and Priest's dialetheism all meet revenge forms of the Liar, suggesting that a self-describing language must give something up."
permalink: /nature/168-the-liar-paradox/
chapter: 10
chapter_title: 'Self-Reference, Self-Representation, and Life'
order: 168
tags:
   - semantics
   - self-reference
   - truth
   - logic
   - paradox
---

Consider the sentence:

**This sentence is false.**

Is it true? If it is true, then what it says is correct, so it is false. But if it is false, then what it says is not correct, so it is not false, and perhaps it is true after all. The sentence seems to flip endlessly between truth and falsity. This is the **Liar paradox**, and it has outlived more than two thousand years of attempted solutions. My aim in this essay is not to pick a winner among them but to show why the sentence is so hard to kill: almost every repair raises a new version of the same problem, and that persistence tells us something about truth itself.

## An Old Puzzle

The earliest clear version is usually credited to Eubulides of Miletus, a Greek logician of the fourth century BC, who asked: a man says that he is lying; is what he says true or false? A better-known cousin is the Cretan Epimenides, who is said to have claimed that all Cretans are liars, a line quoted in the New Testament letter to Titus. Strictly, Epimenides' sentence is not a paradox. If some Cretan has ever told the truth, the sentence is simply false and nothing loops. Eubulides' version is sharper, because it leaves no such exit. Medieval logicians collected the Liar and its relatives under the name *insolubilia*, "the unsolvables", and writers such as Thomas Bradwardine and Jean Buridan in the fourteenth century proposed theories of truth to handle them. Some of their ideas anticipate modern ones.

The loop can be written out with a label. Let $$L$$ be the sentence "$$L$$ is false." Assume $$L$$ is true; then its content holds, so $$L$$ is false. Assume $$L$$ is false; then what it says is not the case, so $$L$$ is not false, that is, true. Classical logic is bivalent: every sentence must be true or false, and not both. Under that rule there is no stable value to give $$L$$.

## Why It Is Not Just Wordplay

It is tempting to treat the Liar as a linguistic joke. It is not, because the problem does not depend on the phrase "this sentence". It arises from a combination of three things: a way for sentences to refer to sentences, a truth predicate that can apply to them, and the classical rules of inference. Self-reference alone is harmless. "This sentence is in English" refers to itself and is simply true. What makes the Liar dangerous is the semantic predicate "is false" applied to the very expression that contains it. As [the essay on use and mention](/nature/165-use-and-mention/) pointed out, this means the sentence must be used and mentioned at once, so the paradox sits exactly on that boundary.

The structure can be made precise. Write $$T(S)$$ for "$$S$$ is true". Any reasonable theory of truth seems to require that asserting a sentence and asserting that it is true come to the same thing:

$$
T(S) \leftrightarrow S
$$

Now let $$L$$ be a sentence equivalent to $$\neg T(L)$$. Substituting into the schema gives

$$
T(L) \leftrightarrow \neg T(L)
$$

which is a contradiction in classical logic. Gödel's numbering of formulas shows that any formal language that can express basic arithmetic and has a truth predicate for its own sentences can construct such an $$L$$ without any special wording, so the Liar is not a quirk of English but a structural possibility of expressive languages. The sentence need not even refer to itself directly. Philip Jourdain's card paradox of 1913 uses two sentences: on one side of a card is written "the sentence on the other side is true", and on the other "the sentence on the other side is false". Neither sentence talks about itself, but together they form a loop with no consistent assignment.

## Ways Out

Alfred Tarski's response in the 1930s was to separate levels: no language may contain its own truth predicate, so truth for a language $$L_0$$ is defined in a metalanguage $$L_1$$, truth for $$L_1$$ in $$L_2$$, and so on. [The essay on object language and metalanguage](/nature/167-object-language-and-metalanguage/) describes this hierarchy, and it blocks the Liar completely. Many philosophers, however, find it too strict for ordinary speech. Natural language seems semantically closed: we say "everything she said is true" even when some of what she said was itself about truth, and we do not first check which level each remark belongs to. A strict hierarchy does not match how we actually talk, so later theories try to keep more expressive freedom.

One family of responses says that the Liar is neither true nor false. It has a **truth-value gap**. This drops the assumption that every meaningful declarative sentence must be one or the other. The best-known version is Saul Kripke's "Outline of a Theory of Truth" (1975). Kripke builds up the extension of "true" in stages. At the start, only sentences that do not mention truth receive values. At the next stage, sentences such as "'Snow is white' is true" can be evaluated, and so on. The process reaches a **fixed point** where no further sentences gain values. Sentences that are grounded in non-semantic facts end up true or false; the Liar never gets a value, because evaluating it always sends you back to itself. In this theory a language can contain its own truth predicate, at the cost of leaving some sentences undefined.

A more radical response accepts the contradiction. **Dialetheism**, defended most fully by Graham Priest, holds that some sentences are both true and false, and the Liar is the leading example. The obvious objection is that classical logic cannot tolerate even one contradiction, because of the rule called **explosion**:

$$
P \land \neg P \vdash Q
$$

From a contradiction, any sentence $$Q$$ whatever follows, and a theory that proves everything says nothing. Dialetheists therefore use **paraconsistent logics**, which change the consequence relation so that a contradiction stays local and does not spread to every conclusion. The view sounds extreme, but it takes seriously the fact that natural language seems to obey the truth schema and seems able to form the Liar, and it concludes that the inconsistency is real.

## Revenge and Relatives

Most proposed solutions face **revenge paradoxes**: the theory's own vocabulary lets a new Liar be built. Suppose the Liar is declared neither true nor false. Then consider the **strengthened Liar**, "This sentence is not true." If it is true, it is not true. If it is false or gappy, then it is indeed not true, which is exactly what it says, so it seems true after all. Or consider "This sentence is either false or undefined." If the theory classifies it as undefined, the sentence appears to say something correct. Kripke himself noted that some facts about his construction cannot be stated inside the language it describes. Each new semantic category, it seems, gives the Liar new material.

Negation is not even required. **Curry's paradox**, published by Haskell Curry in 1942, uses only "if ... then". Let $$C$$ be the sentence "If $$C$$ is true, then $$P$$", where $$P$$ is any claim at all, for example "the moon is made of cheese". Suppose $$C$$ is true. Then what it says holds: if $$C$$ is true, then $$P$$. Since we supposed $$C$$ is true, $$P$$ follows. So, without any assumption, we have shown that if $$C$$ is true then $$P$$, which is precisely what $$C$$ says. Therefore $$C$$ is true, and therefore $$P$$. Every sentence becomes provable. Paraconsistent logic alone does not stop this, because no contradiction is used; the trouble lies in the rules for the conditional.

The same shape appears outside semantics. In 1901 Bertrand Russell considered the set of all sets that are not members of themselves and asked whether it is a member of itself; either answer implies the other. He sent the problem to Gottlob Frege in 1902, and it showed that Frege's system for founding arithmetic on logic was inconsistent. Modern set theories avoid it by restricting how sets may be formed, so that not every definable collection is automatically a set, as [the later essay on set theory](/nature/205-set-theory/) explains. The general lesson from both cases is that unrestricted self-application is dangerous. Stephen Yablo showed in 1993 that something like the Liar can even be produced without any self-reference, using an infinite list of sentences, each saying that all the sentences after it are false. Whether that list secretly contains circularity is still debated.

## What the Liar Teaches

Self-reference does not always end in contradiction. Gödel's incompleteness theorem uses a sentence that says, roughly, "I am not provable in this system." Because it speaks of provability rather than truth, it produces no paradox: if the system is consistent, the sentence is true and unprovable. Self-reference can yield paradox, fixed points, incompleteness or, as later essays show, programs and machines that reproduce themselves. What it produces depends on the surrounding rules. Ordinary speakers recognise the Liar as pathological and move on; a formal theory cannot do that casually, because it needs exact rules for truth, reference and inference, and the Liar exposes where those rules are hidden.

At the very least, the paradox shows that truth is not a trivial predicate that can be added freely to any expressive language. Tarski proved that a sufficiently rich formal language, such as arithmetic, cannot define its own truth predicate, and the long list of solutions and revenges suggests that natural language faces the same pressure in a less tidy form. My own reading is that the Liar is less a puzzle to be solved than a measurement: whenever a system becomes able to describe its own semantic status, something has to give, whether it is closure, bivalence, classical logic or completeness, and each theory of truth is a choice about which to give up. Some self-referential systems do not collapse under this pressure but loop through levels and return to themselves in a structured way, which Douglas Hofstadter called strange loops. Self-reference alone, then, is not what makes the Liar fail.
