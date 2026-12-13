# Stage 3 results: biased sticks, six a side, benchmark

GERM-DEV-0031. Run on 2026-12-13 with `stage3.py`, seed 52. Raw figures are in `results/stage3-sticks.json`, `stage3-six.json` and `stage3-bench.json`. The computer players are the app's: "normal" (one-move heuristic) and "hard" (one throw of look-ahead). Win rates from 2,000 games carry a 95% interval of about ±2.2 points.

Checks that the runs are sound:

- The 0.50 column of the sticks trial equals `results/stage2.json` figure for figure.
- The 7 a side Kendall and Germain rows and the 5 a side Jéquier row of the six a side trial equal stage 2 as well.
- The engine files the sweep locks were not edited; their hash is the stage 2 hash.

## 1. Biased sticks

Each stick shows its flat face with chance p; the throw is the number of flat faces, and none counts 5 (6 for Jéquier). Stage 2 assumed p = 0.50. The only stick model published for senet (Nogueira, Rodrigues and Trabucho) gives about 0.63 for a half cylinder. 0.37 is the same stick with the faces counted the other way round. Bell's rules use a die and serve as the control: they do not change.

| p | 1 | 2 | 3 | 4 | none (5 or 6) |
|---|---|---|---|---|---|
| 0.37 | 37.0% | 32.6% | 12.8% | 1.9% | 15.7% |
| 0.50 | 25.0% | 37.5% | 25.0% | 6.3% | 6.3% |
| 0.63 | 12.8% | 32.6% | 37.0% | 15.7% | 1.9% |
| 0.69 | 8.2% | 27.5% | 40.7% | 22.7% | 0.9% |

What holds at every value of p:

- Every rule set finishes every game.
- Seat balance stays within noise of 50% (Bell apart, which is unbalanced by design of its test).
- The order of the Germain Rules by skill is unchanged: Fate near 50%, then Contest, then Master.
- Looking one throw ahead pays about as much as before.

What moves between 0.50 and 0.63:

| Rule set | Throws per game | Decisions per throw | Normal beats random |
|---|---|---|---|
| Minimal | 165 to 153 | 54% to 51% | 66.7% to 61.1% |
| Kendall | 195 to 177 | 73% to 70% | 74.8% to 73.4% |
| Jéquier | 243 to 208 | 77% to 77% | 94.0% to 93.3% |
| Piccione | 175 to 179 | 62% to 47% | 83.2% to 81.2% |
| Germain: Fate | 317 to 340 | none | 51.2% to 49.8% |
| Germain: Contest | 208 to 203 | 67% to 63% | 95.2% to 91.3% |
| Germain: Master | 269 to 268 | 86% to 82% | 99.1% to 96.5% |
| Germain OK: Contest | 264 to 258 | 74% to 69% | 98.9% to 95.5% |
| Germain OK: Master | 390 to 398 | 91% to 89% | 100.0% to 99.6% |

- Piccione's rules are the most exposed. Pieces enter only on a 1, and a 1 falls from 25% to 12.8% of throws. At p = 0.69 its games run to 213 throws and only 29% of throws offer a choice.
- Kendall's and Jéquier's games get shorter, because 3 and 4 become the common throws.
- The skill measure of the Germain Contest rules drops by about 4 points at 0.63 and by 12 at 0.69. The cause was not isolated; the rarer 5 (the only exit from square 26 by one throw) is the likely one.
- With the faces counted the other way (0.37), no rule set breaks. Kendall's games lengthen to 208 throws.

Limits: the 0.63 figure comes from a static model, not from thrown sticks; no throwing data for Egyptian sticks was found. The players were told the true odds.

## 2. Six a side, alternating

The four rule sets that start with the pieces alternating, at 5, 6 and 7 a side. Six is the count on the alternating board in Khety's tomb at Beni Hasan.

| Rule set | Pieces | Finished | Throws | 99th pct | First thrower wins | Normal beats random | Hard beats normal |
|---|---|---|---|---|---|---|---|
| Kendall | 5 | 100% | 144 | 199 | 54.9% | 71.0% | 55.0% |
| Kendall | 6 | 100% | 170 | 221 | 52.3% | 73.0% | 55.2% |
| Kendall | 7 | 100% | 195 | 256 | 50.3% | 74.8% | 52.6% |
| Jéquier | 5 | 100% | 243 | 448 | 48.9% | 94.0% | 51.1% |
| Jéquier | 6 | 100% | 539 | 1,530 | 49.9% | 94.5% | 51.1% |
| Jéquier | 7 | 43.8% | 1,596 | 2,963 | 52.9% | 98.2% | 54.8% |
| Germain OK: Contest | 5 | 100% | 190 | 262 | 51.8% | 96.3% | 53.9% |
| Germain OK: Contest | 6 | 100% | 228 | 312 | 51.1% | 97.8% | 54.6% |
| Germain OK: Contest | 7 | 100% | 264 | 353 | 50.7% | 98.9% | 52.8% |
| Germain OK: Master | 5 | 100% | 258 | 378 | 50.8% | 99.4% | 67.8% |
| Germain OK: Master | 6 | 100% | 325 | 464 | 51.1% | 99.8% | 70.3% |
| Germain OK: Master | 7 | 100% | 390 | 550 | 49.7% | 100.0% | 71.3% |

- For Kendall and both Germain sets, six a side sits between five and seven on every measure. Each extra pair of pieces adds 25 to 65 throws. Nothing special happens at six.
- Jéquier's rules only work at five a side with these players. At six the mean game more than doubles and one game in a hundred passes 1,500 throws. At seven, 56% of games do not finish within the 3,000-throw limit.
- With Kendall at five a side the first thrower wins 54.9%, above the noise. The edge shrinks as pieces are added.
- One cell is outside the noise and unexplained: cones win 45.9% under Germain OK: Master at six a side. It is one of twelve cells and needs a second seed before it means anything.

## 3. Benchmark against an exact solution

An outside project (github.com/devinokeefe/senet, MIT licence, commit `a201e8d`) has solved Kendall's rules with five a side: 8.56 billion positions. Its database (34 GB) is not offered for download. Two small files from it are: 1,631 test decisions with the database's value of every legal move, and a network that plays within half a point of perfect. `stage3.py bench` reads both; neither is copied into this repository.

Its rule set differs from the app's Kendall set in four ways, all encoded for this trial: five a side, a piece on 28, 29 or 30 only bears off on exactly 3, 2 or 1, a throw with no move ends the turn even on a 1, 4 or 5, and white always throws first.

The encoding checks out:

- This engine gives the same number of legal moves as the database on all 1,631 decisions.
- This project's port of the network reproduces its published loss in all six categories, to the last printed digit.
- The network against itself here: 197.3 throws, 131.9 decisions and 3.5 forfeited throws per game. Published for perfect play: 198, 132 and 3.5.
- The network beats a random mover 80.6% ± 1.8 here. Published for perfect play: 81.4%.

How the app's players compare (1,000 pairs of games per match, each pair on the same throws with the colours swapped):

| Match | Result here | Nearest published figure |
|---|---|---|
| Network against normal | network wins 67.2% ± 2.0 | perfect beats its greedy heuristic 65.1% |
| Network against hard | network wins 64.8% ± 2.1 | perfect beats its one-throw look-ahead 61.0% |
| Hard against normal | hard wins 52.4% ± 2.2 | |

Loss of win chance per decision on the 1,631 test decisions:

| Kind of decision | Random | Normal | Hard | Network |
|---|---|---|---|---|
| All | 0.27% | 0.25% | 0.25% | 0.010% |
| Typical | 0.27% | 0.20% | 0.19% | 0.008% |
| Bearing off | 0.53% | 0.78% | 0.78% | 0.011% |
| Blockade | 0.20% | 0.17% | 0.17% | 0.008% |
| Into the water | 0.36% | 0.19% | 0.19% | 0.011% |
| Backward only | 0.19% | 0.10% | 0.11% | 0.008% |

What this shows:

- The app's normal player is about as strong as the outside project's greedy heuristic, and its hard player is somewhat weaker than that project's one-throw look-ahead. A near-perfect player beats either about two games in three.
- Looking one throw ahead adds little to the app's player under these rules.
- The app's player is worse than a random mover when bearing off under this rule set. Its scoring rewards moving on to squares 28 to 30, where a piece then waits for one exact throw.
- Game length depends on the player. The app's players finish in 152 throws; near-perfect play takes 197. Stage 2's "throws" figures are therefore lengths under weak play, and likely run short.
- Every skill figure in stages 1 and 2 is a lower bound, as the reports already say. This trial puts a size on the gap for one rule set.

Limits: the test decisions were chosen by kind from games of a perfect player, so they are not a sample of the positions the app's players reach. The network stands in for perfect play; the published gap between the two is 0.5 points. The earlier comparison "198 throws against our 195" set five a side under perfect play against seven a side under the app's player and should not be used.
