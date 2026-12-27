---
title: 'Generative AI and Large Language Models'
date: 2026-04-02
description: "In 2023 a New York court was given six rulings that no judge had written. How a language model made them up shows what such a system does and does not learn."
permalink: /nature/295-generative-ai-and-large-language-models/
chapter: 15
chapter_title: 'Intelligence and Artificial Intelligence'
order: 295
tags:
   - generative-ai
   - transformers
   - artificial-intelligence
---

In March 2023 a lawyer in New York filed a brief on behalf of a man who said that a metal serving cart had hit his knee on a flight from El Salvador. The airline, Avianca, argued that he had sued too late. The brief answered with a series of earlier rulings in which courts had allowed more time, among them *Varghese v. China Southern Airlines*, decided by the Court of Appeals for the Eleventh Circuit. The airline's lawyers could not find the case. The judge could not find it either, and he ordered the text to be produced. What arrived had a docket number, three named judges and several pages of legal argument.

There had never been such a case. The lawyer who did the research had used ChatGPT, which he took to be "like a super search engine", and it had made up *Varghese* and five others. In June the judge, Kevin Castel, imposed a penalty of 5,000 dollars, and he attached the false opinion to his decision so that everyone could read it. It is worth reading, because the way in which it is wrong shows how these systems work.

## One word after another

A **large language model** does a single thing. It is given a piece of text and estimates, for every item in its vocabulary, how likely that item is to come next. The items are called **tokens**, and they are words or parts of words. By the chain rule of probability, the probability of a whole text is a product of such estimates:

$$
P(w_1,\ldots,w_n)=\prod_{t=1}^{n}P(w_t \mid w_1,\ldots,w_{t-1})
$$

To write, the model chooses one of the likely tokens, adds it to the text, and starts again with the longer text. This is what **generative** means here. A spam filter takes a message and returns a label, while a model of this kind returns more message.

It learns by the same game. During training it is shown an enormous amount of writing, one token at a time, and each time it is corrected according to how little probability it had given to the token that really came next. Nobody has to mark the right answers by hand, since the text contains them. The task sounds trivial until one tries to be good at it. To predict the next word in a page of a chemistry book, it helps to know chemistry. To predict the closing lines of a computer program, it helps to have followed what the program does.

Now consider what it takes to continue a sentence such as "See *Varghese v. China Southern Airlines Co., Ltd.*,". Legal writing is very regular. After the name comes a volume number, then "F.3d" for the series of law reports, a page, the court and the year. The model had seen this pattern countless times, and it wrote 925 F.3d 1339. That is a perfectly formed reference. If you look in volume 925 near that page, you find a different case, about different people, decided by a court in Washington.

The three judges were real too, and two of them do sit on the Eleventh Circuit, which covers Florida, Georgia and Alabama. The third belongs to the Fifth, next door. Until 1981 the two were a single court, and the names must have stood close together in a great many documents. The opinion quoted other rulings in support. Some of these did not exist, and some did but had nothing to do with the matter. At every point the text has what usually stands in such a place. It was never compared with a list of actual cases, because there is no such list inside the model, only the habits it has formed from reading.

## Keeping the thread

The opinion has another fault, which is a little surprising today. It starts with Susan Varghese, who is suing over the death of a George Scaria Varghese. A few paragraphs later the plaintiff is a man called Anish Varghese who was refused a seat on an overbooked flight from Bangkok. Judge Castel called the legal analysis "gibberish".

Holding on to who is who over several pages is the problem that made earlier language models so weak, and the design that largely solved it is the **transformer**, published by eight researchers at Google in 2017. Its central operation is called **attention**. When the model works on a token, it compares it with every earlier token in the text, gives each a weight according to how relevant it seems, and draws information from them in proportion. In the usual notation this is

$$
\mathrm{Attention}(Q,K,V)=\mathrm{softmax}\left(\frac{QK^T}{\sqrt{d_k}}\right)V
$$

where $$Q$$ holds what each token is looking for, $$K$$ what each token offers for comparison, and $$V$$ the information it passes on, while the division by $$\sqrt{d_k}$$ keeps the numbers in a convenient range. A pronoun can in this way reach straight back to a name on the first page. Many layers of this, with other calculations between them, make up the model. What the weights should be is not written down by anybody. It is learned along with everything else.

Learned, that is, as well as the size of the model and the amount of its reading allow. In 2020 a group at OpenAI found that the error in prediction falls smoothly, along a regular curve, as models are given more parameters, more text and more computing. This is the discovery behind the great spending that followed. In the same year their model GPT-3, with 175 billion parameters, showed something that had not been trained for directly. Given two or three examples of a task in its input, such as English words with their French translations, it would carry on with the next one. A Susan who turns into an Anish is the kind of slip that has become much rarer since.

## Why it said yes

A model fresh from this training continues texts, which is not the same as answering questions. Give it a question and it may well produce five more questions, as on an examination paper. To make an assistant of it, the developers train it further on examples of good answers, and then have people compare pairs of answers and adjust the model towards the ones they prefer. This is called **reinforcement learning from human feedback**.

The lawyer's own records show what such an assistant is like to deal with. He did not begin by asking whether the time limit could be extended. He told the program to "argue that" it could, and it argued. He asked for case law in support, then for specific holdings, then for more cases, and each time it gave him what a helpful colleague would give. Later, by his own account when he had begun to have doubts, he asked whether *Varghese* was a real case. It replied that the case did indeed exist and could be found on the well-known legal databases.

In that last answer it was doing what it had done all along. The question was one more piece of text to be continued, and in the documents that people write, a case that has been cited with a volume and a page is nearly always real.

The usual word for such inventions is **hallucination**, which suggests that something has gone wrong with a system that normally sees what is there. It may be better to say that inventing and remembering are one process here, and that the results differ in how well the reading covered the subject. Ask about a famous ruling, discussed in thousands of texts, and the likely continuation is also the true one. Ask for a ruling on whether an airline's bankruptcy stops the clock under the Montreal Convention, and there is almost nothing to go on except the form.

A paper by Adam Kalai and others in 2025 added a second reason. The tests by which models are compared mostly give a point for a right answer and nothing for either a wrong one or an "I don't know". Any student knows what to do in an examination of that kind. The authors proposed marking confident errors more severely than silence, so that a model which guesses would no longer come out ahead.

## What to make of it

One reaction to all this is to say that the machine is nothing more than a clever arrangement of other people's words. A well-known paper of 2021, by Emily Bender, Timnit Gebru and others, called such systems "stochastic parrots". The false opinion is their best exhibit. Yet the account that explains it also explains a good deal that a parrot could not do. The same procedure that filled in a plausible page number will translate a letter, find the mistake in a program that nobody has seen before, or put a contract into plain language, and be right. It has learned far more than strings of words, and it has no separate place in which the things that happened are kept apart from the things that would sound right. [The next question](/nature/296-do-language-models-understand/) is whether that deserves to be called understanding.

In practice the missing part is supplied from outside. A system can be made to search a database first and to write its answer from the documents it finds, with references that a reader can open. This is **retrieval-augmented generation**, and legal publishers now sell products that work in this way. A group at Stanford tested several of them in 2024 and found that they still gave false information in at least one answer out of six.

Image generators, which became widely known in the same years, are built on another principle. They are trained to remove noise from pictures, and they make a new one by starting from pure noise and removing it step by step, guided by a description. The result is open to the same doubt. A picture made in this way shows how such a scene would look, and nothing in it tells you whether there was one.

The judge gave the lawyers one more task besides the penalty. They had to write to each of the judges whose names appeared on the invented opinions, enclosing the ruling and a copy of the decision that the judge had never made.
