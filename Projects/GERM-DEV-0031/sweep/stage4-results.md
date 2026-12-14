# Stage 4 results: six a side reseed, rule variants, a rollout player

GERM-DEV-0031. Run on 2026-12-13 and 2026-12-14 with `stage4.py`, seed 52 unless stated. Raw figures are in `results/stage4-six2.json`, `stage4-variants.json` and `stage4-expert.json`. The computer players are the app's "normal" (one-move heuristic) and "hard" (one throw of look-ahead), plus the rollout player described in section 3. Win rates from 2,000 games carry a 95% interval of about ±2.2 points.

The trials answer three questions left by stage 3 and by the agent play sessions (`humanplay-results.md`): is the odd six a side result real, would a rule change shorten the Germain Rules, and can a stronger computer player be had cheaply.

The engine files the sweep locks were not edited. Variants are rule-set fields the engine already has, laid over the app's rule sets. Nothing here changes the rule sets in the app.

## 1. Six a side, more seeds

Stage 3 found cones winning 45.9% under Germain: Old Kingdom Master at six a side (seed 52). Five more seeds, 2,000 games each:

| Seed | 52 | 53 | 54 | 55 | 56 | 57 |
|---|---|---|---|---|---|---|
| Cones win | 45.9% | 46.6% | 49.9% | 49.4% | 50.4% | 50.0% |

All six pooled: 48.7% ± 0.9. The five new seeds alone: about 49.3% ± 1.0. Seed 52 was the seed that raised the question, so it should not count towards the answer. Reading: at most about a one-point edge for the second seat, not the four points stage 3 showed.

## 2. Rule variants for the Germain Rules

The agents rated all twelve Germain games 2 out of 5 for length and named three causes: pieces struck and re-entered over and over on squares 1 to 5 (Master versions), cheap strikes near the end, and a dead ending while the last pieces wait for an exact throw. Each cause has a one-rule remedy, and a fourth (no forced stop on 26) was added after the first pass. Each cell is 2,000 games per test.

Columns: mean throws per game (normal against normal); 99th percentile; strikes per game; share of throws with a real choice; normal's win rate over a random mover; hard's win rate over normal.


### Germain: Contest

| Variant | Throws | 99th pct | Strikes | Choice | Normal v random | Hard v normal |
|---|---|---|---|---|---|---|
| As in the app | 208 | 282 | 19 | 67% | 95.2% | 54.6% |
| No strikes on squares 1 to 5 | 206 (-1%) | 285 | 16 | 68% | 95.3% | 52.0% |
| No strikes on 26, 28, 29, 30 | 200 (-4%) | 263 | 17 | 66% | 93.7% | 55.7% |
| Bear off without an exact throw | 199 (-4%) | 267 | 18 | 68% | 96.3% | 54.0% |
| No forced stop on 26 | 190 (-8%) | 260 | 16 | 71% | 98.8% | 54.2% |
| Safe end + loose bearing off | 196 (-6%) | 263 | 17 | 67% | 94.5% | 53.5% |
| Safe entry + loose bearing off | 196 (-6%) | 263 | 14 | 69% | 97.4% | 51.9% |
| No stop on 26 + loose bearing off | 180 (-14%) | 239 | 14 | 72% | 99.1% | 53.3% |
| Safe entry + safe end + loose bearing off | 193 (-7%) | 255 | 13 | 68% | 94.8% | 52.5% |
| No stop on 26 + safe entry + loose bearing off | 176 (-15%) | 231 | 10 | 74% | 98.8% | 51.5% |

### Germain: Master

| Variant | Throws | 99th pct | Strikes | Choice | Normal v random | Hard v normal |
|---|---|---|---|---|---|---|
| As in the app | 269 | 392 | 70 | 86% | 99.1% | 66.8% |
| No strikes on squares 1 to 5 | 201 (-25%) | 292 | 18 | 73% | 98.5% | 54.5% |
| No strikes on 26, 28, 29, 30 | 334 (+24%) | 569 | 90 | 85% | 98.5% | 63.5% |
| Bear off without an exact throw | 255 (-5%) | 369 | 67 | 87% | 99.2% | 69.5% |
| No forced stop on 26 | 250 (-7%) | 365 | 66 | 87% | 99.4% | 67.7% |
| Safe end + loose bearing off | 329 (+23%) | 559 | 89 | 86% | 98.6% | 63.4% |
| Safe entry + loose bearing off | 187 (-30%) | 255 | 15 | 73% | 98.8% | 55.4% |
| No stop on 26 + loose bearing off | 236 (-12%) | 341 | 63 | 89% | 99.4% | 69.5% |
| Safe entry + safe end + loose bearing off | 205 (-24%) | 310 | 19 | 74% | 98.4% | 54.9% |
| No stop on 26 + safe entry + loose bearing off | 172 (-36%) | 232 | 11 | 73% | 99.5% | 53.5% |

### Germain: Old Kingdom Contest

| Variant | Throws | 99th pct | Strikes | Choice | Normal v random | Hard v normal |
|---|---|---|---|---|---|---|
| As in the app | 264 | 353 | 31 | 74% | 98.9% | 52.8% |
| No strikes on squares 1 to 5 | 261 (-1%) | 353 | 27 | 73% | 98.5% | 53.5% |
| No strikes on 26, 28, 29, 30 | 246 (-7%) | 324 | 26 | 73% | 97.7% | 54.4% |
| Bear off without an exact throw | 249 (-5%) | 337 | 28 | 75% | 99.2% | 51.6% |
| No forced stop on 26 | 234 (-11%) | 316 | 25 | 79% | 99.9% | 55.4% |
| Safe end + loose bearing off | 242 (-8%) | 318 | 26 | 74% | 97.9% | 53.3% |
| Safe entry + loose bearing off | 247 (-6%) | 331 | 25 | 74% | 98.7% | 52.6% |
| No stop on 26 + loose bearing off | 219 (-17%) | 289 | 22 | 80% | 99.9% | 54.6% |
| Safe entry + safe end + loose bearing off | 239 (-9%) | 309 | 22 | 73% | 97.9% | 55.4% |
| No stop on 26 + safe entry + loose bearing off | 218 (-17%) | 290 | 19 | 80% | 99.9% | 52.8% |

### Germain: Old Kingdom Master

| Variant | Throws | 99th pct | Strikes | Choice | Normal v random | Hard v normal |
|---|---|---|---|---|---|---|
| As in the app | 390 | 550 | 123 | 91% | 100.0% | 71.3% |
| No strikes on squares 1 to 5 | 276 (-29%) | 381 | 38 | 81% | 100.0% | 55.9% |
| No strikes on 26, 28, 29, 30 | 523 (+34%) | 857 | 171 | 90% | 99.9% | 65.2% |
| Bear off without an exact throw | 368 (-6%) | 521 | 117 | 92% | 100.0% | 75.2% |
| No forced stop on 26 | 358 (-8%) | 503 | 113 | 92% | 100.0% | 72.0% |
| Safe end + loose bearing off | 521 (+34%) | 844 | 171 | 91% | 100.0% | 67.2% |
| Safe entry + loose bearing off | 256 (-34%) | 357 | 33 | 81% | 100.0% | 58.6% |
| No stop on 26 + loose bearing off | 335 (-14%) | 465 | 107 | 93% | 100.0% | 73.1% |
| Safe entry + safe end + loose bearing off | 293 (-25%) | 438 | 43 | 81% | 99.8% | 57.5% |
| No stop on 26 + safe entry + loose bearing off | 231 (-41%) | 311 | 26 | 81% | 100.0% | 58.1% |

Every game in every cell finished. Cones won between 47.1% and 51.9% across the 40 cells; eight of the nine cells below 48.5% are in Old Kingdom Master, which fits a small second-seat edge there, as in section 1.

### What the variants show

- **Entry churn is most of the Master versions' length.** Making squares 1 to 5 safe cuts Master from 269 to 201 throws and Old Kingdom Master from 390 to 276, and strikes per game fall from 70 to 18 and from 123 to 38.
- **It is also most of their measured skill.** With safe entry squares, hard's edge over normal falls from 66.8% to 54.5% (Master) and from 71.3% to 55.9% (Old Kingdom Master), which is where Contest already stands. The stage 2 finding that Master is "the skill version" rests largely on striking pieces as they enter.
- **Safe squares at the end make the Master versions longer**, by 24% and 34%. Pieces that cannot be struck sit on the last squares waiting for their throw while the fight behind them goes on. Not recommended.
- **Contest barely reacts to safe squares**, because its pairs already protect most pieces. What shortens it is the ending: no forced stop on 26 (-9% and -11%), bearing off without an exact throw (-4% and -6%), and the two together (-13% and -17%), with no loss of skill on either test.
- **Nothing here halves the game.** The best combination takes Contest from 208 to 176 throws and Old Kingdom Contest from 264 to 218. Game length is mostly set by the number of pieces and the size of the throws.

### Recommendation (a design decision for the author; not applied)

1. **Lead with Contest.** The agents preferred it (enjoyment 4, 3, 4 against 2, 3, 3 for Master), it is 60 to 125 throws shorter, and the extra skill measured in Master is mostly entry churn.
2. **Let pieces bear off on any throw large enough.** It is the smallest change, costs nothing on any measure, and removes the lost throws at the very end.
3. **Decide separately on the stop at 26.** Dropping it is the larger saving, but the stop is the best-attested special square on the board, so removing it trades evidence for pace. A middle course is to keep the stop and adopt only point 2.
4. **If Master is kept, make squares 1 to 5 safe in it**, and say that it then plays close to Contest.
5. **Do not make the last squares safe.**

These figures come from the app's computer players, which never block on purpose (see `humanplay-results.md`), so they understate what a blocking player does to length under every variant.

## 3. A rollout player

Stage 3 showed the app's players are about greedy-level. Stage 4 tried a third player, "expert": for each legal move it plays 24 continuations of 40 throws with the normal player on both sides (the same throws for every move) and takes the move with the best average. Each match is pairs of games on the same throws with the players swapped; 95% intervals are about ±4.9 points for 400 games.

| Rule set | Expert v hard | Throws, hard v hard | Throws, expert v expert |
|---|---|---|---|
| Minimal | 51.0% ± 4.9 | 169 | 160 |
| Kendall | 53.5% ± 4.9 | 204 | 225 |
| Jéquier | 58.8% ± 4.8 | 245 | 314 |
| Bell | 43.5% ± 4.9 | 45 | 53 |
| Piccione | 53.5% ± 4.9 | 182 | 176 |
| Germain: Contest | 42.0% ± 4.8 | 210 | 249 |
| Germain: Master | 27.0% ± 4.4 | 213 | 210 |
| Germain: Old Kingdom Contest | 38.0% ± 4.8 | 266 | 311 |
| Germain: Old Kingdom Master | 24.0% ± 4.2 | 300 | 304 |

Under the outside solver's rules (five-piece Kendall, see `stage3-results.md`): the network beat expert 66.0% ± 4.6, and expert won 48.5% ± 4.9 against hard.

- **The rollout player is not stronger.** It is level with hard on Minimal, Kendall, Piccione and the benchmark rules, somewhat better on Jéquier, and clearly worse on Bell and on all four Germain sets (24% to 42%).
- **Why, as far as these figures show:** its continuations are played by the normal player, so it values a position by how normal would handle it, and 40 throws is a small part of a 200 to 300 throw game. Where strikes are frequent and cheap (Master), that estimate is noise next to hard's direct look at the next throw. This is an inference, not something the trial isolates.
- **Consequence.** The app's hard player stays the strongest player we have, and the stage 3 caveat stands: skill figures are lower bounds. A player that is really stronger needs either a trained value function per rule set or an exact solution, which is a larger piece of work than this trial.
- **Game length did not move much with the player** in these matches, apart from Jéquier (245 to 314) and the Contest versions (about +40).

## Limits

- One seed for the variants and the rollout matches. Differences of two or three points between variants are within the interval.
- The variants were tested on the four two-player Germain sets only.
- The rollout settings (24 continuations, 40 throws) were fixed before the run and not tuned.
