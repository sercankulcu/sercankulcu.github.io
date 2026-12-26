---
title: 'Could We Be Living in a Simulation?'
date: 2026-05-29
description: "Hossenfelder's challenge, quantum costs, a virtual machine escape and Chalmers's virtual realism suggest the general simulation claim is possible but empty."
permalink: /nature/352-could-we-be-living-in-a-simulation/
chapter: 19
chapter_title: 'Reality and the Final Questions'
order: 352
tags:
   - simulation
   - reality
   - epistemology
   - falsifiability
   - skepticism
---

[The previous essay](/nature/351-the-simulation-argument/) set out Nick Bostrom's trilemma, its anthropic counting, the proposed lattice test with cosmic rays, and the old sceptical scenarios behind it. I will not repeat that material here. This essay asks the direct question instead: could we actually be living in a simulation, and what would follow if we were? My answer is that the question only becomes interesting when it is turned into specific claims about cost, access and consequences. In its general form the hypothesis can absorb any observation, so it is possible but empty. In its specific forms it starts to make demands, and those demands are where we can actually think about it.

## The general version says too little

If a simulation reproduced every possible observation, nothing inside it could tell it apart from base reality, and the two hypotheses would be empirically equivalent. The popular "clues" do not change this. The Planck length

$$
\ell_P=\sqrt{\frac{\hbar G}{c^3}}
$$

and the speed of light $$c$$ are often read as the pixel size and clock speed of the universe, but, as the previous essay noted, a physical theory can be discrete or have a speed limit for its own reasons.

The physicist Sabine Hossenfelder pressed a sharper point in a 2021 blog post that called the simulation hypothesis pseudoscience. Her complaint was not that the idea is impossible but that its supporters never do the work. Our best theories have exact symmetries; special relativity, for example, says that the laws look the same to every observer moving at constant speed. A computer running on a fixed grid of points has a preferred frame built into it. Anyone who claims our world runs on such a machine owes us an account of how the grid stays hidden while all the symmetries we measure survive. Nobody has given that account. I find this the most useful criticism, because it turns a vague possibility into a homework problem. A simulation hypothesis that says how the computation works could be wrong, and only one that could be wrong deserves to be called scientific.

## What it would cost

The first specific demand is cost. In 2002 the physicist Seth Lloyd estimated the computing capacity of the observable universe itself: since the Big Bang it could have performed at most about $$10^{120}$$ elementary operations on about $$10^{90}$$ bits. A machine that computed our universe particle by particle would need at least comparable resources, so the simulator's world would have to be far larger or far stranger than ours.

Quantum systems make the problem worse. Describing $$n$$ interacting quantum bits exactly on a classical computer takes $$2^n$$ numbers. A short worked example shows what this means. For only 300 particles,

$$
2^{300} = (2^{10})^{30} \approx (10^{3})^{30} = 10^{90},
$$

which is more numbers than there are atoms in the observable universe, usually estimated at about $$10^{80}$$. Physicists have clever methods that avoid this cost for many systems, but not for all. In 2017 Zohar Ringel and Dmitry Kovrizhin published a paper in *Science Advances* showing that a standard classical technique, quantum Monte Carlo, cannot efficiently simulate certain systems with a quantum effect related to the thermal Hall effect. Some newspapers reported this as proof that we are not in a simulation. It is not. It rules out one method on classical hardware, and the simulator might use a quantum computer or physics we cannot imagine.

The defender's reply is that a simulator would not compute everything. It would render detail only where someone looks, the way a video game draws only what is on the screen. This is a real possibility, but it is not free. Lazy rendering has to stay consistent across billions of observers, telescopes and particle detectors that compare notes, and every shortcut is a place where an inconsistency could appear. So the cost argument does not disprove the hypothesis. It shows that a cheap simulation would be a fragile one, and a fragile one is the kind that might be tested.

## Inside the sandbox

My own field offers a closer analogy than the video game. On a server, programs from different users often run inside virtual machines, each believing it has a whole computer to itself. A well-built virtual machine sees only what its host chooses to show it: simulated disks, simulated network cards, a simulated clock. It may be told that it is virtual, but it has no instruction for looking directly at what lies outside.

Escapes do happen, but they show what an escape requires. In 2015 security researchers disclosed a flaw nicknamed VENOM in the virtual floppy disk controller of QEMU, software used by several popular virtualization platforms. Code inside a guest machine could overflow a buffer in that emulated device and run code on the host. The lesson is that the guest did not escape by thinking harder about its world. It escaped through a bug in an interface the host had built and exposed. For a simulated universe the analogy cuts both ways. If the simulators were careless, there might be a flaw to find, perhaps as an anomaly in some extreme experiment. If they were careful, there would be no interface at all, and our knowledge would end at the boundary. The film idea of "waking up" outside assumes a body waiting on the other side, which nothing in the hypothesis provides.

## If we were simulated

Suppose, then, that we are. What changes? Less than people expect. David Chalmers argued in 2003, in an essay on *The Matrix*, that the simulation hypothesis is better read as a claim about what our world is made of than as a sceptical claim that our beliefs are false. In *Reality+* (2022) he develops this into what he calls virtual realism: virtual objects are real digital objects, not illusions. If the chair you sit on is made of computation rather than of fundamental particles in a base universe, your belief that there is a chair is still true. Gravity still predicts orbits and chemistry still governs reactions. A deeper layer would not make these regularities false, just as quantum mechanics did not make Newton's mechanics useless for building bridges.

The economist Robin Hanson took the opposite approach in a 2001 paper, "How to Live in a Simulation". He asked what a rational person should do if they believed they were simulated, and suggested they might care a little less about the distant future, since the simulation could be switched off, and try to be more interesting to whoever is running it. I do not find this convincing. It depends on guessing the motives of beings we know nothing about, and any guess can be balanced by the opposite guess. A simulator studying history might want boring, typical lives; one making entertainment might want drama. When the motives are unknown, the advice cancels out.

Ethics changes in only one direction. If simulated beings can suffer, their suffering is real to them, so the hypothesis widens moral concern rather than shrinking it. It also raises an old question about personal identity in a new form: a software mind could be copied or restored from a backup, and whether the copy is the same person depends on whether we value physical or psychological continuity. All of this rests on the assumption that computation can produce consciousness at all. If it cannot, a simulated human could behave convincingly while experiencing nothing, and the question of whether *we* are simulated would answer itself, since we know we experience something.

My conclusion is that we could be living in a simulation, but that the general claim gives us nothing to test and nothing to do differently. The specific versions are more interesting precisely because they can fail: they must explain how our symmetries survive a grid, pay for quantum systems that resist classical computation, and keep their shortcuts invisible to every detector we build. If one day an experiment found an inconsistency of that kind, the question would change from philosophy into physics. Until then, the world we measure is the only world we have access to, and whatever runs underneath it, its regularities are what we mean by real. The idea leaves one honest worry behind: there may be levels of reality that no experiment from inside can reach, which raises the question of whether human knowledge can ever be complete.
