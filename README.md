# Cynthia's Gauntlet submission

## Files
- `team.json`: my team of six Pokémon (39 of 40 points)
- `policy.py`: my battle policy
- `README.md`: this file

## My team (in order; Weavile leads)
| Pokemon | Moves |
|---|---|
| Weavile | Ice Punch, Night Slash, Poison Jab, Quick Attack |
| Shedinja | X-Scissor, Shadow Claw, Shadow Sneak, Aerial Ace |
| Chingling | Psychic, Shadow Ball, Signal Beam, Shock Wave |
| Grovyle | Energy Ball, Swift, X-Scissor, Brick Break |
| Heracross | Megahorn, Brick Break, Double-Edge, Earthquake |
| Typhlosion | Flamethrower, Focus Blast, Quick Attack, Earthquake |

## Strategy
My team combines type coverage with three priority moves (two Quick Attacks and Shadow Sneak). I chose it by comparing team and policy versions on the same sets of battle seeds, with Claude running the tests.

## What my policy does
My policy estimates damage from its own built-in species, move and type tables, using the visible opponent and the moves it has revealed. It also guesses same-type threats when fewer than four moves are revealed.

- **Knockouts:** looks for a priority knockout first. Among other usable knockouts, it takes moves within 5 percentage points of the best accuracy, then prefers non-recoil moves and more remaining PP.
- **Enemy priority:** accounts for revealed enemy priority moves that could knock out my Pokémon before it acts.
- **Preserving Pokemon:** may switch out a fast Pokemon or priority user instead of losing it for under 20% damage, if a safer, better teammate is available.
- **Last-chance priority:** otherwise, uses a damaging priority move when about to faint before a normal move.
- **Lethal recoil:** avoids it if another move or an available teammate can damage the enemy.
- **Otherwise:** scores attacks by expected damage, and switches only if the current matchup looks losing and a teammate's looks clearly winning.
- **Forced switches:** picks the teammate with the best estimated matchup.

It does not read `battle_history`, seeds or unrevealed opponent information, and it has no imports.

## Test results
In-browser simulator engine, against Cynthia's public team, with this team and policy:

| Seeds | Wins |
|---|---|
| 300000-300199 | 156 / 200 |
| 400000-400199 | 143 / 200 |

I also used these seeds to compare versions, so they are not an independent check of my final choice. These tests do not cover Cynthia's hidden teams.

## Who did what
I entered this competition on my own.

- **My work:** I suggested team composition and move changes, including adding priority moves. I asked for a last-chance priority rule and later specified four policy rules: priority knockouts, safer knockout move choice, preserving useful Pokémon and handling lethal recoil. I decided what to test next.
- **AI assistance:** I used Claude to help build and compare teams, write the policy code, run the tests and draft this README. Claude also suggested extending the enemy priority check to more of the policy, and I asked it to test that change.

## How to run
1. Open https://cynthias-gauntlet.onrender.com/
2. Build the team listed in `team.json`, keeping the same order.
3. Open Battle Policy, paste the contents of `policy.py`, click Check Policy, then Save & Apply.
4. Run battles against Cynthia.

## Data credit
Species, move and type tables come from PokeAPI-based data (BSD-3-Clause, Copyright (c) 2013-2023 Paul Hallett and PokeAPI contributors).
