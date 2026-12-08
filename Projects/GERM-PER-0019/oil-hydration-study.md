# Olive oil as hydration: research and home study

Started 2026-12-08. Question: olive oil is not water, but it makes dough feel wetter. How much water is a gram of oil worth?

Data sheet (Claude Sheet, live): [Dough consistency data sheet: spread and press tests](https://claude.ai/artifact/3qpduxVW3vQvCUpYkvWzwe)

Excel copy on Google Drive: [dough-consistency-data-sheet.xlsx](https://drive.google.com/file/d/1E3i_Xu752qDAQdVElD7vdWq1pm9kARgd/view) in `30 Daily-Report/GERM-PER-0019/`. Same tabs and formulas as the live sheet, tested in LibreOffice. Record readings in one copy only.

## Terms

- **Hydration:** water weight divided by flour weight. It is set on the scale.
- **Consistency:** how firm or slack the dough is. This is what the study measures.
- **Farinograph water absorption:** the water a flour needs to reach a standard firmness (500 BU).
- **Calibration curve:** consistency measured at known hydrations, used as a ruler for other doughs.

## What the research says

No study found states an oil-to-water equivalence. Oil softens dough and lowers its resistance. At high doses it lowers the water the flour needs; at bread doses the measured effect on absorption is small. Results come from abstracts; the full texts were paywalled.

| Study | Finding | Relevance |
|-------|---------|-----------|
| Huschka B, Challacombe CA, Marangoni AG, Seetharaman K. 2011. Comparison of oil, shortening, and a structured shortening on wheat dough rheology and starch pasting properties. *Cereal Chemistry* 88(3):253-259. [doi:10.1094/CCHEM-03-10-0041](https://doi.org/10.1094/CCHEM-03-10-0041) | Farinograph water absorption fell as canola oil or shortening rose from 6 to 24% of flour. Oil brought on gluten aggregation earlier. | High. The only direct oil versus absorption measurement found. Canola, and above bread levels |
| Mancebo CM, Martinez MM, Merino C, de la Hera E, Gomez M. 2017. Effect of oil and shortening in rice bread quality. *Journal of Texture Studies* 48(6):597-606. [doi:10.1111/jtxs.12270](https://doi.org/10.1111/jtxs.12270) | Oil and hydration varied together. Oil softened the crumb most at low hydration and lowered dough G' and G''. | Moderate. Gluten-free rice dough |
| Nemoto K, Kobayashi F, Odake S. 2023. Characteristics of dough prepared with coconut oil. *Cereal Chemistry* 100:1173-1179. [doi:10.1002/cche.10700](https://doi.org/10.1002/cche.10700) | Wheat dough with oil or fat had lower compression stress (softer) than the control. | Moderate for mechanism. No water absorption data |
| Mikolasova et al. 2022. The effect of the addition of various types of oils on the technological quality of wheat dough and bread. *Journal of Microbiology, Biotechnology and Food Sciences*. [doi:10.55251/jmbfs.5703](https://doi.org/10.55251/jmbfs.5703) | 0.5 to 1.5% oil changed absorption little. Cites a 2004 olive oil study with no significant absorption effect; that study was not found. | Low |
| Pareyt B, Finnie SM, Putseys JA, Delcour JA. 2011. Lipids in bread making: sources, interactions, and impact on bread quality. *Journal of Cereal Science* 54(3):266-279. [doi:10.1016/j.jcs.2011.08.011](https://doi.org/10.1016/j.jcs.2011.08.011) | Standard review of lipid function in bread. | Background. Metadata confirmed, not read |

Mechanism, as measured: earlier gluten aggregation and lower dough firmness. The usual explanation, that oil coats and lubricates gluten and starch, is textbook reasoning not confirmed here.

Baker practice (not peer reviewed): [King Arthur Baking](https://www.kingarthurbaking.com/blog/2022/04/28/what-is-bakers-math-and-how-can-i-use-it-in-my-everyday-bread-baking) leaves oil out of hydration and says it softens the dough. Some home bakers count oil as partial hydration with no measurement behind it.

## Study design

1. **Build the ruler.** Plain doughs (flour, water, 2% salt) at 60, 64, 68, 72 and 76% hydration.
2. **Test the oil.** Doughs at 64% water with 2, 4, 6 and 8% olive oil.
3. **Read it off.** Find where each oil dough lands on the ruler. If 64% water plus 4% oil measures like 67% water, 1 g of oil acts like 0.75 g of water.

Each condition runs 3 times, 27 runs in all, in the randomized order on the Runs tab.

### Controls

- One bag and lot of flour for every run.
- Dough temperature 24 °C. Warmer dough reads slacker.
- Same mixing time and rest time for every run.
- No yeast. Gas changes the spread. Salt only.

### Spread test

1. Shape a 100 g ball, seam down, on parchment over graph paper.
2. After 20 minutes, measure two diameters at right angles. Record both.

### Press test

1. Put a 150 g puck in a container on a kitchen scale and tare.
2. Press a flat-bottomed glass straight down to a 10 mm mark. Read the peak grams.
3. Three presses on fresh spots.

### Optional moisture check

Dry about 10 g of dough thinly spread on foil at about 105 °C until the weight stops dropping. Water lost divided by starting weight is moisture. Flour already holds about 12 to 14% water. This checks the scale work, not the oil effect.

## Data sheet layout

- **Setup:** batch size, salt, temperature, times, ball mass, press depth, and the method.
- **Runs:** one row per run with the weights to use. Entries: date, dough temperature, spread D1 and D2, press 1 to 3, notes. Averages are calculated.
- **Results:** mean and SD per condition, a straight-line ruler per test from the water doughs, and for each oil level the equivalent water % and grams of water per gram of oil. Results start once two water levels are done.

## Next

Once the study produces a figure, the console can show an "effective hydration" that counts oil at that rate. Honey water (17.1%) already counts toward hydration in the console.
