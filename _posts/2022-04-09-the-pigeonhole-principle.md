---
title: "The Pigeonhole Principle"
excerpt: "A rule a first grader can follow: more pigeons than holes means a shared hole. Why it still reaches repeating decimals, good fractions and file compression."
date: 2022-04-09
permalink: /posts/2022/04/the-pigeonhole-principle/
tags:
  - mathematics
  - computer-science
  - number-theory
---

I learned the pigeonhole principle in a discrete mathematics course. The first time I heard it, it seemed so simple that I was surprised to find it treated as one of the basic principles of number theory. Surely there had to be more to it.

There is not. If you have n holes and m pigeons, and m is greater than n, then at least one hole has more than one pigeon in it. That is the whole theorem. Four pigeons, three holes, and somebody has to share. A child in the first year of school can understand it, and would probably wonder why it needed a name.

The pigeons are not the point, though. The work lies in deciding what to call a pigeon and what to call a hole.

## Two people in Istanbul

Are there two people in Istanbul with exactly the same number of hairs on their heads?

It sounds like a question for a very patient barber. But a human head carries something like a hundred thousand hairs. Let us be generous and allow up to a million. Then there are 1,000,001 possible answers, from zero to a million, and these are the holes. The people are the pigeons, and Istanbul has nearly sixteen million of them. So the answer is yes, and we did not have to count a single hair. In fact, some number must be shared by at least sixteen people.

The example is an old one. A French Jesuit, Jean Leurechon, mentioned two people with the same number of hairs in a book of 1622, about two centuries before Dirichlet, whose name the principle often carries.

## Why fractions repeat

Divide 1 by 7 by hand and you get 0.142857142857..., with the same six digits coming round for ever. Why must they come back?

At every step of the division there is a remainder, and when you divide by 7 it can only be 1, 2, 3, 4, 5 or 6. (If it were 0, the division would be over.) Six holes. By the seventh step, some remainder has appeared before, and from there on every digit has to follow as it did the last time.

Nothing here is special to 7. The decimal of any fraction either ends or repeats. Turn it around and you have something less obvious: a decimal that never ends and never repeats, such as 0.101001000100001..., cannot be a fraction at all. We started with birds and arrived at irrational numbers.

## Fifty-one numbers

Here is an example in which the principle looks much less innocent. Choose any 51 different whole numbers from 1 to 100. However you choose them, one of them will divide another.

Try to avoid it and you will see how strange the claim is. The numbers from 51 to 100 work nicely, and there are fifty of them. Add one more, any one, and it fails. You can test this yourself in the game [Fifty-One Numbers](/game/fifty-one-numbers/).

The proof is a matter of finding the right holes. Take a number and halve it until it becomes odd: 48 becomes 24, 12, 6 and then 3, while 35 is already odd. Between 1 and 100 there are only fifty odd numbers, so there are only fifty places to end. With 51 numbers, two must end at the same place. If 12 and 48 both end at 3, they differ only by some doublings, so the smaller divides the larger.

Once you have seen the holes, a child could finish the argument. Seeing them is another matter.

Dirichlet did the same thing with much deeper results. In 1842 he used the principle to show how closely any number can be approached by fractions with small denominators, of the kind that 22/7 is for pi. It is only pigeons in boxes again, but the pigeons are the multiples of a number and the boxes are short pieces of the line between 0 and 1.

## The program that cannot exist

Computer science meets the same birds. Imagine that someone offers you a program that makes every file smaller without losing anything. You do not need to test it. There are 1,024 different files of exactly ten bits, but only 1,023 files that are shorter, even if you count the empty one. Two of the originals would have to become the same compressed file, and the program could not know which one to give you back. Real compression works because the files we care about have patterns in them, and it pays for this by making some other files slightly longer.

Hash functions are in the same position. If every possible document is reduced to 256 bits, two documents with the same hash certainly exist. We only hope that nobody finds them.

And that is the odd character of this principle. It tells you that something is there without telling you where. Somewhere in Istanbul are two people with the same number of hairs, and I can prove it, but I could not introduce them to each other.

So both of my first impressions still stand. The sentence is simple enough for a six-year-old, and numbers really do rest on it. What is difficult is to look at a page of numbers and notice that they are pigeons.

**Sources:** [Benoît Rittaud and Albrecht Heeffer, "The Pigeonhole Principle, Two Centuries Before Dirichlet", *The Mathematical Intelligencer* 36 (2014)](https://doi.org/10.1007/s00283-013-9389-1).
