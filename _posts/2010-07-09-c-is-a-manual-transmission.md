---
title: "C Is a Manual Transmission"
excerpt: "Comparing C to a manual car and Java to an automatic: what working close to the machine teaches, and why difficulty alone is no virtue."
date: 2010-07-09
permalink: /posts/2010/07/c-is-a-manual-transmission/
tags:
  - programming
  - engineering
  - memories
---

The difference between C and Java can be explained with cars. C is like driving a manual transmission, and Java is like driving an automatic. The comparison would not survive an academic examination, and it does not have to. It is the kind of explanation you give when you have spent enough time with both languages to stop thinking about syntax and start thinking about how they feel.

C is harder, obviously, but the difficulty is part of the pleasure. In a manual car you choose the gear and control the clutch, so you take part in what the machine is doing. You can make good decisions. You can also shift into third when second would have been better, or drop into second when the engine would strongly prefer that you did not. The car gives you more control, and with it more opportunities to be the cause of your own problems.

## Eight letters in eight places

Here is such an opportunity. A small program keeps the name of a city and the number of times somebody has been there:

```c
#include <stdio.h>
#include <string.h>

struct visit {
    char city[8];
    int count;
};

int main(void) {
    struct visit v = { "", 1 };
    strcpy(v.city, "Istanbul");
    printf("%s %d\n", v.city, v.count);
    return 0;
}
```

Istanbul has eight letters, and there are eight places for them. The count is 1. On an ordinary PC the program will probably print:

```text
Istanbul 0
```

The visit has disappeared. In C a string ends with a byte whose value is zero, so the word needs nine places, and `strcpy` does not ask whether it has them. It puts the ninth byte into whatever comes next in memory, which here is the count. The first byte of the number 1 becomes 0, and the trip to Istanbul never happened. With "Ankara" everything would have been fine, and that is the worst part: the program could work for months, until somebody travelled to the wrong city.

I say "probably" because the language promises nothing here. Another compiler, or the same one with other settings, may stop the program or do something else. The compiler may warn you, and sometimes it will not. C assumes a certain level of trust. You asked for this, very well, let us see what happens.

## The automatic gearbox

In Java you would have to work hard to make this mistake. A string there knows its own length, and so does an array. If you write to a ninth place in an array of eight, the program stops at once with an `ArrayIndexOutOfBoundsException` and tells you the index and the line. The count stays 1. You have still made an error, but it cannot walk over into the next variable and pretend to be data.

Java does the same in other places. The garbage collector takes over most of the work with memory, and several dangerous operations simply do not exist. The language and its runtime stand between you and whole categories of mistakes. You still need to know what you are doing, but there are guardrails, and guardrails are useful.

In many projects this is exactly the right engineering decision. The goal of software development is not to suffer artistically. If a safer and clearer tool solves the problem, use it.

## What you see from the driver's seat

What Java hides, though, is also something you could have learned. After the lost visit you know that text needs a place to end, that variables have neighbours, and that an integer is a row of bytes, the first of which can be changed without the others. None of this is in the definition of `strcpy`. You find it out because C keeps the machine visible.

You can ignore the machine for a while, but sooner or later C asks. Where is this value stored? How large is it? Who will free this memory? These are not always questions you want to answer. A beginner may well ask why the language cannot look after such things, and for many applications that is a perfectly reasonable question. But whoever has had to answer them knows afterwards what an abstraction costs. An object takes up space, a function call has its mechanics, and below the program an operating system and a processor are doing real work.

This stays true in the languages that do not mention it. An abstraction does not make the complexity disappear, it puts it somewhere else, and Java puts a great deal of it somewhere else for you. That is why I think C remains important even for programmers who do not use it every day.

## How caution is made

C also teaches respect, and the method is always the same. You begin with confidence. Then you corrupt memory once or twice, and the confidence becomes caution. After a while the caution becomes habit: you leave a place for the final zero, check the bounds, initialize the variable, and do not trust a pointer merely because it is not null. These small disciplines remain with you when you later work in other languages.

The bugs themselves begin to look different. At first a segmentation fault is a curse from the compiler gods. Later it is evidence: somewhere the program touched memory that it should not have touched, so go and find out where. The younger programmer asks, "Why is this stupid computer doing that?" The more experienced one eventually asks, "Which of my assumptions has just been disproved?" In our program the assumption was that eight letters fit into eight places.

C is extremely good at disproving assumptions. Every language does it, Java too, only at a different level. There is a particular satisfaction in fixing such a bug, even though it should never have existed, because your picture of the computer is a little more accurate afterwards.

## Suffering is not a qualification

Friends of the manual transmission sometimes talk as if it made them better people. Programmers can do this as well: real programmers use C, real programmers manage their own memory. This is mostly nonsense. Difficulty is not a virtue by itself, and nobody should write a payroll application in assembly to prove character. A good automatic transmission is not inferior because it prevents some mistakes. For most people, most of the time, easier operation is simply an advantage.

Still, I understand why people become attached to tools that show more of the mechanism. When the program works, you know more about why, and you feel responsible for more of the result. When it breaks, unfortunately, you are also responsible for more of the result. The freedom and the responsibility are delivered together, and you cannot send one of them back.

## Which gear?

So a comparison of languages is rarely just a matter of harder and easier. Each of them makes some mistakes easy and others difficult, shows some ideas and hides others. By choosing one, you partly choose which problems you want to have. If you want to understand the machine, a language that removes every difficult detail also removes some of the lessons. If you want a payroll application, you can do without them.

I like the comparison with cars because it says this better than a long table of features. In a manual car more of the driving is yours, and that can be satisfying. It can also mean stalling at a traffic light with a long row of cars behind you. In C more of the machine is yours, which can mean spending an evening in search of the one byte that quietly destroyed everything.

Would I always choose the manual transmission? No, and I would not always choose C either. Engineering means finding the right level of control for the problem, and loyalty to difficulty does not help with that. But I understand the pleasure. Sometimes you do not want the machine to make every decision for you, and changing the gear yourself is part of why you enjoy driving.

The [Programming with C course](/teaching/programming-with-c/) and the [Object-Oriented Programming with Java course](/teaching/object-oriented-programming-with-java/?lang=en) on this site cover the two sides of this comparison.
