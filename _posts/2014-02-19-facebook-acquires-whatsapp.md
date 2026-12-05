---
title: Facebook Acquires WhatsApp
excerpt: "Facebook's 2014 purchase of WhatsApp for about $19 billion, the lean Erlang backend behind 450 million users, and Jan Koum's 2018 exit over privacy."
date: 2014-02-19
permalink: /posts/2014/02/facebook-acquires-whatsapp/
tags:
  - technology
  - computing-history
  - history
---

Facebook announced the acquisition of WhatsApp on February 19, 2014 for approximately $19 billion — $4 billion in cash, $12 billion in Facebook stock, and $3 billion in restricted stock units for WhatsApp employees. The price was remarkable for a company founded in 2009 by Jan Koum and Brian Acton, two former Yahoo engineers, with around 450 million active users and only about 55 employees at the time of the deal.

WhatsApp's technical achievement was running a massive real-time messaging service with unusually lean infrastructure. The service used a customized Erlang-based backend — Erlang being a language designed at Ericsson for fault-tolerant, concurrent telecommunications systems — that allowed a small team to handle hundreds of millions of concurrent connections. Rick Reed, WhatsApp's early infrastructure engineer, had described scaling to 2 million TCP connections per server, an extreme ratio that made Erlang's lightweight process model essential.

The acquisition reflected Facebook's concern that it was losing mobile messaging to a fast-growing competitor outside its control. Messaging apps were evolving into platforms: WhatsApp was adding voice calls, groups, and multimedia, while others like WeChat in China were building payments and commerce.

## What Facebook is paying for

At first sight the price is hard to explain. WhatsApp charges most users about $1 a year after a free first year, and it shows no advertising, so its revenue is small compared with $19 billion. Divided by 450 million users, the deal values each user at roughly $42. Facebook's announcement makes clear that it is buying growth and position rather than income. About 70% of WhatsApp's monthly users are active on any given day, more than a million new users register every day, and the volume of messages is, in Facebook's words, approaching the SMS volume of the entire global telecom industry. Mark Zuckerberg describes the service as being "on a path to connect 1 billion people."

Seen this way, the deal is defensive as much as it is ambitious. Facebook's own Messenger is strong where Facebook is strong, but WhatsApp is the default way of talking in many countries where people pay per SMS and where Facebook is less central to daily life. A competitor with that reach, owned by someone else, could become the social network of the phone. Facebook already followed this logic in 2012 with Instagram, which it bought and then left to run largely on its own, and the WhatsApp announcement points to that model. The deal also shows how seriously Facebook takes the risk: if regulators block it, Facebook will pay WhatsApp a break-up fee of $1 billion in cash plus $1 billion in shares.

## The promises

The most interesting part of the announcement, to me, is not the money but the conditions. WhatsApp will keep its brand, its headquarters in Mountain View and its standalone app, and Koum will join Facebook's board. In a post on WhatsApp's own blog, Koum told users that what would change for them was "nothing", that there would still be no ads interrupting their conversations, and that the partnership would not have happened if the company had to compromise its core principles.

These promises matter because WhatsApp's appeal rests on being a simple tool that knows little about its users beyond a phone number and a contact list. Facebook's business rests on knowing a lot about its users and selling attention to advertisers. Today both sides say the two can live together. The real test will come in a few years, when the vesting period ends and Facebook looks for a return on the largest acquisition in its history.

## Afterwards

Jan Koum remained CEO under Facebook but resigned in April 2018 over disagreements about user data privacy policies, months before his restricted stock finished vesting.

**Sources:** [Facebook to Acquire WhatsApp](https://about.fb.com/news/2014/02/facebook-to-acquire-whatsapp/), [Facebook buying WhatsApp for $16B in cash and stock plus $3B in RSUs (TechCrunch)](https://techcrunch.com/2014/02/19/facebook-buying-whatsapp-for-16b-in-cash-and-stock-plus-3b-in-rsus/)
