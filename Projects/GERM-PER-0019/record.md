# GERM-PER-0019: project record

What each working session on the bread console decided, calculated and left open, and why. Read it first in any session on the project.

## Sessions

| Session | Dates | Topics | Germ's hours (est.) | AI cost (USD, list) |
|---------|-------|--------|---------------------|---------------------|
| [session_01K9tQDQ2Qb6KSRmieeLqLeM](https://claude.ai/code/session_01K9tQDQ2Qb6KSRmieeLqLeM) | 2026-12-08 to 2026-12-10 | Honey in the console; olive oil as hydration (research, study design, data sheet) | 1.0 (19:31 to 20:32 UTC, one block, no off-line work) | 6.05 |

## Topic: honey in the bread console

**Status on 2026-12-10:** done, on main. **Files:** [`bread_calculator.html`](bread_calculator.html)

### Rulings by Germ

| Date | Ruling | His words |
|------|--------|-----------|
| 2026-12-08 | Add honey, unpasteurized, with correct nutrition | "Bread console: add the inclusion of honey. Unpasteurized. Use the correct nutrition." |
| 2026-12-08 | Honey water counts in hydration | "Count the honey water in hydration. It does change the consistency. Merge." |

### Background and basis

- Nutrition per 100 g: USDA FoodData Central, SR Legacy FDC 169640 "Honey". 304 kcal, fat 0 g, saturated 0 g, carbohydrate 82.4 g, fibre 0.2 g, sugars 82.12 g, protein 0.3 g, sodium 4 mg, potassium 52 mg, calcium 6 mg, iron 0.42 mg. Water 17.1 g.
- Raw (unpasteurized) and pasteurized honey share these values; heating changes enzymes and pollen. USDA has no separate raw entry.
- Verification: a web search confirmed 304 kcal and 82.4 g carbohydrate (in FNDDS FDC 2710281) and is consistent with 82 g sugars per 100 g for FDC 169640. Potassium, calcium and iron were not confirmed against a source.

### Calculations

Constant in the code: `HONEY_WATER = 0.171` (g water per g honey).

- `totalWater = water + pre-ferment water + honey × 0.171`
- `rawDough = flour + totalWater + salt + yeast + oil + honey × (1 − 0.171) + inclusions` (honey water is not counted twice)
- Fix My Hydration! sets `direct water = flour × 0.68 − pre-ferment water − honey × 0.171`

Worked check, Sourdough #68 (baker 375 g, levain 150 g, water 231 g, salt 11 g, yeast 2 g), recomputed from the console code on 2026-12-10:

| Quantity | No honey | 100 g honey |
|----------|---------:|------------:|
| Total flour (g) | 450 | 450 |
| Total water (g) | 306.0 | 323.1 |
| Hydration (%) | 68.0 | 71.8 |
| Raw dough (g) | 769 | 869 |
| Slices (50 g) | 13 | 15 |
| Loaf energy (kcal) | 1,635.5 | 1,939.5 |

Fix My Hydration! with 100 g honey: 450 × 0.68 − 75 − 17.1 = 213.9 g direct water.

### How it evolved

| When | Step | PR |
|------|------|----|
| 2026-12-08 | Honey input, nutrition, Honey % metric; honey water left out of hydration | AI-Chart #35 (first commit) |
| 2026-12-08 | Honey water counted in hydration and in Fix My Hydration!, per Germ | AI-Chart #35, merged |

### Errors corrected

- The first version left honey water out of hydration and said so. Germ ruled it in.

## Topic: olive oil as hydration

**Status on 2026-12-10:** study designed, data sheet ready, no runs done. **Files:** [`oil-hydration-study.md`](oil-hydration-study.md), [live Claude Sheet](https://claude.ai/artifact/3qpduxVW3vQvCUpYkvWzwe), [Excel copy on Drive](https://drive.google.com/file/d/1E3i_Xu752qDAQdVElD7vdWq1pm9kARgd/view) (`30 Daily-Report/GERM-PER-0019/`, SHA-256 `690129cec83c1882...`)

### Rulings by Germ

| Date | Ruling | His words |
|------|--------|-----------|
| 2026-12-08 | Oil acts like water on consistency; find research | "Now, so does olive oil. I understand that it is not water, but it makes the bread wet, "as if" it was water. Can you find a research study on this?" |
| 2026-12-08 | He will run the study himself | "Makes me want to make the study myself. How to measure hydration?" |
| 2026-12-08 | Both tests on every dough | "Make me a data sheet for the spread test and press test. I'll do both for each." |
| 2026-12-08 | File it in the project folder | "Okay, put all this material in the bread console project folder." |
| 2026-12-08 | Keep an Excel copy on Google Drive | "Save the Excel spreadsheet (google link)." |

### Background and basis

Research by red-skull, 2026-12-08, citations confirmed through Crossref and OpenAlex, findings from abstracts only (full texts paywalled). No study states an oil-to-water equivalence.

- Huschka et al. 2011, *Cereal Chemistry* 88(3):253-259: farinograph absorption fell as canola oil or shortening rose from 6 to 24%. Strongest evidence.
- Mancebo et al. 2017, *J. Texture Studies* 48(6):597-606: oil softened rice bread most at low hydration; lower G' and G''.
- Nemoto et al. 2023, *Cereal Chemistry* 100:1173-1179: oil or fat made wheat dough softer (lower compression stress).
- Mikolasova et al. 2022, JMBFS: 0.5 to 1.5% oil changed absorption little. Cites a 2004 olive oil study that was not found.
- Pareyt et al. 2011, *J. Cereal Science* 54(3):266-279: review, metadata only.
- Baker practice (King Arthur): oil is left out of hydration.

Full citations and links are in [`oil-hydration-study.md`](oil-hydration-study.md).

### Study design

- Ruler: plain doughs at 60, 64, 68, 72, 76% water, 2% salt, no yeast.
- Oil series: 64% water with 2, 4, 6, 8% olive oil.
- 9 conditions × 3 repeats = 27 runs, order shuffled (Python `random.seed(7)`).
- Batch 250 g flour; spread ball 100 g read at 20 min; press puck 150 g, glass to 10 mm, three presses; dough 24 °C; rest 20 min; mix time set by Germ before run 1.

### Calculations (data sheet Results tab)

- Ruler per test: `slope = SLOPE(means, water %)`, `intercept = INTERCEPT(...)` over the five water conditions.
- Equivalent water % of an oil dough: `(mean − intercept) / slope`.
- Grams of water per gram of oil: `(equivalent water % − 64) / oil %`. Example: 64% plus 4% oil reading as 67% gives (67 − 64) / 4 = 0.75.
- SD: `SQRT((Σx² − (Σx)²/n) / (n − 1))` with SUMPRODUCT and SUMIFS, so it works in Excel, Google Sheets and LibreOffice.

Formula checks with made-up data, recomputed 2026-12-10:

| Check | Inputs | Expected | Sheet |
|-------|--------|----------|-------|
| Spread ruler | (60, 100 mm), (76, 142 mm) | slope 2.625, intercept −57.5 | same |
| Spread, 4% oil at 110 mm | as above | 63.81%, −0.05 g/g | same |
| Press ruler | (60, 400 g), (76, 200 g) | slope −12.5, intercept 1150 | same |
| Press, 4% oil at 300 g | as above | 68.0%, 1.00 g/g | same |
| SD (LibreOffice) | spread 100, 104; press 400, 420 | 2.83, 14.14 | same |

### Open and next steps

- Germ runs the 27 doughs and records readings in one copy only (live sheet or Excel).
- Once a figure exists, the console can show an "effective hydration" counting oil at that rate (proposed, not built).
- The project shows state "done" in `projects.json`, from 2026-10-23. This session reopened work on it; the state is Germ's call.

### How it evolved

| When | Step | PR |
|------|------|----|
| 2026-12-08 | Research brief to red-skull; report delivered | none |
| 2026-12-08 | Study method given in chat | none |
| 2026-12-08 | Claude Sheet built and tested with test data, then cleared | none |
| 2026-12-08 | `oil-hydration-study.md` and README link | AI-Chart #36 |
| 2026-12-08 | Excel copy built, tested in LibreOffice, uploaded to Drive; live sheet SD formula matched to it | AI-Chart #37, Daily-Report #968 (`files.md`) |

### Errors corrected

- The first SD formula (STDEV.S over FILTER) returned blank in LibreOffice. Replaced in both copies with the SUMPRODUCT form.
- The `files.md` entry first used a "Where" column that `scripts/files.py` rejects; moved the folder into the paragraph.
- A force push to restart the AI-Chart branch was refused; old branch history was merged in instead, which caused one add/add conflict, resolved by keeping the new page.
