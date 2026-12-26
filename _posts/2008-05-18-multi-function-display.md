---
title: 'Multi-Function Display'
excerpt: "How multi-function displays replaced cockpit gauges, from the F/A-18 to the A380 and the Garmin G1000, what they show, and the human-factors problems of reconfigurable screens."
date: 2008-05-18
permalink: /posts/2008/05/multi-function-display/
tags:
  - hardware
  - embedded-systems
  - engineering
---

Singapore Airlines has now been flying the Airbus A380 between Singapore and Sydney for almost seven months; the first commercial flight was on October 25, 2007. Most of the coverage has been about the size of the aircraft and the suites in the cabin. What caught my attention was the flight deck, and in particular two screens in the middle of it.

The A380 cockpit has eight nearly identical LCDs, each about 15 by 20 centimetres. Two show primary flight data, two show navigation, one shows the engines and one the aircraft systems. The last two are multi-function displays, or MFDs, and they work differently from anything in earlier Airbus cockpits. Each pilot has a keyboard and cursor control unit, made by Thales, with a QWERTY keypad and a trackball. The pilot moves a cursor across the MFD and types into it, much like using a desktop computer. These screens are the main way to talk to the flight management system, a job that older aircraft give to small text terminals with a keypad.

<img width="200" height="200" alt="mfd" src="/images/posts/multi-function-display.webp" style="float: left; margin-right: 10px;" />

## How we got here

The basic idea of an MFD is older than the A380. Instead of giving every function its own instrument, one screen changes its content according to what the pilot needs at that moment.

Military aircraft used it first. The F/A-18 Hornet, which entered service in 1983, was among the earliest production aircraft to replace many dedicated analogue gauges with cathode-ray tube displays that changed with the selected mode. Early CRTs were heavy and limited, but the principle worked.

Airliners followed. The Boeing 767 and 757, which entered service in 1982 and 1983, had an Electronic Flight Instrument System with CRT screens for attitude and navigation, while many round gauges stayed. The Boeing 777 (1995) went much further with six large LCD panels that replaced dozens of separate instruments and warning lights.

Small aircraft caught up in this decade. The Garmin G1000 began reaching customers in Diamond and Cessna single-engine aircraft in 2004 and brought a full glass cockpit, with a primary flight display and an MFD, to light aircraft at a price that flight schools and private owners can accept. Someone learning to fly in 2008 has a good chance of training behind screens rather than round gauges.

## What goes on the screen

On most aircraft the MFD's main job is navigation. It shows a moving map with the aircraft's position, the planned route, airports, terrain and airspace boundaries. A route stops being a list of headings and distances and becomes a picture the pilot can check at a glance.

Weather radar returns can be drawn on top of the same map, so the pilot sees where heavy precipitation lies relative to the route, not just that it exists somewhere ahead. Other pages show engine data, fuel, electrical and hydraulic status. One piece of hardware does the work of several panels, which saves space and weight.

## The cost of flexibility

Pages and menus have a price. A round gauge is always in the same place; information on a page has to be called up. If the pilot needs it during an engine failure at night, the number of button presses matters. Garmin, Honeywell and Rockwell Collins spend a lot of design effort on deciding what must always be visible, what can sit one level down, and what happens when a screen fails. Declutter modes strip the map back when workload is high, and reversionary modes put the essential flight data on whichever screen still works.

The A380's trackball adds a new question. Cursor control is natural on a desk. In turbulence, with a gloved or tired hand, it is less obvious that it will be faster than pressing a dedicated key. Airbus and its test pilots seem satisfied, and I would like to see what line pilots say after a year or two of daily use.

My own interest is the software side. An MFD is an embedded system where a menu design mistake is not an annoyance but a safety issue, and where the system has to keep working when parts of it fail. That combination of interface design and fault tolerance is rarer than it should be in the systems we build on the ground.

**Sources:** [Pilots give thumbs up to A380 flightdeck design (Flight International)](https://www.flightglobal.com/pilots-give-thumbs-up-to-a380-flightdeck-design/51849.article), [Airbus A380 cockpit explained (Key.Aero)](https://key.aero/article/airbus-a380-cockpit-explained), [Garmin Celebrates the Tenth Anniversary of G1000 (Garmin)](https://www.garmin.com/en-US/newsroom/press-release/aviation/2014-garmin-celebrates-the-tenth-anniversary-of-g1000/)
