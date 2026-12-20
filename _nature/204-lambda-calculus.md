---
title: 'Lambda Calculus'
date: 2026-01-01
description: "Church's lambda calculus builds numbers, Booleans, pairs and recursion from functions alone, with beta reduction, the Y combinator, types and Curry-Howard."
permalink: /nature/204-lambda-calculus/
chapter: 12
chapter_title: 'Formal Systems, Metalogic, and Gödel'
order: 204
tags:
   - programming-languages
   - computation
   - function
   - church
   - formal-systems
---

A typical programming language offers variables, functions, numbers, conditions, loops and data structures. How much of this is really necessary? Lambda calculus gives a startling answer. A tiny formal system with only variables, function abstraction and function application is powerful enough to express any computation a Turing machine can perform. Numbers, truth values, if-then-else, pairs and recursion can all be built out of functions alone. For anyone who writes code, this is the most surprising formal system in this chapter, because it shows that the features we take for granted are conveniences layered on a very small core.

Lambda calculus was developed by **Alonzo Church** at Princeton in the early 1930s, as part of a larger system meant to serve as a foundation for logic. In 1935 his students Stephen Kleene and J. Barkley Rosser showed that the full system was inconsistent, but the part dealing only with functions survived intact. Church used that part in 1936 to give a precise meaning to "effectively calculable" and to prove that first-order logic is undecidable. The system became one of the foundations of theoretical computer science.

## Three Forms and One Rule

The untyped lambda calculus has only three kinds of expression. A **variable** is a name such as $$x$$. An **abstraction** $$\lambda x.M$$ is a function of $$x$$ whose body is the expression $$M$$. An **application** $$M\,N$$ applies the function $$M$$ to the argument $$N$$. That is essentially the whole language. The simplest example is

$$
\lambda x.x
$$

the identity function, which returns its argument unchanged. Bound variable names do not matter: $$\lambda x.x$$ and $$\lambda y.y$$ are the same function, and renaming a bound variable is called **alpha conversion**. The name is not the function, a small echo of the essay on the word and the thing.

Computation happens through one rule, **beta reduction**. An application of an abstraction to an argument is replaced by the body, with the argument substituted for the variable:

$$
(\lambda x.M)\,N \;\rightarrow\; M[x:=N]
$$

So if $$F=\lambda x.x$$, then $$F\,a$$, that is $$(\lambda x.x)\,a$$, reduces to $$a$$. Applying a function is the only thing that ever happens, and it is enough.

Substitution is subtler than it looks, because of the distinction between bound and free variables that the essay on predicate calculus introduced. In $$\lambda x.(x\,y)$$, the variable $$x$$ is bound by the lambda, while $$y$$ is free and depends on the surrounding context. The binder has a scope, the body of the abstraction, and programming languages inherited exactly this notion of scope. Careless substitution can move a free variable into a scope where it gets captured. Take $$(\lambda x.\lambda y.x)\,y$$. The function $$\lambda x.\lambda y.x$$ takes an argument and returns a constant function that always gives back that argument, so the result should be a function that ignores its input and returns the free $$y$$. Naive substitution produces $$\lambda y.y$$, the identity, which is wrong: the outer $$y$$ has been captured by the inner binder. The fix is to rename first, $$\lambda x.\lambda z.x$$, and then substitute to get $$\lambda z.y$$. Avoiding this **variable capture** is a real source of bugs in interpreters and compilers.

## Everything from Functions

Lambda calculus treats functions as values. A function can receive another function as an argument and return a function as its result, which is called **higher-order** computation. For example,

$$
\lambda f.\lambda x.f(f(x))
$$

takes a function $$f$$ and returns a function that applies $$f$$ twice. Functions with several arguments are handled the same way: instead of $$f(x,y)$$, we write $$f(x)(y)$$, a function that takes $$x$$ and returns a function waiting for $$y$$. This is called **currying**, after the logician Haskell Curry, although Moses Schönfinkel had used the idea in 1924 and Gottlob Frege before him.

The calculus has no numbers, so Church defined them. The **Church numeral** for $$n$$ is the function that applies $$f$$ to $$x$$ exactly $$n$$ times:

$$
0=\lambda f.\lambda x.x \qquad 1=\lambda f.\lambda x.f(x) \qquad 2=\lambda f.\lambda x.f(f(x))
$$

Notice that $$2$$ is exactly the "apply twice" function above. A number becomes a pattern of repetition. Arithmetic follows. The successor function is

$$
\mathrm{SUCC}=\lambda n.\lambda f.\lambda x.f(n\,f\,x)
$$

It is worth reducing one example by hand. $$\mathrm{SUCC}\;1$$ becomes $$\lambda f.\lambda x.f(1\,f\,x)$$. Inside, $$1\,f\,x$$ means "apply $$f$$ once to $$x$$", which reduces to $$f(x)$$. The whole term is therefore $$\lambda f.\lambda x.f(f(x))$$, which is $$2$$. Addition and multiplication can be written just as briefly:

$$
\mathrm{PLUS}=\lambda m.\lambda n.\lambda f.\lambda x.m\,f\,(n\,f\,x) \qquad \mathrm{MULT}=\lambda m.\lambda n.\lambda f.m\,(n\,f)
$$

To add, apply $$f$$ first $$n$$ times and then $$m$$ more times; to multiply, repeat "apply $$f$$ $$n$$ times" $$m$$ times. Arithmetic emerges from pure function manipulation.

Truth values work the same way. Let

$$
\mathrm{TRUE}=\lambda x.\lambda y.x \qquad \mathrm{FALSE}=\lambda x.\lambda y.y
$$

A Boolean is a function that chooses one of two arguments. A conditional is then nothing more than application: $$b\,t\,e$$ gives $$t$$ if $$b$$ is $$\mathrm{TRUE}$$ and $$e$$ if $$b$$ is $$\mathrm{FALSE}$$. Control flow becomes function application. Data structures follow too. The pair of $$a$$ and $$b$$ can be encoded as $$\lambda s.s\,a\,b$$, a function that waits for a selector; applying it to $$\mathrm{TRUE}$$ returns $$a$$, and to $$\mathrm{FALSE}$$ returns $$b$$. The calculus has no primitive pair object, yet functional behaviour represents one, and lists can be built from pairs.

## Recursion and Self-Application

Pure lambda calculus has no names for functions and no recursion keyword, so a function cannot simply call itself. Recursion is recovered through **fixed points**. A fixed point of $$F$$ is a value $$X$$ with

$$
F(X)=X
$$

and a fixed-point combinator constructs one for any $$F$$. The most famous is Curry's **Y combinator**:

$$
Y=\lambda f.(\lambda x.f(x\,x))(\lambda x.f(x\,x))
$$

Apply it to a function $$g$$ and reduce: $$Y\,g$$ becomes $$(\lambda x.g(x\,x))(\lambda x.g(x\,x))$$, and one more step gives $$g((\lambda x.g(x\,x))(\lambda x.g(x\,x)))$$, which is $$g$$ applied to the very term we had a moment ago. So $$Y\,g$$ behaves like $$g(Y\,g)$$, which is like $$g(g(Y\,g))$$, and so on. If $$g$$ describes one step of a factorial ("given a way to compute factorials of smaller numbers, compute this one"), then $$Y\,g$$ is the factorial function. A function refers to itself without having a name, which makes the Y combinator one of the clearest formal examples of productive self-reference, the theme of the chapter on self-reference.

The engine inside $$Y$$ is self-application, $$x\,x$$: a function applied to itself. It looks harmless, but it is powerful enough to produce recursion, nontermination and structures much like the paradoxes of logic. The standard example is

$$
\omega=\lambda x.x\,x
$$

Applying $$\omega$$ to itself gives $$\omega\,\omega \rightarrow \omega\,\omega \rightarrow \omega\,\omega \rightarrow \dots$$, forever. A term in which no beta reduction remains is in **normal form**. Some terms reach one; $$\omega\,\omega$$ never does. Telling in general which terms have a normal form turns out to be undecidable, and this is the form in which Church first showed, in 1936, that some precisely defined problems have no algorithm.

## Order of Evaluation and Types

When a term contains several reducible parts, we must choose which to reduce first. **Normal order** always reduces the leftmost, outermost application first; **applicative order** reduces the arguments first. The choice can decide whether a computation finishes. Consider $$(\lambda x.y)\,(\omega\,\omega)$$, a function that ignores its argument, applied to a term that never terminates. Normal order substitutes and immediately returns $$y$$. Applicative order first tries to evaluate $$\omega\,\omega$$ and loops forever. Programming languages embody the same choice. Most mainstream languages use **call by value**, evaluating arguments before the call. **Call by name** substitutes argument expressions unevaluated and so can skip work that is never needed; the **lazy evaluation** of Haskell refines this by evaluating each argument at most once.

Despite this freedom, the calculus has a reassuring property. The **Church–Rosser theorem**, proved by Church and Rosser in 1936, says that reduction is confluent: if a term can be reduced in two different ways, the two results can always be reduced further to a common term. In particular, a term has at most one normal form, and a related result, the standardization theorem, shows that normal order will find it whenever it exists. Different routes cannot produce conflicting answers.

The untyped calculus allows unrestricted self-application, which is where $$\omega$$ and the paradox-like behaviour come from. **Typed lambda calculi** restrict which functions may be applied to which arguments. In Church's simply typed lambda calculus of 1940, every term has a type such as

$$
A \rightarrow B
$$

meaning a function from $$A$$ to $$B$$. Self-application becomes impossible, because $$x$$ would need to be a function that accepts itself as input, and no simple type fits. The gain is strong: every well-typed term reaches a normal form, so no well-typed program loops. The price is that the simply typed calculus can no longer express every computable function. Types trade expressive freedom for guarantees, a trade every typed programming language makes in some form.

Types also link computation back to logic. The **Curry–Howard correspondence**, noticed by Curry and made explicit by William Howard in notes written in 1969, pairs propositions with types and proofs with programs. A function of type $$A \rightarrow B$$ corresponds to a proof that $$A$$ implies $$B$$: given evidence for $$A$$, it produces evidence for $$B$$. Proof assistants such as Lean are built on this idea, so checking a proof and type-checking a program become the same activity.

## From Church's Notation to Everyday Code

The influence on programming is direct. John McCarthy's Lisp, designed in 1958, borrowed the word `lambda` for anonymous functions, and Scheme, ML and Haskell draw heavily on lambda-calculus ideas. Anonymous functions in mainstream languages are still called lambdas. A modern expression such as

```text
x => x + 1
```

or

```text
lambda x: x + 1
```

is a direct descendant of Church's $$\lambda x.x+1$$. Higher-order functions like `map` and `filter`, closures that capture variables from their scope, and the scope rules themselves all come from the same source.

Lambda calculus also turned out to define exactly the same class of computable functions as Turing machines and the recursive functions of Gödel and Kleene. That convergence, discussed in the essays on mechanized mathematics and on what can be computed, is the main evidence for the Church–Turing thesis. What lambda calculus adds to that story is a different picture of computation: not a machine moving along a tape, but expressions being rewritten by substitution. For anyone learning to program, this is the part most worth taking away. Substitution, binding and self-application, three ideas that fit on one line, are enough to build numbers, logic, data and recursion, and every layer of a real language is a convenience added on top of that core. The next essay turns from functions to collections and asks how much of mathematics can be built from membership and the empty set alone.
