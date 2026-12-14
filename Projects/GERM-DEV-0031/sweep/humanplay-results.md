# Agent play sessions, round 1

GERM-DEV-0031. Run 2026-12-13 with `sweep/humanplay.py`. Logs: `sweep/results/humanplay/<rule set>.jsonl`.

## Method

Nine AI agents (Claude Opus 5.5), one per rule set, each played one complete game against the app's hard computer player. Germain: Fate was left out because it has no choices. Each agent saw only the rules text, the board and its legal options, chose every move itself with a short reason, and was told not to read code or write any. Seats alternate across the nine games and each game has a fixed seed (101 to 109). For every decision the log also holds what the app's normal and hard players would have played; the agents never saw that.

These are simulated players, not people, and one game per rule set says nothing reliable about win rates. The value is in the move-by-move record and the reports.

## Results

| Rule set | Agent seat | Winner | Throws | Pieces off (agent, computer) | Agent decisions | Same as normal | Same as hard | Enjoyment | Length |
|---|---|---|---|---|---|---|---|---|---|
| Germain: Old Kingdom Master | cones | agent | 289 | 7, 5 | 133 | 68% | 66% | 3 | 2 |
| Germain: Old Kingdom Contest | spools | computer | 249 | 4, 7 | 107 | 69% | 72% | 3 | 2 |
| Germain: Master | cones | computer | 186 | 2, 5 | 86 | 69% | 64% | 2 | 2 |
| Germain: Contest | spools | agent | 212 | 5, 4 | 67 | 73% | 66% | 4 | 2 |
| Kendall 1978 | cones | computer | 182 | 6, 7 | 76 | 63% | 66% | 3 | 3 |
| Jéquier | spools | agent | 316 | 5, 2 | 135 | 76% | 78% | 3 | 2 |
| Piccione | cones | agent | 127 | 5, 1 | 47 | 47% | 53% | 3 | 3 |
| Bell 1960 | spools | computer | 42 | 2, 1 | 14 | 71% | 71% | 2 | 2 |
| Minimal | cones | computer | 172 | 4, 5 | 43 | 33% | 33% | 3 | 2 |

Enjoyment and length are the agents' own ratings from 1 to 5. Bell is decided on pieces kept, not pieces off: the computer won 6 to 2. Agents won 4 games and the computer 5.

## What the agents found

- **Blocking a square the opponent must use.** A piece on square 1 shuts out entry under Piccione (the computer lost 22 of its 59 throws). Low squares block entry under Minimal. A pair on 25 and 26 stops anything reaching 26 under both Contest versions. The app's players never did any of these on purpose.
- **Hits past 15 are cheap in the Germain Rules.** A struck piece past 15 falls back only to 15, so chasing a leader costs it a few squares. All four Germain agents built their plans on it, and two said it stretches the ending.
- **A piece exactly on 15 is not past it** and leaves the board when struck. Two agents lost pieces this way and a third noted it as easy to miss.
- **Entry churn in the Master versions.** With no protection, pieces on squares 1 to 5 are struck and re-entered repeatedly with no progress.
- **Length.** Seven of nine games were rated 2 of 5 on length. No Germain game was rated higher.
- **Bell** is decided in the opening: from the alternating start almost every throw of 1 removes a piece, and cones throw first.
- **Kendall**: chained extra throws swing a turn (nine throws in one early turn), and a swap costs too little to feel decisive.
- **Jéquier**: walls of three or four pieces jam the opponent; the same strike can cost nothing early and a full lap late.

## Rule text problems reported

- "A piece leaves from 26 on a 5" reads as if a piece can only move off 26 with a 5. Pieces may also move from 26 to 28, 29 or 30 (and to 27). Reported by five agents.
- No rule set says a piece cannot land on its own side's piece, or that an occupied entry square blocks entry.
- "A lone piece can always be struck" (Master) suggests neighbours protect each other. They do not.
- Kendall: a protected pair also stops a landing, which can force a backward move. Not stated.
- Jéquier: bearing off needs no exact throw; backward moves can strike; the water counts as a forward move. Not stated.
- Bell: a piece on 26 needs a 5, which the die cannot give, so it cannot bear off from 26.

## Limits

- One game per rule set, one agent model, one opponent level.
- The agents' reports are their own accounts and were not checked move by move against the logs, except for results and counts.
- During these games the harness printed "your piece" for a computer piece falling in the water. The wording is fixed; play was not affected.
