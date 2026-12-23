---
title: "Why a Text Message Has 160 Characters"
excerpt: "Twitter allows 140 characters because SMS allows 160, and SMS allows 160 because an engineer counted letters on a typewriter and looked at postcards."
date: 2010-07-13
permalink: /posts/2010/07/why-a-text-message-has-160-characters/
tags:
  - mobile
  - history
  - technology
  - internet
---

Twitter gives you 140 characters. People complain about it, make art out of it and write articles about what it does to our brains, but few of them ask where the number comes from. It comes from the mobile phone. Twitter was designed to work by text message, a text message has room for 160 characters, and 20 of them were kept for the user name.

That only moves the question one step back. Why 160?

## A man with a typewriter

In 1985 a German engineer called Friedhelm Hillebrand sat at a typewriter and typed ordinary sentences and questions, the kind of things that people might want to send each other. He counted the letters, spaces and punctuation marks. Most of them needed one or two lines, and nearly all of them were shorter than 160 characters.

Hillebrand was working on the standards for GSM, the new digital mobile network that Europe was planning. His group wanted to send short texts without building anything new for them. A phone and the network already exchange small control signals all the time, for example to measure how strong the reception is, and most of that channel is empty. A message could travel there almost for free, on one condition: it had to be very small.

At first it looked as if there was room for only 128 characters. With some more work the engineers arrived at 160, and the question was whether anybody could say anything useful in such a space. Besides the typewriter test there were two other arguments. Postcards usually had fewer than 150 characters on them, and business people had been sending short Telex messages for decades without feeling limited.

So the number was partly physics and partly a guess about people. The guess was good.

## The arithmetic

The payload of a text message is 140 bytes, which is 1120 bits. The basic GSM alphabet uses 7 bits for each character, and 1120 divided by 7 is exactly 160.

This also explains an unpleasant surprise that every Turkish user knows. The basic alphabet covers English and a selection of Western European letters. It does not have *ş*, *ğ* or *ı*. If your message contains one of them, the phone may switch to a different encoding with 16 bits per character, and then only 70 characters fit. One small hook under an *s*, and your message becomes two messages, with two prices.

Newer versions of the standard have a special table for Turkish, but the phone at the other end has to know it as well. In the meantime we have found our own solution. A whole generation writes *napiyon* and *yolliyacakmisin* with English letters. Our teachers think that we have forgotten the alphabet. We are only saving money. I have a [very good example](/memory/2010-05-26-send-a-little-extra/) of this on my own phone, from my brother.

## A limit you notice

I do not know how many postcards most people send in their lives, but I find one thing about them funny. Nobody ever told us that a postcard had a limit of 150 characters. We wrote something about the weather, sent our greetings and ran out of things to say by ourselves.

Now there is a limit, printed on the screen, counting down as we type, and suddenly 140 characters are not enough for anyone.

## Afterwards

Twitter doubled its limit to 280 characters in November 2017. By then the connection to the text message had long stopped mattering for most users. The 160 is still there underneath: a longer SMS is cut into parts of 153 characters, because each part needs a little space to say where it belongs, and the phone puts them together again.
