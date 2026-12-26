---
title: Facebook Announces More Details of Libra's Technical Design
excerpt: "Libra's technical design: BFT consensus, the Move language, the reserve basket and Association, and why regulators ended the project while Move lived on."
date: 2019-07-15
permalink: /posts/2019/07/facebook-announces-more-details-of-libra-s-technical-design/
tags:
  - distributed-systems
  - software
  - computing-history
---

Tomorrow David Marcus, the Facebook executive in charge of Libra, will answer questions in the US Senate, and on Wednesday in the House. Before the politics takes over, it is worth looking at what Facebook and its partners have actually proposed, because the technical design published on June 18, 2019 is more interesting than most of the coverage suggests.

## The plan in short

Libra is meant to be a global digital currency for payments, especially for people without a bank account. Unlike Bitcoin, its value is not supposed to float freely. Each Libra coin will be backed by a reserve of bank deposits and short-term government securities in several stable currencies, so its price should stay roughly steady against that basket. The reserve earns interest, but that interest will not go to people holding Libra; it will first pay for running the system, and the rest will go to investors in the Association.

The network will be run by the Libra Association, based in Geneva, Switzerland. It started with 28 founding members, including Visa, Mastercard, PayPal, Stripe, eBay, Uber, Lyft, Spotify and Vodafone, and the aim is to reach about 100 before launch, planned for the first half of 2020. Each founding member is expected to invest at least $10 million and run a validator node. Facebook's own subsidiary, Calibra, will build a wallet for Messenger and WhatsApp. A test network is already running, and the core software, written in Rust, is open source on GitHub.

## Consensus without mining

Bitcoin lets anyone take part in validating transactions and uses proof-of-work to make cheating expensive. Libra makes a different trade. Only known members run validators, at least at the start, so the network can use a classic Byzantine fault-tolerant protocol. LibraBFT is based on HotStuff, an algorithm from VMware Research. A block becomes final after a few rounds of voting, each signed by more than two-thirds of the validators, and the system stays safe as long as fewer than one-third of them are faulty or malicious.

The benefits are clear: no energy spent on mining, fast and final confirmation, and much higher throughput than Bitcoin. The cost is trust. With a few dozen validators, users have to trust that most of these companies will not collude. The whitepaper says the move toward permissionless operation will begin within five years of launch, but it does not explain how a group of companies would give up that control.

The ledger itself is stored as a single versioned database protected by Merkle trees. A light client, such as a phone wallet, can check that a transaction is included without downloading the whole history.

## Move: money as a resource

The part I find most original is Move, a new programming language for transactions and smart contracts. In most languages, a coin balance is just a number that can be copied, overwritten or forgotten by mistake. In Move, money is a "resource" type: the compiler and the bytecode verifier make sure a resource can be moved from one place to another but never copied and never silently dropped. Ethereum has lost real money to bugs in Solidity contracts, such as the DAO attack in 2016 and the Parity wallet freeze in 2017. Move tries to make whole classes of such mistakes impossible to express. Custom transaction code is not allowed at launch, but the language is designed for it later.

## My view

Technically, I think Libra is a careful piece of work. It takes the parts of blockchain research that are useful (signed transactions, Merkle proofs, a safe language for money) and drops the parts that are expensive, such as mining. But a payment system is not only a technical design. The objections came quickly: France's finance minister said Libra must not become a sovereign currency, Federal Reserve chair Jerome Powell told Congress last week that it raises serious concerns about privacy, money laundering and financial stability, and President Trump criticised it on Twitter. With Facebook's record on user data, it is hard to ask people and governments to trust a currency it started. I expect the hearings this week to be about that trust, not about consensus algorithms, and I am not sure the Association has a good answer yet.

## Afterwards

Regulatory response was immediate and hostile: U.S. Senate Banking Committee hearings on July 16, 2019 and House Financial Services Committee hearings on July 17 grilled Facebook's David Marcus over monetary sovereignty, privacy (given Facebook's Cambridge Analytica history), and systemic financial risk. By October 2019, PayPal, Visa, Mastercard, eBay, and Stripe had all withdrawn from the Association, citing regulatory uncertainty. Calibra was later renamed Novi. The project rebranded as Diem in December 2020 with a simpler single-currency stablecoin design; the Diem Association sold its assets to Silvergate in January 2022 and wound down. The Move programming language outlived the project: the Aptos and Sui blockchains, both founded by former Meta engineers, adopted Move as their smart contract language.

**Sources:** [Coming in 2020: Calibra (Meta Newsroom)](https://about.fb.com/news/2019/06/coming-in-2020-calibra/), [The Diem Blockchain (Diem Documentation)](https://developers.diem.com/docs/technical-papers/the-diem-blockchain-paper/), [Statement by Diem CEO Stuart Levey on the Sale of the Diem Group's Assets to Silvergate](https://www.prnewswire.com/news-releases/statement-by-diem-ceo-stuart-levey-on-the-sale-of-the-diem-groups-assets-to-silvergate-301471997.html)
