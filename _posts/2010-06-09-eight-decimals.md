---
title: "Eight Decimals"
excerpt: "I once published a formula for the speed of sound with eight digits after the decimal point. It looked very precise, and it was wrong by one percent."
date: 2010-06-09
permalink: /posts/2010/06/eight-decimals/
tags:
  - science
  - programming
  - software
---

Sound does not have one speed. In air it depends mostly on the temperature, and the rule is short:

```
v = 20.05 * sqrt(t + 273.15)
```

Here `t` is the temperature in degrees Celsius, and `v` is in meters per second. The number 273.15 turns Celsius into kelvin, because what matters is the distance from absolute zero.

| Temperature | Speed of sound |
|---|---|
| -20 °C | 319 m/s |
| 0 °C | 331 m/s |
| 20 °C | 343 m/s |
| 40 °C | 355 m/s |

## Where 20.05 comes from

Sound travels because molecules push their neighbors. In warm air they move faster, so the push arrives sooner. For an ideal gas the speed is

```
v = sqrt(gamma * R * T / M)
```

`gamma` is 1.4 for air, `R` is the gas constant, 8.314, `T` is the temperature in kelvin, and `M` is the mass of one mole of air, 0.02896 kg. Everything except `T` stays the same, so you can calculate it once and keep it. The square root of 1.4 × 8.314 / 0.02896 is 20.05.

Pressure is not in the formula, and this surprises many people. If you press air together, it becomes stiffer and heavier at the same time, and the two effects cancel out. Sound is slower at the height where airplanes fly because it is cold up there. Thin air is not the reason. Moist air is slightly faster than dry air, since a water molecule is lighter than the molecules it replaces, but the difference is small.

The practical version is the one for thunderstorms. Sound needs about three seconds for a kilometer. Count the seconds between the lightning and the thunder, and divide by three.

## Afterwards

I wrote about this on a dictionary website in June 2010, and I gave the formula like this:

```
v = 19.87406454 * sqrt(t + 273.15)
```

It looks much more serious than the one above. It has eight digits after the point. But at 20 degrees it gives 340.3 m/s, and the right value is 343.2. It is almost one percent too slow at every temperature.

I no longer know where I took it from. One percent will not hurt anybody who is counting seconds in a storm. It matters if you measure distance with sound, as parking sensors do, because then every meter is wrong by almost a centimeter.

What bothers me is why I believed it. I believed it because of the decimals. Nobody writes 19.87406454 unless he has measured something very carefully, I thought, and so I copied it very carefully too. But the number of digits shows only how far somebody carried the division. It says nothing about whether he began with the right numbers. The real constant depends on the exact mixture of the air, and after the third or fourth digit there is nothing left to know.

A check would have taken one minute. Put in zero degrees, and compare the result with the 331 m/s that is in every physics book. Mine gives 328.5.

Since then I trust 20.05 more than 19.87406454, and I am a little suspicious of anyone who offers me eight decimals without being asked.
