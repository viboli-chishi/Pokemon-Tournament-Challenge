# Cynthia's Gauntlet submission

## Files
- `team.json`: our team of six (39 of 40 points)
- `policy.py`: our battle policy
- `README.md`: this file

## Team (in order; Weavile leads)
| Pokemon | Moves |
|---|---|
| Weavile | Ice Punch, Night Slash, Poison Jab, Quick Attack |
| Shedinja | X-Scissor, Shadow Claw, Shadow Sneak, Aerial Ace |
| Chingling | Psychic, Shadow Ball, Signal Beam, Shock Wave |
| Grovyle | Energy Ball, Swift, X-Scissor, Brick Break |
| Heracross | Megahorn, Brick Break, Double-Edge, Earthquake |
| Typhlosion | Flamethrower, Focus Blast, Quick Attack, Earthquake |

## Strategy
We combined type coverage with three priority moves (two Quick Attacks and Shadow Sneak). We compared team and policy versions on the same sets of battle seeds.

## What the policy does
It estimates damage from its own built-in species, move and type tables, using the visible opponent and the moves it has revealed. It also guesses same-type threats when fewer than four moves are revealed.

- **Knockouts:** looks for a priority knockout first. Among other usable knockouts, it takes moves within 5 percentage points of the best accuracy, then prefers non-recoil moves and more remaining PP.
- **Enemy priority:** accounts for revealed enemy priority moves that could knock us out before we act.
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

We also used these seeds to compare versions, and these tests do not cover Cynthia's hidden teams.

## Who did what
- [Name 1]: [work done]
- [Name 2]: [work done]
- AI assistance (Claude): helped build and compare teams, wrote the policy code and this README draft, and ran the tests. [Edit to show which ideas and rules came from team members.]

## How to run
1. Open https://cynthias-gauntlet.onrender.com/
2. Build the team listed in `team.json`, keeping the same order.
3. Open Battle Policy, paste the contents of `policy.py`, click Check Policy, then Save & Apply.
4. Run battles against Cynthia.

## Data credit
Species, move and type tables come from PokeAPI-based data (BSD-3-Clause, Copyright (c) 2013-2023 Paul Hallett and PokeAPI contributors).
