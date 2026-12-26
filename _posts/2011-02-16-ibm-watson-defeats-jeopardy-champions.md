---
title: IBM Watson Defeats Jeopardy Champions
excerpt: "How IBM's Watson beat Ken Jennings and Brad Rutter on Jeopardy in 2011: the DeepQA pipeline, its Toronto error, and why Watson Health was later scaled back."
date: 2011-02-16
permalink: /posts/2011/02/ibm-watson-defeats-jeopardy-champions/
tags:
  - artificial-intelligence
  - software
  - computing-history
---

Tonight the last of three Jeopardy episodes aired, and a computer won. IBM's Watson played two full games against Ken Jennings, who won 74 games in a row in 2004, and Brad Rutter, the biggest money winner in the show's history. The match was taped in January and broadcast on February 14–16, 2011, with the two games spread over three episodes. Watson finished with $77,147 in combined scores, against $24,000 for Jennings and $21,600 for Rutter. IBM gives the $1 million first prize to charity.

## The machine

Watson was not connected to the internet during the games. Everything it knew, about 200 million pages of encyclopedias, Wikipedia, dictionaries, newspapers, literary works and databases, was stored locally. The hardware was 90 IBM POWER7 servers with 2,880 processor cores and 16 TB of RAM, filling about ten racks in a room near the studio. It received each clue as text at the moment the clue appeared and pressed the buzzer with a mechanical actuator, like the human players.

That last point is the main criticism I have read today. Watson's timing on the buzzer was very consistent, and in Jeopardy a large part of winning is buzzing first when all three players know the answer. Some of its margin came from reflexes, not from understanding.

## How DeepQA answers a clue

IBM calls the software DeepQA, and the idea behind it is to produce many guesses and then judge them. First, a question analysis stage parses the clue and decides what kind of answer is wanted: a person, a place, a date, a film title. Then different search methods produce hundreds of candidate answers from the local corpus: keyword search, passage retrieval, matching named entities.

Each candidate is then checked by many separate scoring algorithms. One asks whether the candidate appears near the clue's key words in several sources. Another asks whether its type fits the expected answer type. Others look at dates, places and wordplay. A machine-learning model, trained on thousands of old Jeopardy clues, combines all these scores into one confidence number. Watson buzzes only when that number is above a threshold, because a wrong answer costs money. The threshold also changes with the game situation, so the system is a little braver when it is behind.

There is no single clever algorithm here. The strength is the combination: many weak signals, weighed against each other by a learned model, running in parallel fast enough to answer in about three seconds.

## Toronto

Watson's most famous mistake came at the end of the first game. The Final Jeopardy category was "U.S. Cities", and the clue asked for a city whose largest airport is named for a World War II hero and its second largest for a World War II battle. The answer was Chicago. Watson wrote "What is Toronto?????", and the row of question marks showed how unsure it was. It bet only $947, so the error cost almost nothing.

IBM's explanation is that Watson treats category titles as weak hints, because in Jeopardy they are often jokes or puns. Several towns in the United States are called Toronto, and the Canadian Toronto plays in baseball's American League, so text about "American" and "Toronto" is common. No single fact explains the answer; several weak associations pushed a wrong candidate slightly ahead of the others, and none of them was strong.

In the second game Jennings wrote a line under his Final Jeopardy answer that will probably be quoted for years: "I, for one, welcome our new computer overlords."

## My view

I was more impressed than I expected. Chess, which Deep Blue won in 1997, is a closed world with exact rules. Jeopardy clues are puns, half-sentences and cultural references, the kind of language computers have always handled badly. Watson did not understand them in a human sense, but it was right often enough, and it knew when it was not sure, which may be the more useful skill. IBM has said it wants to use the technology in fields such as medicine. That will be a much harder test, because a doctor's question has no Jeopardy writer behind it making sure there is one clean answer.

## Afterwards

IBM later took the Watson name into business software and into healthcare, with a project at MD Anderson Cancer Center announced in 2013 and Watson for Oncology, developed with Memorial Sloan Kettering. Real clinical questions proved much harder than Jeopardy clues. MD Anderson's project was shelved after costing about $62 million, and in January 2022 IBM agreed to sell the data and analytics part of Watson Health to the investment firm Francisco Partners.

**Sources:** [Watson, Jeopardy! champion (IBM History)](https://www.ibm.com/history/watson-jeopardy), [IBM Watson wins Jeopardy (Computerworld)](https://www.computerworld.com/article/1509819/ibm-watson-vanquishes-human-jeopardy-foes.html), [Watson Wasn't Perfect: IBM Explains the 'Jeopardy!' Errors (AOL)](https://web.archive.org/web/20240626221219/https://www.aol.com/2011/02/17/the-watson-supercomputer-isnt-always-perfect-you-say-tomato/), [How IBM Watson Overpromised and Underdelivered on AI Health Care (IEEE Spectrum)](https://spectrum.ieee.org/amp/how-ibm-watson-overpromised-and-underdelivered-on-ai-health-care-2650278241), [Watson Health Sale Signals More Pragmatic AI for Healthcare (InformationWeek)](https://www.informationweek.com/data-management/watson-health-sale-signals-more-pragmatic-ai-for-healthcare)
