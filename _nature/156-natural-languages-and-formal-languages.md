---
title: 'Natural Languages and Formal Languages'
date: 2025-11-14
description: "A Turkish newspaper's 1933 contest between two words for pen, set beside the ALGOL 60 report and its BNF, shows who decides what is correct in a language."
permalink: /nature/156-natural-languages-and-formal-languages/
chapter: 9
chapter_title: 'Language, Syntax, and Meaning'
order: 156
tags:
   - language
   - formal-languages
   - grammar
   - programming-languages
   - logic
---

In the spring of 1933 the Ankara newspaper *Hâkimiyet-i Milliye* began printing a short list of Arabic and Persian words every day and asking its readers to send in Turkish ones to replace them. In July it explained the rules of the game with an example. *Kalem*, the ordinary word for a pen, came from Arabic, and it would not be thrown out. A Turkish word, *yazak*, built on the verb "to write", would be used beside it, and whichever of the two proved more popular would survive.

Twenty-seven years later, in January 1960, thirteen people met in Paris to settle a language of a different kind. They came from seven countries, they conferred for six days, and the result was ALGOL 60, a notation for writing algorithms.

English and Turkish are called natural languages, ALGOL and predicate logic formal ones, and the usual account of the difference is that the first kind grew while the second was designed. The Turkish case spoils that account, because a large part of modern Turkish vocabulary was designed, by committee, in the last hundred years. I think the difference lies elsewhere, in who has the last word on whether an expression is correct.

## A Country Asked for Words

Turkish had already been changed by decree once. Atatürk was told in 1928 that a move from Arabic to Latin letters would need five years, or fifteen, and answered that it would happen in three months or not at all. The law was passed on 1 November, and the state could enforce it, because schools, newspapers and offices all passed through its hands. Vocabulary was harder. The Turkish Language Society, founded in 1932, asked for words from the whole country. Governors chaired collection committees; officers, teachers, doctors and tax officials wrote down what they heard people say. According to Geoffrey Lewis, whose history of the reform is the standard one in English, 125,988 slips came back within a year, and 35,357 words were left after checking. Scholars added many more from old texts and from other Turkic languages.

The results appeared in 1934 in a two-volume work, the *Tarama Dergisi*, and for a while they made matters worse. For *hediye*, "gift", a writer could choose among seventy-seven replacements. The linguist Agop Dilâçar described a visit to the editor of the newspaper *Akşam*, who had written his leading article in the usual Ottoman style. An office boy carried it to a man called the substitutor, who opened the *Tarama Dergisi* and put in Turkish words he liked, without looking at the syntax. In another newspaper another substitutor might have chosen different words for the same article.

What happened next was selection by use, as the 1933 announcement had promised. *Armağan* did establish itself for "gift", but *hediye* is still said every day. For *hikâye*, "story", the volumes offered twenty-two possibilities, and the word that later took over much of its ground, *öykü*, was not one of them. Technical words behaved differently. In a small geometry book of 1937, written by Atatürk himself, *müselles* became *üçgen* for a triangle and *zaviye* became *açı* for an angle. Those words went into the schoolbooks, and nobody now learns geometry with the old ones.

## Thirteen People and a Grammar

The Paris group aimed at something no language academy has ever had, a complete description of which strings belong to the language. It was written in a notation that John Backus had introduced for an earlier version of ALGOL and that Peter Naur, the editor of the report, improved; it is now called **Backus–Naur Form**, or BNF. The report's definition of an identifier, the name of a variable, is a single rule:

```text
<identifier> ::= <letter> | <identifier> <letter> | <identifier> <digit>
```

An identifier is a letter, or an identifier followed by a letter, or an identifier followed by a digit. So `x`, `rate2` and `a1b` are identifiers and `2rate` is not, and no survey of programmers is needed to find out. This is what a **formal language** is in the mathematical sense: an alphabet, together with a precisely defined set of strings over it. Expressions can be given rules of the same kind. In simplified form:

```text
<expr> ::= <term> | <expr> "+" <term>
<term> ::= <identifier> | "(" <expr> ")"
```

These two small grammars differ in power. To check an identifier, a machine reads from left to right and needs to remember only whether it has seen a legal beginning. Languages that can be recognised with a fixed, finite memory are called **regular**. Expressions allow brackets inside brackets to any depth, so the machine must keep track of how many are still open, and a fixed memory cannot do that. A stack can, and the languages recognised by a finite machine with a stack are the **context-free** ones, which are also the languages that BNF can describe. Noam Chomsky had arranged such classes in order, in papers of 1956 and 1959: regular, context-free, context-sensitive and recursively enumerable. This is the **Chomsky hierarchy**. He had human language in mind, and compiler writers soon found the ordering useful too.

## Where Both Grammars Run Out

The neat picture has a gap on each side, and the two gaps have a similar shape. ALGOL demands that a variable be declared before its block may use it, so that a name in one place must match a name in another, however long the name is. A context-free grammar cannot state that. Robert Floyd argued in 1962 that no grammar of the BNF type could define ALGOL 60 completely, and the report had in fact put such requirements into English sentences beside the rules.

On the natural side, the question whether any human language goes beyond context-free grammar was argued over for years. The accepted counterexample came from Swiss German, in work done independently by Riny Huybregts and Stuart Shieber and published in 1984 and 1985. In the clause *mer em Hans es huus hälfed aastriiche*, "we helped Hans paint the house", the nouns come first and the verbs follow in the same order. "Helped" demands the dative *em Hans*, "paint" demands the accusative *es huus*, and further nouns and verbs can be added, so that the first noun must match the first verb, the second the second, and so on. If this can go on without limit, the crossed matching is more than a stack can manage.

The two facts were established in different ways. To know what ALGOL requires, one opens the report. Shieber asked speakers. When he changed the case on Hans, his informants rejected the sentence and named the case marking as the fault. A linguist's grammar of Swiss German is a theory about those judgements, and if it disagrees with the speakers, the grammar is wrong. If a program disagrees with the grammar of ALGOL, the program is wrong.

## The Best Case Against This

The objection I take most seriously is that formal languages have users too, and that documents do not interpret themselves. The ALGOL report proves it. In February 1960 Naur had a telephone call from Adriaan van Wijngaarden, speaking also for Edsger Dijkstra, about what it should mean for a procedure to use its own name inside its body. Naur added one English sentence, and other members found out later that they had approved recursion. When the report was revised, its authors listed five matters they had failed to settle, among them the side effects of functions. The syntax was exact, while the meaning depended on readers of English.

Users can also refuse to follow. Python 3 was released in December 2008 as a deliberate break with Python 2, and so many programmers stayed where they were that support for the old version ended only on 1 January 2020. They resemble the people who go on saying *hediye*.

I accept all of this, and it narrows the claim. Programmers could delay Python 3, but during those eleven years no amount of Python 2 code made the old `print "hello"` legal in the new language. A program written that way failed at the first line. With Turkish, use is the only court there is. A word that enough people say is Turkish, whatever the Society has printed, and a word that nobody says is only an entry in the *Tarama Dergisi*. The same dependence on people is what lets natural languages leave so much unsaid: a listener can repair a wrong ending or guess what "it" refers to, and a compiler has no licence to do either.

Committees therefore do best with a natural language where it is used most like a formal one, in technical terms that are defined in a book and taught in a classroom. The experiment of 1933 can be checked in any stationery shop in Turkey. *Yazak* is not on the shelves. A child who starts school there buys a *kalem*, and a few years later draws an *üçgen* with it.
