---
title: 'Encoding and Decoding'
date: 2025-10-23
description: "Encoding and decoding are traced through Shannon's chain, lossy compression, mojibake, Hamming and Reed-Solomon codes, sampling and the genetic code."
permalink: /nature/134-encoding-and-decoding/
chapter: 8
chapter_title: 'Information and Representation'
order: 134
tags:
   - encoding
   - decoding
   - communication
   - codes
   - representation
---

A message can change form many times without changing what it represents. When you speak on the phone, your voice becomes an electrical signal, then a stream of numbers, then compressed packets, then radio waves, and at the other end the whole chain runs backwards until a sound reaches someone's ear. **Encoding** is the step that maps one representation into another; **decoding** reconstructs or interprets the encoded form. The previous essays introduced codes as static tables of correspondence. Here the focus is on codes as processes: what they are designed to do, what they lose, and where they fail.

## The Communication Chain

Shannon's 1948 model of communication breaks the process into five parts: a source that produces a message, an encoder (he called it a transmitter) that prepares it, a channel that carries it, a decoder (receiver) that reconstructs it, and a destination. Noise can enter along the way. The model is simple, but it separates two different jobs. Source coding makes the message compact by removing redundancy. Channel coding protects it by adding redundancy back in a controlled way. Much of modern communication engineering consists of doing both well at the same time.

Some encodings are designed to be perfectly reversible. If encoding maps a message $$x$$ to $$y$$,

$$
E(x)=y
$$

and decoding recovers it,

$$
D(y)=x
$$

then nothing is lost. ZIP archives and PNG images work this way. Other encodings are **lossy**: JPEG images and MP3 audio deliberately discard detail that people are unlikely to notice, such as fine colour variation or quiet sounds masked by louder ones. The decoded result is an approximation, optimised for use rather than exact identity. Which is appropriate depends on the purpose; nobody wants a lossy compression of a bank statement.

## When the Decoder Is Wrong

Text encoding offers the clearest example of a decoding failure. If a file saved in UTF-8 is opened as if it used an older encoding such as Windows-1252, the Turkish word "güzel" appears as "gÃ¼zel". The two bytes that UTF-8 uses for "ü" are read as two separate characters. Japanese programmers, who met this problem constantly when several encodings competed, gave it a name: **mojibake**, roughly "character transformation". The striking thing about mojibake is that the data is undamaged. Every byte is exactly where it should be. Only the rule used to interpret them is wrong, which is a vivid reminder that data does not interpret itself.

Encoding is also different from encryption, though the two are often confused. Base64, which turns arbitrary bytes into letters and digits so they can travel in email, follows a public rule; anyone can decode it, so it hides nothing. Encryption transforms data so that recovering it requires a secret key. A cryptographic hash is different again: it maps any input to a short fixed-size value and is designed so that the original cannot in practice be worked out from it. Its purpose is to check identity, not to transmit content.

## Removing Redundancy: Compression

Compression works because real messages have structure. The simplest method, run-length encoding, replaces repetition with a count: instead of `AAAAAAA` it stores something like `7A`. Early fax machines used a version of this idea because scanned pages contain long runs of white. Huffman coding, mentioned in [the essay on alphabets, strings and codes](/nature/132-alphabets-strings-and-codes/), exploits uneven frequencies by giving common symbols short code words. More advanced compressors look for repeated phrases anywhere in the data, and video codecs exploit similarity across time. Consecutive frames of a film are usually almost identical, so most frames are stored as the differences from a neighbouring frame rather than as complete pictures. In every case, compression replaces predictable structure with a shorter description, and the decoder rebuilds the original or an approximation of it.

## Adding Redundancy: Error Correction

The opposite strategy protects data against noise. The simplest example is a **parity bit**: add one extra bit so that the total number of 1s is always even. If a single bit flips during transmission, the count becomes odd and the receiver knows something went wrong, although it cannot tell which bit. Richard Hamming, frustrated that the relay computers at Bell Labs stopped on errors over weekends, published codes in 1950 that place several parity bits so cleverly that the receiver can locate and correct a single flipped bit. Reed-Solomon codes, introduced by Irving Reed and Gustave Solomon in 1960, handle bursts of consecutive errors. They let a scratched CD play without audible gaps, allow a QR code to be read even when part of it is covered, and were used to protect images sent back by the Voyager probes. In all these cases mathematics restores information that the physical channel has damaged.

## From Continuous to Discrete

Encoding is not only digital. Radio broadcasting encodes sound by varying the amplitude (AM) or frequency (FM) of a carrier wave. But digital systems first have to turn a continuous signal into numbers, which takes two steps. **Sampling** measures the signal at regular moments. The Nyquist-Shannon sampling theorem says that a signal containing no frequencies above some limit can be reconstructed exactly if it is sampled more than twice as fast as that limit. Human hearing reaches about 20,000 hertz, which is why audio CDs use 44,100 samples per second. **Quantization** then rounds each sample to one of a finite number of levels, 65,536 levels for 16-bit CD audio. This rounding introduces a small, unavoidable quantization error. Encoding always imposes structure, and structure can mean approximation.

A digital image is built the same way, as a grid of samples called pixels, each storing numbers for channels such as red, green and blue. The pixels are not little pieces of the original scene; they are measurements in a representation, and the picture we see is reconstructed from them by a screen.

## Decoding in Cells

Biology contains a famous decoding system. DNA is transcribed into messenger RNA, and ribosomes translate the RNA three bases at a time into a chain of amino acids. The first codon to be cracked, in 1961, was UUU, which Marshall Nirenberg and Heinrich Matthaei showed codes for the amino acid phenylalanine. But a cell does not consult a table. Each transfer RNA carries a particular amino acid at one end and a matching three-base pattern at the other, and enzymes attach the right amino acid to each kind of transfer RNA. The code is operational: it exists because evolved molecular machinery makes the relation happen.

## Layers and Their Failures

A phone call passes through a long series of layers: meaning, words, sound waves, digital samples, compressed packets, electromagnetic transmission, and back again. Because representation is layered, failure is layered too. Bits can flip, packets can be lost, a character encoding can be mismatched, words can be ambiguous, and intentions can be misunderstood. These are different kinds of error with different remedies, and an error-correcting code cannot fix a misunderstanding.

The layers also mark a limit. A perfect decoder can reproduce a novel byte for byte without knowing anything about the story. Technical decoding reconstructs representation; understanding is a further step. What every successful decoding does require is shared structure: the sender and receiver must agree on the rules, whether those are UTF-8, Morse code or the grammar of a language. Underneath almost all of these modern layers lies one very small alphabet, 0 and 1, which means nothing at all until both sides have agreed how to read it.
