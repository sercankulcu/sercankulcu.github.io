---
title: 'Why the Same Bits Can Mean Different Things'
date: 2025-10-25
description: "One byte can be 65, the letter A, a grey pixel or an x86 instruction; formats, byte order, types and the Mars Climate Orbiter loss show how systems fix meaning."
permalink: /nature/136-why-the-same-bits-can-mean-different-things/
chapter: 8
chapter_title: 'Information and Representation'
order: 136
tags:
   - bits
   - interpretation
   - representation
   - context
---

Consider the eight-bit pattern

$$
01000001
$$

What does it mean? It could be the number 65, the letter `A`, the brightness of a pixel, part of a machine instruction, or a fragment of a compressed file. In each case the bits are identical; only the interpretation changes. This simple fact has a deep consequence: **data does not carry one unavoidable meaning inside itself.** Memory contains physical states read as bits, and nothing in those states says "I am text" or "I am an integer". The meaning comes from a representational system around the bits. This essay follows one byte through several such systems, then looks at the structures, formats, types and protocols, that computers use to keep interpretations straight.

## One Byte, Four Readings

Read as an unsigned binary integer, the pattern gives

$$
0\cdot2^7+
1\cdot2^6+
0\cdot2^5+
0\cdot2^4+
0\cdot2^3+
0\cdot2^2+
0\cdot2^1+
1\cdot2^0
$$

which equals

$$
65
$$

The bits represent a number because we chose a positional numerical code. Now apply a second mapping layer, ASCII, in which 65 is the uppercase letter `A`. Nothing physical has changed, but the byte has become a character. Read instead as an 8-bit grayscale value, where 0 is black and 255 is white, 65 is a fairly dark grey, and the byte belongs to an image; its role there also depends on the image format, the channel it sits in and its position in the grid. Finally, hand the same byte to a processor's instruction decoder. On 32-bit x86 processors, the byte with value 65 (hexadecimal 41) is a complete instruction that adds one to the register ECX. On 64-bit x86 processors in their usual mode the same byte is no longer an instruction but a prefix that modifies the next one. The same pattern that spells a letter in a text file can direct computation in a program, and even its meaning as an instruction depends on the processor's mode.

## Formats Are Grammars for Bytes

Imagine receiving a large file with no name, no extension and no other information. Is it an image, audio, a program or compressed text? The bytes alone may not tell you. This is why **file formats** exist. A format specifies headers, the order and length of fields, metadata and encoding rules, so it works like a grammar for bytes.

Many formats begin with a recognisable signature, often called a **magic number**. A PNG file starts with a byte of value 137 followed by the letters `PNG`; a PDF starts with `%PDF`; a ZIP archive starts with `PK`, the initials of Phil Katz, who created the format. Software uses these signatures to guess the type of a file. But the signature does not make the file what it is. It is one more convention, and only an interpreter that knows the convention can use it.

**Metadata** plays a similar role. Image dimensions, a text file's character encoding, an audio file's sampling rate or a compression method are not part of the content, but without them the content may be impossible to decode correctly. Data and metadata work together.

## Order, Sign and Type

Interpretation reaches down even into the order of bytes. Suppose two bytes hold the values 0 and 1. Read with the most significant byte first, **big-endian**, they form the number 1; read with the least significant byte first, **little-endian**, they form 256. The terms come from Jonathan Swift's *Gulliver's Travels*, where two nations go to war over which end of a boiled egg to break; the computer scientist Danny Cohen borrowed them in 1980 for the equally fierce debate over byte order. Intel processors are little-endian, while network protocols traditionally send numbers big-endian, so programs constantly convert between the two.

The sign of a number is also a convention. The pattern

$$
11111111
$$

is 255 as an unsigned integer and $$-1$$ as a signed two's-complement integer. Same bits, different mathematical object. A 32-bit pattern can likewise be an integer, a floating-point number, an instruction or a memory address. The hardware stores only bits; the type chosen at a higher level decides how operations treat them.

Programming languages manage this through **type systems**. Declaring a variable as an integer, a string or a Boolean tells the compiler how to interpret its bits and which operations make sense. In many languages `5 + 6` gives

$$
11
$$

when the operands are numbers, but if they are the strings "5" and "6", the same `+` concatenates them into `56`. The symbols look the same; the meaning of the operation depends on type. Type errors are not academic. In September 1999 NASA lost the Mars Climate Orbiter because one team's software reported thruster data in pound-force seconds while the navigation software read the same numbers as newton-seconds. Every number arrived intact. It was interpreted under the wrong unit, and the spacecraft flew too low into the Martian atmosphere.

## Layers Inside Layers

Network communication shows how one stream of bits can carry several nested interpretations at once. When a web page reaches your computer, the same signal is read as electrical or optical pulses, then as Ethernet frames, inside those as IP packets, inside those as TCP segments, then as an HTTP message, and finally as HTML text encoded in UTF-8. Each layer interprets its part of the bit stream according to its own protocol and passes the rest upward without needing to understand it. Context acts as part of the decoder: the same byte is treated differently depending on whether it sits in a header, a text field or an image buffer. Interpretation is not stored in the local pattern; it is distributed across the system.

## Corruption Versus Misinterpretation

This view separates two problems that look alike from the outside. In **corruption**, the bit pattern itself has changed, through a faulty disk, a noisy cable or a cosmic ray. In **misinterpretation**, the bits are intact but decoded under the wrong rules, as when a text file is opened with the wrong character encoding or an audio file is displayed as an image. Both produce garbage, but the remedies are completely different: error-correcting codes help with the first and do nothing for the second.

Compression and encryption push the point further. A ZIP archive looks meaningless as text, and encrypted data is designed to look like random noise without the key. The information is present in some sense, but it becomes usable only when the right decoder, and in the case of encryption the right secret, is supplied from outside the data.

So the everyday phrase "the bits mean X" is shorthand. A more precise version is: **within system S, under decoding rule R, these bits are interpreted as X.** This formulation stops us from treating meaning as a physical property of the bit string, in the same way that a DNA sequence has effects only within the transcription and translation machinery of a particular cell.

## No Data Fully Describes Itself

It is tempting to think we could solve the problem with "self-describing" data, files that carry their own explanation in a header. Formats such as XML and JSON go a long way in that direction. But a header must itself be interpreted, which requires knowing at least the encoding of the header. At some point, some decoding assumptions must already be shared between writer and reader. No representation escapes all context.

Meaning is therefore built up through a hierarchy: bits become bytes, bytes become characters, characters become words, words become sentences, and sentences express intentions. Each level depends on the one below but adds structure the lower level does not contain. That raises the question of who, or what, does the interpreting at each level, and whether a processor or a cell interprets in the same sense as a human reader. The next essay takes up that question.
