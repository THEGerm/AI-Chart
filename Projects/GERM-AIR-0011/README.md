# CertBasis

**GERM-AIR-0011.** Former location `CertBasis/`, moved 2026-10-23. Live page: https://thegerm.github.io/AI-Chart/Projects/GERM-AIR-0011/

CertBasis turns a certification basis, as a Transport Canada TCDS or an STC states it, into the exact regulation text at each amendment level. You can step through the levels of any section and compare two levels side by side.

It is a static page published from this repo with GitHub Pages: `https://thegerm.github.io/AI-Chart/Projects/GERM-AIR-0011/`. It's Germ's own tool, with no login and no server.

The plan the build started from is [docs/plan-rev2-2026-10-21.md](docs/plan-rev2-2026-10-21.md) (rev 2, 21 Oct 2026). The build has moved on since: CAR 6 joined Phase 1 and the folder moved here on 23 Oct.

## How it is organised

1. **Regulation library** (`data/rulebooks/`). Every section of a rulebook at every amendment that changed it. The text at level L is the latest version at or before L.
2. **TCDS library** (`data/tcds/`). One file per TCDS, with each model's basis as blocks: a rulebook through an amendment, sections held at other levels, n/a, deleted or replaced sections, special conditions, ESFs and references.
3. **STC layer** (`data/stc/`).
   - An existing STC (for example `SH14-47`, the Eagle 407HP) changes a model's basis.
   - A project (for example `GERM-AIR-0004`) has a main model, selectable models with their deltas, applicable sections, elections, exceptions, special conditions, exemptions and additional regulations.

`resolver.js` holds all the logic and has no page code. `index.html`, `app.js` and `style.css` are the page.

## Data

| File | Source | Confidence |
|---|---|---|
| `14cfr-27.json` | FAA DRS API, doctype `FAR`: 276 sections, 568 versions, Initial (27-0) to 27-51 | official |
| `14cfr-36.json` | FAA DRS API, doctype `FAR` | official |
| `car-6.json` | FAA DRS doctype `CAR`, scanned PDFs of the 20 Dec 1956 edition and Amdt 6-1 to 6-7, transcribed | reconstructed |
| `awm-527.json` | tc.canada.ca, current text only, with the change markers found in each section | current only |
| `14cfr-29.json` | FAA DRS API, doctype `FAR`: 333 sections, 729 versions, Initial (29-0) to 29-60 | official |
| `awm-529.json` | tc.canada.ca, current text only, with the change markers found in each section | current only |

TC publishes only the current AWM text. When a basis cites an older Change, for example AWM 527 Change 527-3 in the Bell 407 basis, the page shows the current text with a warning. Example: 527.1581(e) was deleted at Change 527-4, so its 527-3 text is not on the TC site.

## Known gaps

- **AWM change markers come in three forms**: "(Change 527-4)", "(amended 2009/05/11)" and "(effective 2024/01/24)". The page lists all three, in text order. The dated forms carry the date of the amendment, which is earlier than the date the Change was published, and no table here ties a date to a Change number.
- **AWM 529 has no Change list.** Its index page carries no preamble of Changes, so the rulebook's amendment list is empty and only the dated markers in the text show when a section changed.
- **Levels are held by section.** A basis that holds one paragraph at another level, for example 527.25(c), is shown at the section's level with a note.
- **Part 25 and AWM 525 are not loaded.** Part 29 and AWM 529 were added on 2026-12-01.
- `python3 Projects/GERM-AIR-0011/fetch/build_awm.py 527 --remark` recomputes the markers from the stored text, with no network.

## Refreshing the data

On GitHub: edit `fetch/refresh-request.txt` on a branch (one request per line, `far 29` or `awm 529`) and push. The "CertBasis data refresh" workflow rebuilds those rulebooks with the `DRS_API_KEY` secret and commits the JSON to that branch. It never runs on `main`; the data reaches `main` through the pull request.

On a computer that holds the key:

Run these from a computer that holds the DRS key. The key never goes in this repo.

```bash
python3 Projects/GERM-AIR-0011/fetch/build_far.py 27      # asks for the DRS API key once, saves it to ~/.certbasis/drs_api_key
python3 Projects/GERM-AIR-0011/fetch/build_far.py 36
python3 Projects/GERM-AIR-0011/fetch/build_awm.py 527
```

The DRS key comes from the DRS Help & Training "DRS API" page and lasts 12 months. The fetcher also reads the environment variable `DRS_API_KEY`.

DRS only accepts browser calls from its own site (CORS), so the page can't call DRS. The fetchers run in Python and the page reads the JSON they write.

## BigQuery

The dataset is `obsidian-377800.certbasis`, in `northamerica-northeast1`. Its tables are `source_document`, `reg_amendment` and `reg_section_version`.

```bash
gcloud auth application-default login         # once
pip install google-cloud-bigquery
python3 Projects/GERM-AIR-0011/fetch/bq_load.py Projects/GERM-AIR-0011/data/rulebooks/*.json      # full load, with text
```

`--sql-metadata` prints the same rows without the text, as SQL, for a session that can only run SQL.

## Tests

```bash
node --test Projects/GERM-AIR-0011/tests/*.test.js
python3 -m unittest discover -s Projects/GERM-AIR-0011/tests -p 'test_*.py'
node Projects/GERM-AIR-0011/tests/ui_smoke.mjs http://localhost:8765/Projects/GERM-AIR-0011/   # needs playwright-core and Chromium
```

CI runs the first two on every change under `Projects/GERM-AIR-0011/`.
