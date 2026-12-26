---
title: 'Alphabets, Strings, and Codes'
date: 2025-10-21
description: "From Morse and ASCII to UTF-8 and Huffman coding, alphabets, strings and codes are defined, and a Turkish ü example shows that bytes cannot name their own code."
permalink: /nature/132-alphabets-strings-and-codes/
chapter: 8
chapter_title: 'Information and Representation'
order: 132
tags:
   - symbols
   - encoding
   - codes
   - formal-languages
   - representation
---

Text, numbers, computer programs, genetic sequences and digital files look very different, but they are built from the same three ingredients. Take a finite set of distinguishable symbols, arrange them in sequences, and add rules that say how sequences correspond to something else. Computer science calls these ingredients the **alphabet**, the **string** and the **code**. They sound like school vocabulary, yet together they explain how a handful of marks can carry an unlimited variety of messages. They also carry a lesson that is easy to state and easy to forget: a string never contains its own meaning. The meaning lives in the code, and a string read with the wrong code becomes nonsense, or worse, a different message.

## Alphabets and Strings

In formal language theory, an **alphabet** is simply a finite set of symbols, usually written $$\Sigma$$. The binary alphabet is $$\Sigma=\{0,1\}$$, and a four-letter alphabet that mirrors the DNA bases is $$\Sigma=\{A,C,G,T\}$$. The symbols need not be letters in the ordinary sense; they only need to be reliably distinguishable. If a system cannot tell two states apart, they cannot serve as two symbols. Digital electronics achieves this by treating a whole range of low voltages as 0 and a range of high voltages as 1.

A **string** is a finite sequence of symbols from an alphabet. Over the binary alphabet, `0`, `101` and `001101` are all strings, and order matters: `01` and `10` are different strings. The **length** of a string $$w$$, written $$\lvert w\rvert$$, counts symbol positions, not meaning, so for $$w=10110$$ we have $$\lvert w\rvert=5$$. There is also the **empty string**, usually written $$\epsilon$$, which contains no symbols at all and has length zero. It may look like a technicality, but it plays the same role in strings that zero plays in arithmetic or the empty set plays in set theory: a legitimate object that makes the rules work without exceptions.

Strings can be joined by **concatenation**, which simply writes one after the other. If $$x=01$$ and $$y=110$$, then $$xy=01110$$ and $$yx=11001$$, so unlike addition of numbers the order of the parts changes the result. Lengths, on the other hand, add up neatly:

$$
\lvert xy\rvert=\lvert x\rvert+\lvert y\rvert, \qquad x\epsilon=\epsilon x=x .
$$

The set of all finite strings over $$\Sigma$$, including the empty string, is written $$\Sigma^*$$. Here lies the real power of the idea: a finite alphabet generates infinitely many strings. Over a binary alphabet there are exactly $$2^n$$ strings of length $$n$$, so already at length 10 there are 1024 of them, and the count doubles with every extra position. Twenty-six letters are enough for every book that has been or will be written in English, and two symbols are enough for every file on every computer.

## Why Binary?

Digital computers reduce everything to the alphabet $$\{0,1\}$$, not because two is a special number, but because two-state physical systems are cheap to build and easy to distinguish in the presence of noise. Nothing in mathematics requires it. Decimal digits, the 26 letters of English, the four DNA bases and the tens of thousands of Chinese characters are all alphabets in the formal sense. Binary is a practical foundation for modern machines, not a law of nature.

## Codes

A **code** is a rule of correspondence that maps symbols or messages in one alphabet to strings in another. Morse code, developed in the late 1830s and 1840s by Samuel Morse and Alfred Vail, maps each letter to a pattern of short and long signals: A is short-long, E, the most common letter in English, is a single short signal. The same pattern can be sent as sound, flashes of light or electrical pulses, so the code is independent of the medium that carries it.

Codes are conventions. Nothing about the letter A forces it to correspond to the number 65, as it does in ASCII, the American Standard Code for Information Interchange, first published in 1963. ASCII used seven bits and covered only 128 characters, enough for English but not for most of the world's writing. **Unicode**, first released in 1991, assigns a numbered **code point** to characters from almost every script, and encoding schemes such as UTF-8, designed by Ken Thompson and Rob Pike in 1992, turn those code points into sequences of bytes. Another committee could have chosen other numbers; what matters is that the sender and the receiver use the same mapping.

These standards show that even ordinary writing has several layers. A code point stands for an abstract character, while a **glyph** is a particular visual shape for it in some font, style and size. Numbers have the same kind of layering. The number ten can be written $$10$$ in decimal, $$1010$$ in binary or $$A$$ in hexadecimal, and the quantity is the same each time. A text message passes through a whole chain of such mappings, roughly idea, words, characters, code points, bytes, electrical signals, and the receiver runs the chain backwards. Communication succeeds because each pair of layers stays coordinated.

## A Worked Example: When the Code Is Wrong

Anyone who writes Turkish on a computer has seen what happens when that coordination fails. Take the letter ü. Unicode gives it the code point U+00FC, which is 252 in decimal and 11111100 in binary. UTF-8 cannot store a value above 127 in one byte, so it splits the bits into a two-byte pattern of the form `110xxxxx 10xxxxxx`. The eleven bits `00011111100` fill the slots as `11000011 10111100`, which in hexadecimal is the byte pair C3 BC. So far everything is mechanical and correct.

Now suppose a program receives those two bytes but believes the text is in Latin-1, an older code that uses exactly one byte per character. It reads C3 as Ã and BC as ¼, and the reader sees "Ã¼" where the writer typed "ü". The Turkish ş goes the same way: UTF-8 stores it as C5 9F, and the common Windows-1252 code turns that into "ÅŸ". Nothing in the bytes was damaged. Every bit arrived exactly as it was sent. The message broke because the two ends disagreed about the code, and the bytes themselves had no way to say which code they were written in. That is why web pages and e-mails declare their character set in a header: the label has to travel beside the string, because it cannot be found inside it.

## Designing Good Codes

Once codes are seen as mathematical objects, they can be designed for specific goals. One goal is unambiguous decoding. In a **prefix code**, no code word is the beginning of another, so a continuous stream of symbols can be split into words without separators. Morse code needs pauses between letters exactly because it is not a prefix code: the code for E is also the start of the code for A.

A second goal is efficiency. If frequent symbols get short code words and rare symbols long ones, the average message becomes shorter. David Huffman's 1952 algorithm builds the best such prefix code for a given set of symbol frequencies, and it is still part of formats like ZIP, JPEG and MP3. A small case shows the gain. Suppose a source sends four symbols with probabilities 1/2, 1/4, 1/8 and 1/8. A fixed code needs two bits for each. Huffman's method gives them the prefix code words `0`, `10`, `110` and `111`, and the average length becomes

$$
\tfrac{1}{2}\cdot 1+\tfrac{1}{4}\cdot 2+\tfrac{1}{8}\cdot 3+\tfrac{1}{8}\cdot 3=1.75
$$

bits per symbol, an eighth shorter, with no loss of information. A third goal is reliability: codes can add structured redundancy so that errors are detected or even corrected. These techniques are the subject of the later essays on encoding and bits; the point here is that the choice of code is a design decision with real consequences.

## DNA as a String

Because DNA uses the four bases $$\{A,C,G,T\}$$, a DNA molecule can be treated formally as a string, which is what makes modern bioinformatics possible. In protein-coding regions the cell reads the sequence in groups of three called **codons**. With four bases there are $$4^3=64$$ possible codons for 20 amino acids plus stop signals, so most amino acids have several codons. This mapping, the genetic code, is one of the clearest code-like systems in nature. But the formal description leaves something out. The "codebook" is not a table anyone consults; it is an evolved set of molecules whose chemistry makes certain codons pair with certain amino acids.

## Formal Languages: Syntax Before Meaning

A **formal language** is any set of strings over an alphabet. Not every string has to belong to it: a grammar or rule system decides membership. Programming languages and logical calculi are defined this way. A compiler first checks whether a program is grammatically valid before it does anything with it, and a logician can ask whether a formula is well formed without asking what it says. The separation of syntax from meaning is one of the foundations of logic and computer science.

That separation is also a warning. A bit string can represent an integer, a piece of text, a pixel or a machine instruction, and the string itself carries no visible label saying which. The code decides. The four bytes 41 42 43 44 are the text "ABCD" in ASCII, but read as one little-endian integer they are 1,145,258,561, and read as machine instructions on an x86 processor they are something else again. In my view this is the most useful thing to take from the vocabulary of alphabets and strings: whenever data goes wrong, ask first whether the symbols changed or only the agreement about what they stand for. Before looking at codes in action, though, it is worth asking a more basic question that this formal picture takes for granted: what it means for one thing to stand for another at all.
