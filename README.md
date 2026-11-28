# Cynthia's Gauntlet submission

## Files
- `team.json`: my team of six Pokémon (40 of 40 points)
- `policy.py`: my battle policy
- `README.md`: this file

## My team (in order; Weavile leads)
| Pokemon | Moves |
|---|---|
| Weavile | Ice Punch, Night Slash, Poison Jab, Quick Attack |
| Shedinja | X-Scissor, Shadow Claw, Shadow Sneak, Aerial Ace |
| Chinchou | Hydro Pump, Thunderbolt, Ice Beam, Signal Beam |
| Lombre | Hydro Pump, Energy Ball, Ice Beam, Strength |
| Heracross | Megahorn, Brick Break, Double-Edge, Earthquake |
| Garchomp | Earthquake, Dragon Claw, Stone Edge, Aqua Tail |

## Strategy
My team combines type coverage with two priority moves (Quick Attack and Shadow Sneak). I chose it by comparing team and policy versions on the same sets of battle seeds, with Claude running the tests. I replaced Typhlosion with Garchomp after stress tests showed a serious weakness against Fire teams. I then replaced Chingling with Chinchou and Grovyle with Lombre to add Water types. Weavile, Shedinja and Heracross are still weak to Fire.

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
| 0-999 | 837 / 1000 |
| 300000-300199 | 173 / 200 |
| 400000-400199 | 171 / 200 |
| 500000-500199 | 165 / 200 |

The three 200-seed sets were used while choosing this team. The 0-999 run was made after I picked it as the finalist, although earlier team versions had been tested on those seeds. All of these are against the same public team, and they do not cover Cynthia's hidden teams.

I also used custom enemy teams in a simplified simulator that Claude wrote. It is only an approximate stress test: it did not match the website's results closely, so its win rates are not reported as expected performance.

## Who did what
I entered this competition on my own.

- **My work:** I suggested team and move changes, including adding priority moves. I asked for a last-chance priority rule and later specified four policy rules: priority knockouts, safer knockout move choice, preserving useful Pokémon and handling lethal recoil. I also asked for tests against custom enemy teams, for changes to reduce the Fire weakness and for Water or Steel options. I decided what to test next.
- **AI assistance:** I used Claude to help build and compare teams, refine my policy code, write the simplified stress-test simulator, run the tests and draft this README. 

## How to run
1. Open https://cynthias-gauntlet.onrender.com/
2. Build the team listed in `team.json`, keeping the same order.
3. Open Battle Policy, paste the contents of `policy.py`, click Check Policy, then Save & Apply.
4. Run battles against Cynthia.

## Data credit
Species, move and type tables come from PokeAPI-based data (BSD-3-Clause, Copyright (c) 2013-2023 Paul Hallett and PokeAPI contributors).
