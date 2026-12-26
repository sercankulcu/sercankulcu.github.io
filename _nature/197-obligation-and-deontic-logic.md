---
title: 'Obligation and Deontic Logic'
date: 2025-12-25
description: "Von Wright's logic of obligation, permission and prohibition meets Ross's and Chisholm's paradoxes, prima facie duties, legal priorities and a hospital policy."
permalink: /nature/197-obligation-and-deontic-logic/
chapter: 11
chapter_title: 'Logic and Reasoning'
order: 197
tags:
   - logic
   - agency
   - culture
   - ethics
---

Logic describes what is true, and modal logic describes what is possible or necessary. Human life also contains norms: some actions are obligatory, some are permitted and some are forbidden. The formal study of these notions is called **deontic logic**, from the Greek *deon*, "what is binding". Its modern form begins with a 1951 paper by the Finnish philosopher Georg Henrik von Wright, who noticed that "obligatory", "permitted" and "forbidden" relate to one another much as "necessary", "possible" and "impossible" do.

## Operators and Ideal Worlds

The obligation operator is usually written $$O P$$, for "$$P$$ is obligatory". Many textbooks write permission with a capital P as well, which collides with $$P$$ used as a proposition and produces unreadable formulas, so here permission is written $$Perm(P)$$ and prohibition $$F P$$, for "$$P$$ is forbidden".

Obligation is not truth. From $$O P$$ it does not follow that $$P$$ happens. "You must submit the form" does not imply "You submitted the form". Norms can be violated, and much of the interest of deontic logic lies in what happens when they are.

The three notions can be defined from one another. Permission is the absence of an obligation to the contrary, and prohibition is an obligation to refrain:

$$
Perm(P) \equiv \neg O(\neg P), \qquad F(P) \equiv O(\neg P).
$$

So $$P$$ is permitted if and only if $$\neg P$$ is not obligatory. These are the same dualities that link box and diamond in modal logic. The semantics follows the same pattern too, except that the accessible worlds are not merely possible worlds but **normatively ideal** ones, where every obligation is met. Then $$O P$$ means that $$P$$ holds in all ideal worlds, and $$Perm(P)$$ means that $$P$$ holds in at least one. The actual world may not be ideal at all, so deontic logic is always comparing actual behaviour with a standard. The usual starting system, called Standard Deontic Logic, is the modal logic KD. It deliberately leaves out the T axiom, since what ought to be need not be, and keeps D, which says that whatever is obligatory is also permitted: there must be at least one ideal world.

The logic describes the structure of norms, not their content or their authority. An obligation may come from law, a contract, morality or the rules of an institution. "Contracts must be honoured", "taxes must be paid" and "you must not lie" all have the same logical form, and the logic cannot tell us which moral principles are true. The same formal grammar of obligatory, permitted and forbidden stays fixed while the content of norms varies from one society or institution to another.

## The Paradoxes

Deontic logic is famous for its paradoxes, and they are the best way to see why norms do not behave like ordinary truths.

**Ross's paradox**, from the Danish legal philosopher Alf Ross in 1941, starts with an innocent rule of classical logic, $$P \vdash P \lor Q$$: if something is true, then it or anything else is true. In Standard Deontic Logic this carries over to obligation, so from "you ought to mail the letter" we can derive "you ought to mail the letter or burn it". The second sentence sounds as if burning the letter would satisfy the obligation, which is absurd. The problem is that logical closure ignores relevance: an obligation to do one thing does not make every broader disjunction containing it an equally good norm. A related puzzle concerns permission. "You may have coffee or tea" seems to mean you may have coffee and you may have tea, but the standard logic does not deliver this "free choice" reading.

**Contrary-to-duty obligations** are norms that say what to do after another norm has been broken. You ought not to steal; but if you steal, you ought to return the property. The second obligation only applies because the first was violated. Roderick Chisholm showed in 1963 that such structures are hard to formalize. His example has four sentences:

1. A person ought to help a neighbour.
2. It ought to be that if he helps, he tells the neighbour he is coming.
3. If he does not help, he ought not to tell.
4. He does not help.

The four seem consistent and independent. Yet in Standard Deontic Logic the natural formalization either derives both that he ought to tell and that he ought not to tell, or makes one sentence follow from another. Since real legal and moral codes are full of contrary-to-duty rules (fines for late payment, compensation for damage), this paradox pushed logicians toward conditional and dyadic deontic logics, where obligations are always relative to circumstances.

## Conflicts, Exceptions and Priorities

What if two rules demand incompatible actions? If we have both $$O(P)$$ and $$O(\neg P)$$, then Standard Deontic Logic, with its D axiom, becomes inconsistent. Real normative systems do not collapse when this happens. They resolve conflicts through priorities, exceptions and context.

The British philosopher W. D. Ross (no relation to Alf Ross) described this side of moral life in *The Right and the Good* (1930). He argued that we have several **prima facie duties**, such as keeping promises, not harming others and helping those in need. Each counts in favour of an action without being decisive, and when they conflict, judgment must weigh them. This is more realistic than a flat list of absolute rules.

Law works through defaults and exceptions. The general rule says vehicles may not enter the park; an exception says emergency vehicles may. **Defeasible logic** allows a conclusion to be withdrawn when a stronger rule applies, which fits legal and commonsense reasoning well. Legal systems also have meta-rules for ranking norms, traditionally given Latin names: a higher norm such as a constitution overrides ordinary legislation (*lex superior*), a specific rule overrides a general one (*lex specialis*), and a later rule overrides an earlier one (*lex posterior*).

## Norms, Time, Knowledge and Ability

Norms connect deontic logic with the other logics in this chapter. They are often temporal: "you must pay by Friday" creates an obligation that exists within a window and is violated only when the window closes. They involve knowledge: can someone be obliged to do something they could not have known about? Law and ethics answer with ideas such as notice and foreseeability. And they involve ability. The principle **ought implies can**, usually traced to Kant, says that if someone is obliged to do P, then P must be possible for them:

$$
O(P) \rightarrow \Diamond P
$$

The principle is plausible but debated. A rule requiring the impossible seems defective, yet real institutions sometimes impose requirements that cannot all be met, and logic can help expose such failures. Questions of responsibility follow naturally: if someone breaks a rule, we ask whether they could have complied, whether they knew, and whether they were forced. These questions will come back when the series turns to free will.

## Machines That Follow Rules

Deontic ideas are now practical engineering, and the clearest case is access control. A security policy is a set of deontic statements: administrators may change this file, guests may not, auditors may read the logs but not edit them. Written formally, such a policy can be checked by a program for exactly the problem described above, a rule that permits what another rule forbids. Autonomous systems need the same kind of statement: a robot must obey safety constraints, respect permissions and avoid forbidden actions, and deontic logic is one way to write these requirements down.

Here is a small example of how that goes. A hospital system has two rules: nurses on a ward may read the records of patients on that ward, and no one may read the record of a patient who has asked for it to be restricted. For a nurse and a restricted patient on her ward, the first rule gives $$Perm(read)$$ and the second gives $$F(read)$$, which is $$O(\neg read)$$. Since $$Perm(read)$$ is by definition $$\neg O(\neg read)$$, the two rules assert a formula and its negation. No special axiom is needed to see the clash: the policy as written is plainly inconsistent. The XACML policy language, standardized by OASIS in 2003, does not leave this to chance. Each policy must name a **combining algorithm**, such as "deny-overrides", under which any applicable prohibition wins, or "permit-overrides", under which any applicable permission wins. These are the legal meta-rules again, written for machines: a declared priority that decides the conflict before it arises. Under deny-overrides the nurse is refused, and if the hospital wants an emergency exception, it must write it into the prohibition itself, because a separate permission, however specific, would lose. The rule for vehicles in the park would need its exception for emergency vehicles in the same place.

The example also shows the difference between norms and goals. The system's goal might be to give staff the information they need as quickly as possible, but its obligations include protecting the restricted record, and the two can pull apart. A goal says "achieve $$P$$"; an obligation says "you ought to ensure $$P$$", and it remains in force even when it gets in the way.

To my mind this is where deontic logic proves its worth. It cannot tell us whether the patient's request should outweigh a nurse's need, which is a moral and legal decision. What it does is force that decision into the open. A policy that never states which rule wins has already made a choice, only an accidental one, and the formal version makes such hidden choices visible before they matter.
