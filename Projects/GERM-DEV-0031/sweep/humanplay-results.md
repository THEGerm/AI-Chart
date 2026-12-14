# Agent play sessions

Two rounds: nine games on 2026-12-13 (round 1, below) and eighteen more the same day after the rule texts were reworded (round 2, at the end).

## Round 1

GERM-DEV-0031. Run 2026-12-13 with `sweep/humanplay.py`. Logs: `sweep/results/humanplay/<rule set>.jsonl`.

### Method

Nine AI agents (Claude Opus 5.5), one per rule set, each played one complete game against the app's hard computer player. Germain: Fate was left out because it has no choices. Each agent saw only the rules text, the board and its legal options, chose every move itself with a short reason, and was told not to read code or write any. Seats alternate across the nine games and each game has a fixed seed (101 to 109). For every decision the log also holds what the app's normal and hard players would have played; the agents never saw that.

These are simulated players, not people, and one game per rule set says nothing reliable about win rates. The value is in the move-by-move record and the reports.

### Results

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

### What the agents found

- **Blocking a square the opponent must use.** A piece on square 1 shuts out entry under Piccione (the computer lost 22 of its 59 throws). Low squares block entry under Minimal. A pair on 25 and 26 stops anything reaching 26 under both Contest versions. The app's players never did any of these on purpose.
- **Hits past 15 are cheap in the Germain Rules.** A struck piece past 15 falls back only to 15, so chasing a leader costs it a few squares. All four Germain agents built their plans on it, and two said it stretches the ending.
- **A piece exactly on 15 is not past it** and leaves the board when struck. Two agents lost pieces this way and a third noted it as easy to miss.
- **Entry churn in the Master versions.** With no protection, pieces on squares 1 to 5 are struck and re-entered repeatedly with no progress.
- **Length.** Seven of nine games were rated 2 of 5 on length. No Germain game was rated higher.
- **Bell** is decided in the opening: from the alternating start almost every throw of 1 removes a piece, and cones throw first.
- **Kendall**: chained extra throws swing a turn (nine throws in one early turn), and a swap costs too little to feel decisive.
- **Jéquier**: walls of three or four pieces jam the opponent; the same strike can cost nothing early and a full lap late.

### Rule text problems reported

- "A piece leaves from 26 on a 5" reads as if a piece can only move off 26 with a 5. Pieces may also move from 26 to 28, 29 or 30 (and to 27). Reported by five agents.
- No rule set says a piece cannot land on its own side's piece, or that an occupied entry square blocks entry.
- "A lone piece can always be struck" (Master) suggests neighbours protect each other. They do not.
- Kendall: a protected pair also stops a landing, which can force a backward move. Not stated.
- Jéquier: bearing off needs no exact throw; backward moves can strike; the water counts as a forward move. Not stated.
- Bell: a piece on 26 needs a 5, which the die cannot give, so it cannot bear off from 26.

### Limits

- One game per rule set, one agent model, one opponent level.
- The agents' reports are their own accounts and were not checked move by move against the logs, except for results and counts.
- During these games the harness printed "your piece" for a computer piece falling in the water. The wording is fixed; play was not affected.

## Round 2

### Method

Eighteen more agents (Claude Opus 5.5), two per rule set, one in each seat, seeds 201 to 218, against the same hard player. The method is round 1's, with two changes: the agents read the reworded rule texts (the fixes listed under round 1), and the report form was fixed in advance (result, enjoyment, length, plan, decisions, complaints, rule text, opponent). Logs: `sweep/results/humanplay/round2/<rule set>-a.jsonl` and `-b.jsonl`.

### Results

| Rule set | Game | Agent seat | Winner | Throws | Pieces off (agent, computer) | Agent decisions | Same as normal | Same as hard | Enjoyment | Length |
|---|---|---|---|---|---|---|---|---|---|---|
| Germain: Old Kingdom Master | a | spools | computer | 397 | 6, 7 | 171 | 73% | 72% | 3 | 2 |
| Germain: Old Kingdom Master | b | cones | computer | 264 | 6, 7 | 113 | 72% | 70% | 3 | 2 |
| Germain: Old Kingdom Contest | a | cones | computer | 248 | 6, 7 | 90 | 68% | 73% | 3 | 2 |
| Germain: Old Kingdom Contest | b | spools | agent | 240 | 7, 5 | 109 | 70% | 66% | 4 | 2 |
| Germain: Master | a | spools | computer | 231 | 3, 5 | 107 | 84% | 76% | 3 | 2 |
| Germain: Master | b | cones | agent | 221 | 5, 4 | 88 | 76% | 76% | 3 | 2 |
| Germain: Contest | a | cones | agent | 151 | 5, 3 | 65 | 78% | 78% | 3 | 2 |
| Germain: Contest | b | spools | computer | 215 | 4, 5 | 67 | 60% | 75% | 4 | 2 |
| Kendall 1978 | a | spools | computer | 192 | 6, 7 | 67 | 76% | 72% | 3 | 2 |
| Kendall 1978 | b | cones | computer | 214 | 5, 7 | 79 | 63% | 65% | 3 | 2 |
| Jéquier | a | cones | agent | 286 | 5, 4 | 116 | 66% | 66% | 3 | 2 |
| Jéquier | b | spools | agent | 217 | 5, 4 | 68 | 75% | 72% | 3 | 2 |
| Piccione | a | spools | agent | 144 | 5, 1 | 54 | 39% | 72% | 3 | 2 |
| Piccione | b | cones | agent | 156 | 5, 2 | 51 | 29% | 39% | 3 | 2 |
| Bell 1960 | a | cones | agent | 26 | 0, 1 | 13 | 62% | 77% | 2 | too short |
| Bell 1960 | b | spools | agent | 42 | 0, 0 | 21 | 67% | 86% | 3 | 4 |
| Minimal | a | spools | computer | 163 | 4, 5 | 45 | 49% | 49% | 3 | 2 |
| Minimal | b | cones | agent | 143 | 5, 4 | 50 | 46% | 44% | 3 | 2 |

Bell is decided on pieces kept: the agents won 6 to 1 and 3 to 0. Agents won 10 of the 18 games.

### Both rounds together

| Rule set | Agent wins | Enjoyment | Length |
|---|---|---|---|
| Germain: Old Kingdom Master | 1 of 3 | 3, 3, 3 | 2, 2, 2 |
| Germain: Old Kingdom Contest | 1 of 3 | 3, 3, 4 | 2, 2, 2 |
| Germain: Master | 1 of 3 | 2, 3, 3 | 2, 2, 2 |
| Germain: Contest | 2 of 3 | 4, 3, 4 | 2, 2, 2 |
| Kendall 1978 | 0 of 3 | 3, 3, 3 | 3, 2, 2 |
| Jéquier | 3 of 3 | 3, 3, 3 | 2, 2, 2 |
| Piccione | 3 of 3 | 3, 3, 3 | 3, 2, 2 |
| Bell 1960 | 2 of 3 | 2, 2, 3 | 2, too short, 4 |
| Minimal | 1 of 3 | 3, 3, 3 | 2, 2, 2 |

Agents won 14 of 27. Three games a rule set is still too few for a win rate; the intervals are tens of points wide.

### What round 2 adds

- **Length is the constant complaint.** 23 of 27 games were rated 2 of 5 on length, and all twelve Germain games. The agents point at the same place: the ending. Once one side is down to its last piece, most throws are forced or lost while it waits for an exact landing on 26 or an exact throw off. Reports put that stretch at 15 to 40 throws.
- **Blocking a must-use square is confirmed.** Both Piccione agents found the square 1 lockout unprompted and won 5 to 1 and 5 to 2; with round 1 that is three wins in three. Entry walls on squares 1 to 5 decided or shaped both Contest, both Old Kingdom Contest and both Minimal games. A piece on 26 holds back everything behind it under Minimal. The hard player never built any of these on purpose, and several agents said so.
- **Cheap hits past 15, again.** Six of the eight Germain agents said a strike on squares 16 to 20 is nearly worthless and a strike on 22 to 26 is the one that counts. Two said so of Kendall's swap as well.
- **Entry churn in the Master versions, again.** All four Master agents reported the strike and re-enter exchange on squares 1 to 5; the longest game (397 throws) had six of the agent's seven pieces waiting to enter at one point.
- **Contest is still the better liked.** Enjoyment across both rounds: Contest 4, 3, 4 and Old Kingdom Contest 3, 3, 4, against Master 2, 3, 3 and Old Kingdom Master 3, 3, 3.
- **Bell** ended both times before either side bore off in earnest: it plays as a capture fight, not a race.
- **The rewording worked for the points it covered.** No round 2 agent misread how a piece leaves 26, whether it may land on its own piece, or whether neighbours protect in Master.

### Rule text problems reported in round 2

All were fixed in the rule tables after the round:

- "Square 15 is often marked, and 30 from Dynasty 19" read as a rule with no effect (eleven agents). It is now a note.
- "Every piece must stop on 26" did not say that a throw carrying a piece past 26 cannot be used, or that a piece on 26 can still be struck (nine agents).
- Nothing said that a throw must be played when its only move is a bad one, such as a step onto the water, or that an unusable throw is lost (seven agents).
- "Two pieces side by side cannot be struck" did not say the two must be of one side, that the enemy cannot land on them, or that it may jump them (six agents, two of them on Kendall's pairs).
- Master's entry rule spoke of "an enemy piece that cannot be struck", which that version does not have.
- Kendall: the water's fallback square, strikes on 28 to 30, and who chooses the backward move.
- Jéquier and Bell: a safe square held by the enemy also blocks a landing.
- Bell: the die against the common "four throwsticks" row, which side starts on square 1, and the wording of the win count.
- Piccione: which exact throw bears off from each square, and that a piece on square 1 blocks entry.

### Limits

- Simulated players of one model, three games a rule set, one opponent level. The ratings are the agents' own.
- The agents' accounts were checked against the logs for results and counts only.
- The round 2 agents read rule texts that differ from round 1's, so the two rounds are not the same test.

