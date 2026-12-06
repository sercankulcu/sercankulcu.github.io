---
title: 'Toyota The Company That Made Efficiency A Philosophy'
excerpt: "How Toyota turned efficiency into a philosophy: Jidoka, Just-in-Time, Kanban, Kaizen, Genchi Genbutsu, Five Whys and Andon, and what software teams can learn."
date: 2024-10-12
permalink: /posts/2024/10/toyota-the-company-that-made-efficiency-a-philosophy/
tags:
  - manufacturing
  - lean
  - kaizen
  - engineering
---

Toyota is one of the world's largest car makers, but that is not why engineers outside the car industry know its name. Words such as **Kaizen**, **Just-in-Time**, **Jidoka** and **Kanban** left Toyota's factories decades ago and entered the everyday language of hospitals, logistics companies and software teams. Few companies have changed how other people think about work. Toyota did, and it did so by paying attention to things that looked too small to matter.

## A loom that stopped itself

The story starts with weaving machines. Sakichi Toyoda was an inventor in the textile industry, and his Type G automatic loom of 1924 had a simple but important feature: if a thread broke, the machine stopped by itself.

Without that feature, a loom kept running after something went wrong and produced defective cloth until a person noticed. With it, defects stopped at the point where they appeared, and one worker could look after many machines, because the machines themselves signalled when something was abnormal.

This became the principle of **Jidoka**, often translated as "automation with a human touch": when a problem occurs, do not let the process continue producing bad output. Software engineers know the same idea as fail-fast design. A failed test should stop the deployment pipeline; corrupted input should be rejected, not passed on. Stopping looks inefficient in the moment. Letting a problem flow downstream is almost always more expensive.

## Scarcity as a teacher

Sakichi's son, Kiichiro Toyoda, took the family into cars, and Toyota Motor Co. was founded in 1937. After the Second World War the company faced a market and a budget nothing like those of Detroit. American factories produced huge volumes of similar cars for an enormous home market. Japan's market was small, capital was scarce, and Toyota needed to make many different models in small quantities. Building large stocks and hoping customers would buy them was not an option.

Under the engineer Taiichi Ohno, Toyota spent the following decades building what became the **Toyota Production System** (TPS). Its basic move was to treat inventory, waiting, unnecessary movement, defects and overproduction not as normal parts of manufacturing but as problems to be removed.

## Just-in-Time, Kanban and waste

**Just-in-Time** means producing only what is needed, when it is needed, in the quantity needed. Extra stock is not free: it takes space, has to be counted and moved, can be damaged and can become obsolete after a design change. Worse, it hides problems. If one process produces parts faster than the next can use them, a warehouse in between lets both continue without anyone noticing the imbalance. Remove the stock, and the bottleneck becomes visible.

The tool that made this work was **Kanban**, which is simply a signal. Instead of each process pushing parts forward as fast as it can, a card or container returned from downstream tells the upstream process to make a replacement. Production becomes a **pull** system driven by actual use.

Toyota called waste **Muda** and named its usual forms: transport, inventory, motion, waiting, overproduction, overprocessing and defects. Later writers often add unused talent. The categories translate easily. A developer waiting two days for a code review is waiting waste. Typing the same data into three systems is overprocessing. A feature nobody uses is overproduction. A bug that reaches customers is a defect, with all the rework that follows.

## Kaizen and the value of small changes

**Kaizen** means continuous improvement, and what made Toyota's version different was the size of the improvements it valued. Moving a tool closer to a worker, changing the order of two steps or redesigning a container to avoid an awkward reach all counted.

The arithmetic explains why. An operation with ten unnecessary seconds, done 400 times a day, wastes more than an hour of one worker's day. Across 50 workers, it is more than 55 hours of human time every day. Repetition turns a small problem into a large one, and a small fix into a large saving. The people who see these details are the ones doing the work, not managers reading reports, so Kaizen depends on taking workers' suggestions seriously.

Kaizen also explains Toyota's attitude to **standards**. A standard is the best known method at the moment, not a permanent rule. When someone finds a better way, it is tested and becomes the new standard. Without a standard there is no baseline, and no way to tell whether a change is an improvement.

## Go and see, and ask why

**Genchi Genbutsu** means "go and see for yourself". If a report says an assembly step is 15% slower than planned, a meeting will produce opinions; standing next to the line may show that a worker waits for parts, or that the real process differs from the documented one. The same is true of a website with a low sign-up rate: the dashboard shows the number, but watching a user may show a button hidden behind the mobile keyboard. The report contains the number; the workplace contains the explanation.

The **Five Whys** technique, also associated with Toyota, pushes past the first explanation. A machine stopped because a fuse blew. The fuse blew because a bearing was overloaded. The bearing was overloaded because lubrication was poor, and so on, until the answer points at a maintenance process rather than a fuse. The number five is not important. Refusing to treat the first visible cause as the root cause is.

The **Andon** cord, which lets any worker stop the line when something is wrong, follows the same logic as the self-stopping loom. A defect found immediately is cheap; the same defect repeated in hundreds of cars is not. Toyota's phrase for this is building quality into the process rather than inspecting it in at the end. Continuous integration, automated tests, static analysis and monitoring are the software world's versions of the same idea.

## Copying the tools, missing the system

Western researchers studied these methods in the 1980s. John Krafcik used the word "lean" for them in 1988, and the book *The Machine That Changed the World* (1990) made **lean production** famous. Lean thinking later shaped Lean Software Development, Agile practices and DevOps.

But the tools work only together. Cutting inventory without reliable suppliers produces shortages. Giving workers a cord to stop the line, and then blaming them when they pull it, produces fear instead of quality. A Kanban board where work-in-progress is allowed to grow without limit changes how the process looks, not how it works. The visible parts of Toyota's system are easy to copy. The culture that lets someone say "this process does not make sense" and be heard is much harder.

## Limits and resilience

Toyota has had its own failures, most visibly the large recalls of 2009 and 2010 over unintended acceleration. Continuous improvement does not produce a company without problems; it produces one that is better at seeing and responding to them.

Just-in-Time also raises a real engineering question: how much redundancy is waste, and how much is resilience? The COVID-19 pandemic and the chip shortage made this concrete. Toyota itself had learned from the 2011 earthquake and tsunami, after which it built a detailed map of its suppliers and kept larger stocks of semiconductors. When the shortage hit in 2021, it coped better than many rivals. Lean does not mean minimizing every number. It means optimizing the whole system, and sometimes the system needs a buffer.

The same warning applies to local improvements. A department that produces 30% more parts than the next step can use has created inventory, not value. A team that writes code twice as fast while testing stays the same has created a queue. A support desk that shortens calls but makes customers call twice has improved a metric and made the service worse.

## What stays with me

What I take from Toyota is not a single technique but a way of looking: an organization as a set of connected processes, where a defect created here shows up as a delay somewhere else, and a small change repeated thousands of times matters as much as a big one. Most of Toyota's ideas look modest on their own. Together they changed manufacturing, and they still have a lot to say about how we build software.
