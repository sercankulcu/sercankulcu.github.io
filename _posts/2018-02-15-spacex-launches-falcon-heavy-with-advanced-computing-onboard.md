---
title: SpaceX Launches Falcon Heavy With Advanced Computing Onboard
excerpt: "The first Falcon Heavy launch in 2018 and the redundant flight computers, engine controllers and landing software behind its three-booster recovery attempt."
date: 2018-02-15
permalink: /posts/2018/02/spacex-launches-falcon-heavy-with-advanced-computing-onboard/
tags:
  - technology
  - computing-history
  - history
---

SpaceX launched Falcon Heavy for the first time on February 6, 2018 from Kennedy Space Center's Launch Complex 39A, the same pad that sent Apollo 11 to the Moon in 1969. Elon Musk had said before the flight that there was a good chance it would not reach orbit. It did, and nine days later the pictures of two boosters landing side by side are still everywhere.

## The rocket and the car

Falcon Heavy is essentially three Falcon 9 first stages strapped together, with 27 Merlin 1D engines firing at lift-off. SpaceX rates it at 63,800 kg to low Earth orbit, 26,700 kg to geostationary transfer orbit and 16,800 kg to Mars. That makes it the most capable rocket in operation, and only a few retired rockets, such as NASA's Saturn V and the Soviet Energia, could lift more. SpaceX lists a launch price of about $90 million, far below what heavy rockets usually cost.

Both side boosters had flown before, as Falcon 9 first stages in 2016. Reusing them on a test flight was a statement of confidence in reuse itself.

The payload was a joke with a purpose. A new rocket's first flight is risky, and no customer wants to put a satellite on it, so test flights usually carry a block of concrete or steel. Musk sent his own 2008 Tesla Roadster instead, with a mannequin called "Starman" in a spacesuit at the wheel, "Don't Panic" on the dashboard screen, and a copy of The Hitchhiker's Guide to the Galaxy in the glovebox. Before releasing the car, the upper stage coasted for about six hours through the Van Allen radiation belts and then fired again. That long coast was the real test, because some U.S. Air Force missions need exactly that. The car was aimed at an orbit around the Sun reaching out to Mars's orbit; it slightly overshot, and the orbit's farthest point is about 254 million kilometres from the Sun.

## Computers that vote

For a computer engineer, the interesting part is what keeps such a machine stable. Each Merlin engine has its own controller watching chamber pressure, turbopump speed, propellant flow and temperature, and reporting to the main flight computers. Those computers combine data from inertial measurement units, GPS and the engines, and run guidance and control loops many times per second, steering each engine through hydraulic actuators that tilt its nozzle.

SpaceX has described its avionics as triple-redundant. Three independent computers run the same software at the same time and compare results. If one disagrees with the other two, its output is ignored. This is an old idea from aerospace and fault-tolerant computing, but SpaceX implements it in an unusual way: the flight software is written mostly in C++ and runs on Linux, developed in-house, instead of on the specialised certified operating systems that traditional rocket builders use. Cheaper, commercial hardware with redundancy on top is part of how SpaceX keeps costs down.

## The landings

About two and a half minutes after launch, the side boosters separated, turned around and flew back to Cape Canaveral. They landed almost at the same moment on Landing Zones 1 and 2. Each booster flew itself. A landing burn is too short and too sensitive for people on the ground to steer: the vehicle must react to wind, engine thrust and its own position within milliseconds, so the guidance, navigation and control software makes every decision on board.

The centre core was less lucky. It was meant to land on the drone ship "Of Course I Still Love You" in the Atlantic, but only one of the three engines needed for the landing burn relit. It hit the water at about 480 km/h, close enough to damage the ship. Musk said afterwards that the core had run out of TEA-TEB, the fluid that ignites the Merlin engines, after its longer and harder flight.

## My view

The landing pictures look like science fiction, but what impresses me more is the engineering approach: inexpensive hardware, made reliable by redundancy and software, and tested by flying rather than by years of paperwork. The failed centre core is a reminder that the approach still has rough edges. Whether customers will trust Falcon Heavy with expensive payloads will depend on the next flights, not this one.

## Afterwards

Falcon Heavy flew its second mission in April 2019 (Arabsat-6A), and landed all three cores for the first time, although the centre core later fell over on the drone ship in rough seas and was lost.

**Sources:** [Starman puts Earth in the rearview mirror (Spaceflight Now)](https://spaceflightnow.com/2018/02/08/starman-puts-earth-in-the-rearview-mirror/), [CBS News: Starman Tesla Roadster orbit](https://www.cbsnews.com/news/starman-tesla-roadster-orbit-spacex-falcon-heavy/), [High Seas Topple Recovered Falcon Heavy Core (Aviation Week)](https://aviationweek.com/defense/high-seas-topple-recovered-falcon-heavy-core), [Energia (Wikipedia)](https://en.wikipedia.org/wiki/Energia_%28rocket%29)
