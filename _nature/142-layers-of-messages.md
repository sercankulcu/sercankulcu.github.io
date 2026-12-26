---
title: 'Layers of Messages'
date: 2025-10-31
description: "Network encapsulation, HTML markup, tone, quotation, meta-messages and gene regulation show that one message is a stack of layers that can fail separately."
permalink: /nature/142-layers-of-messages/
chapter: 8
chapter_title: 'Information and Representation'
order: 142
tags:
   - message
   - layers
   - representation
   - communication
---

A message is rarely just one thing. When you send a sentence through a messaging app, the visible words are only the top layer. Underneath lie character encodings, application formats, network protocols, packets and finally electrical or optical signals. One act of communication becomes a stack of representations, and each layer treats the one below it as its medium. Seeing these layers clearly explains a good deal about how communication works and how it fails.

## Stacks in Machines

Computer networks give the cleanest example. An application produces data, and on its way out each layer wraps that data with extra information of its own. In the familiar TCP/IP picture, a message becomes application data, the data becomes a transport segment, the segment becomes a network packet, the packet becomes a link-layer frame, and the frame finally becomes a physical signal on a wire, a fibre or a radio channel. This wrapping is called **encapsulation**. The receiver unwraps the layers in reverse order.

Each layer usually adds a header with fields such as source and destination addresses, a sequence number, the protocol type and an error check. Users never see these fields, yet nothing would arrive without them. A message, in other words, can carry information about how the message itself should be handled. More generally this is **metadata**: data about data, describing format, origin, time, length, encoding or ownership. A digital photo holds pixels, but it may also record the camera model, the date and the orientation in which it was taken.

The web adds layers of a different kind. In the markup

```html
<strong>Hello</strong>
```

the reader sees only "Hello," while the browser is told that this text is important, and it usually shows it in bold. The markup is a message to the rendering system about how to treat another message. CSS sits on top of that: HTML describes the structure of the document and CSS its presentation, so the same text can be restyled completely without changing a word. Source code is layered as well. A line may be meaningful to a programmer, parsed as syntax by a compiler, translated into machine instructions, and executed as transitions of electrical state. A comment in that code is addressed only to humans; the compiler skips it. One file thus carries separate messages for separate readers.

Order matters in these stacks. If data is compressed and then encrypted, the receiver must decrypt first and decompress second; trying to decompress ciphertext produces nonsense. Containers and channels add yet more structure. A video file in a container format may hold a video stream, several audio tracks, subtitles and metadata, all kept in step with each other. **Multiplexing** lets many logically separate streams share one physical medium, as when many telephone calls travel over the same fibre and are separated again at the far end.

## Stacks in Language

Human speech has layers too, though they are less tidy. A sentence carries word meanings, grammatical structure, tone, implication and social intention all at once. Take the one-word reply "Fine." Depending on the situation and the voice, it can mean real agreement, resignation, irritation or dismissal. The word layer is tiny; prosody and situation carry most of the message. Tone, in this sense, is not decoration but a channel of its own, conveying emotion, confidence, sarcasm and urgency.

Writing replaces some of these cues with typography. Capital letters can signal shouting, bold type emphasis, and quotation marks distance or irony. Emojis restore pragmatic signals that plain text lacks: the same sentence ends very differently with 🙂 than with 🙄. "Could you close the window?" shows how many layers a polite sentence can hold. Literally it asks about ability; pragmatically it is a request; socially its indirect form signals politeness.

Messages can also contain other messages. An email quotes an earlier email, a news report quotes a speech, a novel includes a letter written by one of its characters, and each inner message has its own speaker and context. Quotation creates a particularly important shift of level. "Snow is white" talks about snow, while the sentence *"Snow is white" has three words* talks about a sentence. Language can move from the object level to the meta level, a distinction that becomes crucial when we reach self-reference later in the series.

Explicit **meta-messages** do the same job in conversation: "I'm joking," "This is confidential," "Don't take that literally." They tell the listener how to read another layer. Framing works at a still higher level. The same event can be described as a loss, a sacrifice, an investment or a risk; the facts overlap, but the frame changes what seems relevant and how it feels. Conversation even has something like a protocol, with expectations about who speaks first, how a message is acknowledged and what happens after a misunderstanding.

## Stacks in Cells

Biology shows layering of yet another kind. A gene's DNA sequence is only one part of the system that decides its effect. Regulatory regions and the proteins that bind them determine when, where and how strongly the gene is expressed, so a gene may be present in every cell and active in only a few. Chemical marks on DNA and on the histone proteins around which it is wound change how accessible a region is, without altering the base sequence itself. After transcription, RNA can be spliced in different ways, and proteins can be modified after they are made. Cellular signalling then connects all this to conditions outside the cell. The effect of one sequence depends on several surrounding layers.

## Why Layers Matter

Because the layers are partly independent, they can fail independently. A message may cross the network intact, open in the right program and display every word correctly, while the sarcasm in it is completely missed. The technical transmission succeeded; the pragmatic communication failed.

Layer confusion also lies behind many disagreements. Ask whether DNA "contains information" and the answer depends on the level. At the level of sequence, in the technical sense, it clearly does. At the level of human language, the analogy is limited, because there is no reader and no intended meaning. Naming the layer often dissolves the dispute.

No single layer is privileged. The lower layers are physically necessary, and the higher ones organise function and meaning; neither can always replace the other. The electrical signals in a network cable explain how a joke reached your phone, but they will never explain why it was funny.
