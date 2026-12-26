---
title: 'Father Son Game Dev'
excerpt: "Lessons from making games with my son: start tiny, pick tools like Scratch, Pygame or Godot, share the work, and let mistakes become play."
date: 2025-01-14
permalink: /posts/2025/01/father-son-game-dev/
tags:
  - gaming
  - programming
  - education
---

Sooner or later a child who plays games asks how they are made. I have been answering that question with my son by making small games together, and these are the notes I would give another parent who wants to try. They are about choosing the first project, choosing tools, sharing the work, and what to do when the program misbehaves.

## Start smaller than you think

The first project should be very small. Not "small for a game", but actually small: a ball that bounces off the edges of the screen, a character that moves left and right, a counter that goes up each time you click, a number-guessing game in ten lines of code.

This is not because children cannot handle complexity. It is because finishing matters a great deal at the beginning. A project that reaches "it works" in one afternoon teaches something a three-month project cannot: the feeling of closing the loop between an idea and a result. That feeling is what makes someone want to do it again.

A good sequence is to add one idea at a time. The bouncing ball introduces position and speed. Adding a paddle introduces keyboard input. Making the ball bounce off the paddle introduces collision. Counting misses introduces a score and a game-over condition. After four small steps you have something close to [Pong](/game/pong/), and each step was finished on its own. [Tic-Tac-Toe](/game/tic-tac-toe/) is another good target of the same size.

## Tools that work for this

The choice of beginner tools is much better than it was ten years ago, and the three I would consider are all free.

**Scratch** (scratch.mit.edu) is the place to start for younger children, roughly ages 7 to 10. Programs are built from visual blocks, so sequences, loops, conditions and events appear without the syntax errors that frustrate beginners. It runs in the browser, the feedback is immediate, and the projects feel like building with pieces.

**Pygame** is a natural next step once a child can read and type text code, from around 10 to 12. Python reads almost like English, the library is simple for 2D games, and every concept has a visible effect. The whole bouncing ball fits on one screen:

```python
import pygame

pygame.init()
screen = pygame.display.set_mode((640, 480))
clock = pygame.time.Clock()
x, y, dx, dy = 320, 240, 4, 3

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    x, y = x + dx, y + dy
    if x < 10 or x > 630:
        dx = -dx
    if y < 10 or y > 470:
        dy = -dy
    screen.fill("black")
    pygame.draw.circle(screen, "orange", (x, y), 10)
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
```

Change `dx` to 12 and the ball races; delete the two lines that check `y` and it disappears through the floor. Small experiments like these teach more than an explanation of variables.

**Godot** is for children who want more: a full open-source game engine with its own Python-like language, GDScript. The current version, 4.3, came out last August and handles both 2D and 3D. It is not a simplified toy. The learning curve is steeper, and I would only move to it after a few finished Pygame projects, when the child starts asking for menus, levels and animations that are tedious to write by hand.

## How to divide the work

A child can contribute meaningfully long before they can program. They can design the rules, decide what the character looks like and what happens when you win or lose, draw sprites in a simple image editor, name things and write the dialogue. They can test the game and say what feels wrong or boring.

This is not a consolation prize. Most of what makes a game interesting is decided at the design level. A child who decides that losing a life should play a funny sound rather than a scary one is making a real design choice, and that choice changes what gets built.

At first the parent does most of the technical work. Over time this shifts. A line of code becomes familiar, the child starts suggesting changes, tries something, breaks it and fixes it. At some point they start writing code before asking for help, and that moment is worth watching for.

## Why mistakes feel different here

Programming mistakes in games are visible and often funny. The character flies off the screen, the score counts backwards, the enemy walks into a wall. In a school exercise a wrong answer is simply marked wrong; in a game, a wrong value makes something absurd happen, and absurd is usually amusing rather than discouraging. "Why is it doing that?" becomes a curious question instead of a stressed one, and the child has a reason to care about the answer, because the game is theirs.

## A few practical rules

Keep sessions short. Forty-five minutes that end with something working are better than three hours that end in frustration, so stop at a point where the game runs, even if a feature is half done.

Let the child hold the keyboard as early as possible, even if typing is slow. Reading code aloud and letting them type it is slower for the parent and much better for the child.

Save every version that works, in a new file or with a simple version control tool. When an experiment breaks everything, going back to yesterday's game in ten seconds turns a disaster into a small detour.

Placeholder graphics are fine. A red square can be the hero for weeks. If the child wants to draw, drawing is a separate and equally good activity, but the game should not wait for it.

## What stays

The finished game is usually modest: one screen, one level, rough edges. That is enough. The useful part is the cycle of having an idea, building it, watching it fail and fixing it, and that cycle does not depend on Pygame or Godot. Tools will change long before the habit stops being useful.
