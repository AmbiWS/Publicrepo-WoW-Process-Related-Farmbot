# Process-Based Farming Bot — Private WoW Server

> ⚠️ **Educational / research project. Not intended for use.**
> This repository documents a personal reverse-engineering and Windows-internals
> project. Automation software of this kind violates the terms of service of
> essentially every online game, can get accounts permanently banned, and should
> not be run against any live service. The core logic is **not** published — what
> remains is a high-level write-up of the engineering involved.

## Overview

A farming bot for a private World of Warcraft server (name withheld), built around
a **process / memory-based** approach rather than screen- or pixel-reading. Instead
of watching rendered pixels, the bot works directly with the game client's process
memory.

Why the process-based approach:

- several clients can be driven in parallel;
- windows can be minimized / run in the background;
- it's faster and far more precise than pixel-based automation.

That precision comes at a cost — it's much harder to hide, which is where most of
the project actually lived.

## Where the real work was

The farming logic — the "what to do" layer — took under an hour. It's a fairly
plain state machine.

The hard and interesting part, and where **most of a week** went, was staying
invisible to the server's anti-cheat. That's a cat-and-mouse discipline of its own,
and the toughest engineering in the project by a wide margin. Even now this build
should be treated as **DETECTABLE** — reaching a genuinely *undetectable* state with
process-based software is extremely difficult and is really a craft in itself. That
was never the goal here; the goal was to understand how the pieces fit together.

## Techniques explored

At a high level, the injection / evasion research touched:

- Shellcode
- Thread Hijacking
- Manual Mapping
- A custom loader

*Implementation details are intentionally omitted.*

## What I took from it

- Hands-on Windows internals — process memory, threads, module loading
- Practical reverse engineering and debugging in an adversarial environment
- Patience with a moving target: the defender side never stands still

---

*Repository published with core code stripped. Shared as a portfolio artifact, not
as a working tool.*
