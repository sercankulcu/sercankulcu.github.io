---
title: 'Number Theory'
date: 2026-01-03
description: "Primes, Euclid's proofs, modular arithmetic and RSA, Fermat's Last Theorem and open conjectures show why arithmetic is rich enough to describe itself."
permalink: /nature/206-number-theory/
chapter: 12
chapter_title: 'Formal Systems, Metalogic, and Gödel'
order: 206
tags:
   - foundations
   - arithmetic
   - mathematics
---

Number theory studies the integers, which sounds like a narrow subject. It is not. From the plain sequence

$$
0,1,2,3,\ldots
$$

come questions about primes, divisibility, equations, infinity and computation, some of them easy to state and still unanswered after two thousand years. Number theory was long praised as the purest branch of mathematics, the one with no practical use. Today it protects online banking. And for the story of this chapter it matters for a third reason: arithmetic is rich enough to describe formal systems, including itself, which is exactly what Gödel needed.

## Primes and factorisation

The integers

$$
\mathbb{Z}=\{\ldots,-2,-1,0,1,2,\ldots\}
$$

can be added, subtracted and multiplied freely, but division does not always work, and that is where the interesting structure begins. We write

$$
a\mid b
$$

when $$a$$ divides $$b$$, that is, when there is an integer $$k$$ with

$$
b=ak
$$

A positive integer greater than 1 is **prime** if its only positive divisors are 1 and itself: $$2,3,5,7,11,\ldots$$ The **Fundamental Theorem of Arithmetic** says that every integer greater than 1 can be written as a product of primes in exactly one way, apart from the order of the factors. For example,

$$
60=2^2\cdot3\cdot5
$$

Primes are therefore the atoms of multiplication, and the uniqueness of factorisation is what makes many later arguments work, including Gödel's coding of formulas as numbers.

Around 300 BC, Euclid's *Elements* proved that there are infinitely many primes. Suppose the primes were only

$$
p_1,p_2,\ldots,p_n
$$

and consider

$$
N=p_1p_2\cdots p_n+1
$$

Dividing $$N$$ by any of the listed primes leaves remainder 1, so $$N$$ has a prime factor that is not on the list. The list was not complete after all. The proof is two lines long and has never needed improvement.

Primes thin out as numbers grow, but they never stop. Their exact positions look irregular, yet their overall density follows a law. The **Prime Number Theorem**, proved independently by Jacques Hadamard and Charles de la Vallée Poussin in 1896, says that the number of primes up to $$x$$ is approximately

$$
\frac{x}{\ln x}
$$

for large $$x$$. Up to one million, for example, the formula gives about 72,000, and the true count is 78,498; the ratio of the two tends to 1 as $$x$$ grows. Primes are completely determined by a simple definition, yet locally they behave almost like random numbers. Deterministic does not mean simple or predictable.

## Algorithms and remainders

Number theory and computation have been linked from the start. The **greatest common divisor** $$\gcd(a,b)$$ is the largest positive integer that divides both $$a$$ and $$b$$. Euclid's *Elements* also gives the method for finding it: replace the pair $$(a,b)$$ with $$(b, r)$$, where $$r$$ is the remainder when $$a$$ is divided by $$b$$, and repeat until the remainder is zero. For 252 and 105 the steps are $$(252,105)$$, $$(105,42)$$, $$(42,21)$$, $$(21,0)$$, so the answer is 21. The Euclidean algorithm is one of the oldest algorithms still in daily use, and it is fast: the number of steps grows only with the number of digits.

Remainders lead to **modular arithmetic**. We write

$$
a\equiv b \pmod n
$$

when $$n$$ divides $$a-b$$, so that numbers with the same remainder are treated as equal. A clock is the familiar example:

$$
10+5\equiv3\pmod{12}
$$

Five hours after ten o'clock it is three o'clock. Modulo $$n$$ the integers fall into $$n$$ classes, an example of the general idea of an equivalence relation, and arithmetic becomes cyclic. Pierre de Fermat noticed in 1640 a striking regularity: if $$p$$ is prime and $$a$$ is not divisible by $$p$$, then

$$
a^{p-1}\equiv1\pmod p
$$

Leonhard Euler generalised this using his totient function $$\varphi(n)$$, the count of numbers up to $$n$$ that share no factor with $$n$$:

$$
a^{\varphi(n)}\equiv1\pmod n
$$

whenever $$a$$ and $$n$$ are coprime. For two centuries this was a beautiful but useless fact. In 1977 Ron Rivest, Adi Shamir and Leonard Adleman built the RSA public-key cryptosystem on it. A public key contains the product of two large primes; encryption raises a message to a power modulo that product, and Euler's theorem guarantees that the right second power undoes the first. Finding that second power requires knowing the two primes, and nobody knows a fast way to recover them from their product. Other public-key systems rest on the difficulty of discrete logarithms instead. Pure mathematics became infrastructure.

RSA's security rests on computational difficulty, not on logical impossibility. Factoring is perfectly decidable: try every possible divisor and you will finish. You just will not finish in the lifetime of the universe for numbers with hundreds of digits. This is the difference between complexity and computability, and number theory supplies examples of both.

## Equations and open questions

A **Diophantine equation** asks for integer solutions of a polynomial equation. Some have rich families of solutions. The equation

$$
x^2+y^2=z^2
$$

has the Pythagorean triples, such as $$(3,4,5)$$ and $$(5,12,13)$$. Pell's equation

$$
x^2-Dy^2=1
$$

with $$D$$ not a perfect square, always has infinitely many solutions; for $$D=2$$ they begin $$(3,2)$$, $$(17,12)$$, $$(99,70)$$. Others have none. Around 1637 Fermat wrote in the margin of a book that for every $$n>2$$ the equation

$$
x^n+y^n=z^n
$$

has no solutions in positive integers, and that the margin was too small for his proof. The statement resisted every attempt for more than 350 years. Andrew Wiles finally proved it, with a gap repaired together with Richard Taylor, in work published in 1995. It needed elliptic curves and modular forms, theories that did not exist in Fermat's time. A simple statement can require enormous machinery.

Other ancient questions remain open. A perfect number equals the sum of its proper divisors, like $$6=1+2+3$$ or $$28=1+2+4+7+14$$. Euclid and Euler together showed that the even perfect numbers correspond exactly to Mersenne primes, primes of the form $$2^p-1$$, but nobody knows whether there are infinitely many of them, or whether any odd perfect number exists. Twin primes, pairs that differ by 2 such as $$(3,5)$$, $$(5,7)$$ and $$(11,13)$$, may or may not go on forever. In 2013 Yitang Zhang proved that infinitely many pairs of primes lie within 70 million of each other, and later collaborative work brought that bound down to 246, but 2 is still out of reach. Goldbach's conjecture, from a 1742 letter to Euler, says that every even number greater than 2 is the sum of two primes. It has been checked by computer for every even number up to $$4 \times 10^{18}$$, and there is still no proof.

These examples show the difference between evidence and proof very clearly. Checking finitely many cases, however many, cannot establish a claim about all integers, while a single counterexample can destroy one. History has warnings. George Pólya conjectured in 1919 that, up to any number, at least half of the numbers have an odd number of prime factors, counting repeated ones. The conjecture held for every case anyone checked, until it was disproved in 1958, and the smallest counterexample, found in 1980, is 906,150,257.

## Arithmetic that talks about itself

The most important fact about number theory for this chapter is that arithmetic can encode things that are not obviously numbers: finite sequences, strings of symbols, proofs and computations. Unique factorisation makes this possible. A sequence of numbers can be stored as the exponents of successive primes, and a formula is a sequence of symbols. This is the idea behind [Gödel numbering](/nature/210-godel-numbering/), which later pieces describe in detail. Through it, statements about formulas and proofs become statements about numbers, and number theory becomes a language in which mathematics can talk about mathematics.

The same expressive power brings undecidability. Addition, multiplication and the gcd are all computable, but not every relation that can be defined in arithmetic can be decided by an algorithm. In 1900 Hilbert's tenth problem asked for a general method to decide whether any Diophantine equation has an integer solution. Building on decades of work by Martin Davis, Hilary Putnam and Julia Robinson, Yuri Matiyasevich showed in 1970 that no such method exists. The question that Fermat asked about one family of equations cannot be answered mechanically for all of them. Integers are simple to define, but their global structure is not, and that combination makes arithmetic the natural testing ground for the hope that mathematics itself could be reduced to a mechanical procedure.
