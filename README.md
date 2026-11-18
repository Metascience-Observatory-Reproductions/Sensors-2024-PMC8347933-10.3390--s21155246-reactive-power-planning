# Reproducing data in "RETRACTED: A New Hybrid Algorithm for Multi-Objective Reactive Power Planning via FACTS Devices and Renewable Wind Resources" with a random number generator

**Summary**

- 200 of 201 numeric cells in three tables (Table 1: 57 of 57; Table 7: 83 of 84; Table 9: 60 of 60) are equal, at their printed four decimals, to scaled output of MATLAB's default random stream (Mersenne Twister, seed 5489).
- The recipe is one MATLAB session: `rand(12,5)` skipped, `0.5*rand(12,5)` (Table 9), `rand(12,7)` skipped, `0.09*rand(12,7)` (Table 7), `0.9+0.4*rand(19,3)` (Table 1), 345 consecutive draws.
- The paper presents Table 1 as "the results of applying the fuzzy method" and Tables 7 and 9 as data and "simulation results" of its algorithm. Its Data Availability Statement reads "Not applicable." and the text never says that random numbers were used for these tables.
- One cell does not reproduce: Table 7, QWT7, `PWF 80% / 3.5` is printed 0.022, the stream gives 0.0200.
- The article carries a retraction notice (Sensors 2024). This repository does not use or assess its reasons.

## Paper

Syah R., Khorshidian Mianaei P., Elveny M., Ahmadian N., Ramdan D., Habibifar R., Davarpanah A. "RETRACTED: A New Hybrid Algorithm for Multi-Objective Reactive Power Planning via FACTS Devices and Renewable Wind Resources." *Sensors* 2021, 21(15), 5246. DOI: [10.3390/s21155246](https://doi.org/10.3390/s21155246). Europe PMC: [PMC8347933](https://europepmc.org/article/PMC/PMC8347933). The Europe PMC record links a retraction notice, *Sensors* 2024, 24(14), 4740 (DOI 10.3390/s24144740).

## Tables

Three tables of a reactive-power study of a 12-turbine wind farm and of the IEEE 30-bus system:

- **Table 1**, "The results of determining the most talented bus in SVC installation." Three columns for 19 buses: `L-Index`, `U/U0`, `Voltage Fluctuation (%)`. Section 5.2: "Table 1 presents the results of applying the fuzzy method and determines the most talented bus for SVC."
- **Table 7**, "Data of option I." Reactive power of wind turbines QWT1 to QWT12 for seven operating conditions (`PWF`, `Q*PCC`). Section 5.5: "Table 7 and Table 8 show RP data by the proposed algorithm based on the possible response under different working conditions and the corresponding compensation."
- **Table 9**, "Data for an option I." QWT1 to QWT12 for Strategies 2 to 6. Section 5.5: "Table 9 represents the simulation results for strategies 2 to 6".

Section 5 is titled "Results and Simulation Analysis". Data Availability Statement: "Not applicable." Nowhere in the text are these tables described as random or illustrative.

## Finding

The values equal one MATLAB random stream, drawn in this order:

```matlab
rng('default');                 % Mersenne Twister, seed 5489 (a fresh session)
skip1 = rand(12, 5);            % draws   0-59:  not found in the paper
T9 = 0.5*rand(12, 5);           % draws  60-119: Table 9, Strategies 2-6
skip2 = rand(12, 7);            % draws 120-203: not found in the paper
T7 = 0.09*rand(12, 7);          % draws 204-287: Table 7, seven columns
T1 = 0.9 + 0.4*rand(19, 3);     % draws 288-344: Table 1, L-Index, U/U0, Voltage Fluctuation
% every value printed with 4 decimals, trailing zeros dropped (1.227 is 1.2270)
```

- Ranges: Table 9 in [0, 0.5), Table 7 in [0, 0.09), Table 1 in [0.9, 1.3). Every Table 7 column uses the same range whatever its `PWF` and `Q*PCC`.
- MATLAB fills a matrix column by column, so each column is a block of consecutive draws (12 per column in Tables 7 and 9, 19 in Table 1).
- The paper does not say that these values were simulated or randomly generated. It does not name the software used.
- Table 7 and Table 9 rows labelled `Tab`, `Comp`, `QST`, `Plosses` and `QPCC*-QPCCmeas` are not part of the recipe.

Replay: `python replay.py` prints, per table, how many cells equal the generated value, and ends with

```
200 of 200 claimed cells (Tables 1, 7 and 9) reproduced exactly at 4 decimals.
```

(200 claimed cells = 201 cells minus the one listed under "Not explained".) `octave --no-gui --quiet replay.m` ends with the same line plus "in MATLAB/Octave". Each published cell and its exact generated value are in `compare.csv`.

## Published vs generated values

Generated values rounded as printed. First, second and last rows are shown; `compare.csv` holds all 201 cells with unrounded values and differences.

Table 1:

<table>
<tr><th rowspan="2">PQ Bus No.</th><th colspan="2">L-Index</th><th colspan="2">U/U0</th><th colspan="2">Voltage Fluctuation (%)</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>3</td><td>1.2222</td><td>1.2222</td><td>1.227</td><td>1.2270</td><td>1.1108</td><td>1.1108</td></tr>
<tr><td>4</td><td>1.1307</td><td>1.1307</td><td>1.189</td><td>1.1890</td><td>1.0667</td><td>1.0667</td></tr>
<tr><td>6</td><td>0.9732</td><td>0.9732</td><td>0.9599</td><td>0.9599</td><td>1.1627</td><td>1.1627</td></tr>
<tr><td>30</td><td>1.2273</td><td>1.2273</td><td>1.0597</td><td>1.0597</td><td>1.0076</td><td>1.0076</td></tr>
</table>

Table 7 (the `PWF 80% / 3.5` cell for QWT7 is the one that differs):

<table>
<tr><th rowspan="2">Q*PCC</th><th colspan="2">PWF100% / 4</th><th colspan="2">PWF100% / 3.5</th><th colspan="2">PWF 80% / 3.5</th><th colspan="2">PWF50% / 2</th><th colspan="2">PWF50% / 3</th><th colspan="2">PWF 20% / 1</th><th colspan="2">PWF 10% / 0.5</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>QWT1</td><td>0.0316</td><td>0.0316</td><td>0.0203</td><td>0.0203</td><td>0.0232</td><td>0.0232</td><td>0.0077</td><td>0.0077</td><td>0.0469</td><td>0.0469</td><td>0.0089</td><td>0.0089</td><td>0.0802</td><td>0.0802</td></tr>
<tr><td>QWT2</td><td>0.0845</td><td>0.0845</td><td>0.0154</td><td>0.0154</td><td>0.0368</td><td>0.0368</td><td>0.0236</td><td>0.0236</td><td>0.0208</td><td>0.0208</td><td>0.0236</td><td>0.0236</td><td>0.0301</td><td>0.0301</td></tr>
<tr><td>QWT7</td><td>0.0187</td><td>0.0187</td><td>0.0387</td><td>0.0387</td><td>0.022</td><td>0.0200</td><td>0.044</td><td>0.0440</td><td>0.0331</td><td>0.0331</td><td>0.0096</td><td>0.0096</td><td>0.045</td><td>0.0450</td></tr>
<tr><td>QWT12</td><td>0.0175</td><td>0.0175</td><td>0.01</td><td>0.0100</td><td>0.0457</td><td>0.0457</td><td>0.0492</td><td>0.0492</td><td>0.0717</td><td>0.0717</td><td>0.0813</td><td>0.0813</td><td>0.0773</td><td>0.0773</td></tr>
</table>

Table 9:

<table>
<tr><th rowspan="2">WT Units</th><th colspan="2">Strategy 2</th><th colspan="2">Strategy 3</th><th colspan="2">Strategy 4</th><th colspan="2">Strategy 5</th><th colspan="2">Strategy 6</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>QWT1</td><td>0.3756</td><td>0.3756</td><td>0.4071</td><td>0.4071</td><td>0.4586</td><td>0.4586</td><td>0.2844</td><td>0.2844</td><td>0.3446</td><td>0.3446</td></tr>
<tr><td>QWT2</td><td>0.1275</td><td>0.1275</td><td>0.1218</td><td>0.1218</td><td>0.1429</td><td>0.1429</td><td>0.2347</td><td>0.2347</td><td>0.3741</td><td>0.3741</td></tr>
<tr><td>QWT3</td><td>0.253</td><td>0.2530</td><td>0.4646</td><td>0.4646</td><td>0.3786</td><td>0.3786</td><td>0.006</td><td>0.0060</td><td>0.2253</td><td>0.2253</td></tr>
<tr><td>QWT12</td><td>0.1271</td><td>0.1271</td><td>0.2749</td><td>0.2749</td><td>0.065</td><td>0.0650</td><td>0.327</td><td>0.3270</td><td>0.2213</td><td>0.2213</td></tr>
</table>

## Supporting observations (`python checks.py`)

1. All values sit inside the intervals of the recipe: Table 1 from 0.9062 to 1.2936, Table 7 from 0.0026 to 0.0889, Table 9 from 0.006 to 0.4981.
2. Table 7 column sums run from 0.43 to 0.62 for stated set points `Q*PCC` of 0.5 to 4; the correlation of sum with set point over the seven columns is -0.44. Table 9 column means are 0.20 to 0.26.
3. Table 1 columns: L-Index vs U/U0 r = +0.02, U/U0 vs Voltage Fluctuation r = +0.04, L-Index vs Voltage Fluctuation r = -0.68 (n = 19, t = -3.8 on 17 df). That last correlation is a property of the stream's draws.
4. The buses Section 5.2 calls "most talented" for each criterion ({3, 7, 9, 14, 15, 17, 23, 24}, {4, 7, 15, 17, 20, 21, 25}, {4, 7, 15, 16, 17, 21, 24}) are all in Table 1 but are not the lowest or highest values of the matching column (for example 4 of 8 among the 8 lowest L-Index values, 3 of 8 among the 8 highest). The text does not state which direction counts as better.
5. 11 of the 19 L-Index values exceed 1 (maximum 1.2915). The paper states no range for the L-Index.
6. Chance scale: a value printed to 4 decimals in a range of width w agrees with a given draw with probability about 1e-4/w; over the 200 cells this is about 10^-672. This ignores the search over generators, seeds and positions, which the screen accounts for separately.
7. The paper reports no summary statistics (means, SDs, tests) for Tables 1, 7 and 9, so there is nothing further to recompute.

## Not explained

- **Table 7, QWT7, `PWF 80% / 3.5`**: printed 0.022; the stream gives 0.019957 (0.0200). The difference of 0.002 is one digit; possible explanations are a typing change or a later edit. The other 11 cells of that column match.
- **Draws 0-59 and 120-203** have the shapes 12x5 and 12x7, the shapes of Tables 9 and 7, but equal no column the screen examined in this paper. They may have been earlier draws of the same program.
- **Other columns.** `screen/uncovered_columns.csv` holds the 16 other numeric columns of Tables 4, 5, 7, 8 and 9 (including the Table 9 `Plosses` and `QPCC*-QPCCmeas` rows); the saved screen output finds only Table 9 Strategy 6 (included above) and no other match. Tables 2, 3, 6, 10 and 11 were not screened and the figures were not examined.
- The `Tab`, `Comp`, `QST` entries are discrete or single numbers and cannot be tested.

## Open checks

- The reason for the retraction is not read here; the notice should be read by a person.
- Whether the authors have code or raw data: the Data Availability Statement says "Not applicable."
- Whether the ranges of the quantities in Tables 1, 7 and 9 are plausible for the physical quantities they label: a domain check is needed. For example, the L-Index is conventionally defined between 0 and 1; this is outside knowledge, not stated in the paper.
- An earlier version (thesis, preprint, conference paper) of the work was searched for on the web and none was found; the search returned only copies of this article.
- The article's figures (for example Figure 11) were not compared with the tables.
- The paper calls the Table 9 values "simulation results". Whether the authors meant simulated outputs of the optimisation or something else is not established by this match.

## Status

- Found with `rngdetect` version 0.1.0 (Europe PMC table screen, 2026-11-08).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.

The repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## Technical notes

- The generator is `numpy_legacy:uniform`: `numpy.random.RandomState(5489).random_sample()`, bit-identical to MATLAB's `rand` after `rng('default')`. Each double consumes two 32-bit outputs, so the 345 draws use 690 words.
- `replay.py` reproduces the doubles with NumPy only and rounds with `round(x, 4)`; the largest absolute difference over the 200 claimed cells is 4.98e-05, within half the printed step (5e-05).
- Table 9 is drawn first (draws 60-119), then Table 7 (204-287), then Table 1 (288-344): the reverse of their order in the paper.
- The screen first filed Table 1 (3 blocks), Table 7 (6 blocks, `PWF 80% / 3.5` set aside) and Table 9 (4 blocks); the remaining Table 9 column and the Table 7 column were added here.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | Table 1, column 'L-Index' | `np.random.seed(5489)`, then `0.9 + 0.4 * np.random.random_sample(307)` | `rng('default')`, then `0.9 + 0.4 * rand(307, 1)` | 288–306 | 19 of 19 |
| F1B2 | Table 1, column 'U/U0' | `np.random.seed(5489)`, then `0.9 + 0.4 * np.random.random_sample(326)` | `rng('default')`, then `0.9 + 0.4 * rand(326, 1)` | 307–325 | 19 of 19 |
| F1B3 | Table 1, column 'Voltage Fluctuation (%)' | `np.random.seed(5489)`, then `0.9 + 0.4 * np.random.random_sample(345)` | `rng('default')`, then `0.9 + 0.4 * rand(345, 1)` | 326–344 | 19 of 19 |
| F2B1 | Table 7, column 'PWF100% / 4' | `np.random.seed(5489)`, then `0 + 0.09 * np.random.random_sample(216)` | `rng('default')`, then `0 + 0.09 * rand(216, 1)` | 204–215 | 12 of 12 |
| F2B2 | Table 7, column '3.5' | `np.random.seed(5489)`, then `0 + 0.09 * np.random.random_sample(228)` | `rng('default')`, then `0 + 0.09 * rand(228, 1)` | 216–227 | 12 of 12 |
| F2B3 | Table 7, column 'PWF50% / 2' | `np.random.seed(5489)`, then `0 + 0.09 * np.random.random_sample(252)` | `rng('default')`, then `0 + 0.09 * rand(252, 1)` | 240–251 | 12 of 12 |
| F2B4 | Table 7, column '3' | `np.random.seed(5489)`, then `0 + 0.09 * np.random.random_sample(264)` | `rng('default')`, then `0 + 0.09 * rand(264, 1)` | 252–263 | 12 of 12 |
| F2B5 | Table 7, column 'PWF 20% / 1' | `np.random.seed(5489)`, then `0 + 0.09 * np.random.random_sample(276)` | `rng('default')`, then `0 + 0.09 * rand(276, 1)` | 264–275 | 12 of 12 |
| F2B6 | Table 7, column 'PWF 10% / 0.5' | `np.random.seed(5489)`, then `0 + 0.09 * np.random.random_sample(288)` | `rng('default')`, then `0 + 0.09 * rand(288, 1)` | 276–287 | 12 of 12 |
| F3B1 | Table 9, column 'Strategy / 2' | `np.random.seed(5489)`, then `0 + 0.5 * np.random.random_sample(72)` | `rng('default')`, then `0 + 0.5 * rand(72, 1)` | 60–71 | 12 of 12 |
| F3B2 | Table 9, column '3' | `np.random.seed(5489)`, then `0 + 0.5 * np.random.random_sample(84)` | `rng('default')`, then `0 + 0.5 * rand(84, 1)` | 72–83 | 12 of 12 |
| F3B3 | Table 9, column '4' | `np.random.seed(5489)`, then `0 + 0.5 * np.random.random_sample(96)` | `rng('default')`, then `0 + 0.5 * rand(96, 1)` | 84–95 | 12 of 12 |
| F3B4 | Table 9, column '5' | `np.random.seed(5489)`, then `0 + 0.5 * np.random.random_sample(108)` | `rng('default')`, then `0 + 0.5 * rand(108, 1)` | 96–107 | 12 of 12 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **MATLAB.** `rng(seed); rand` gives the same stream as NumPy's `RandomState(seed).random_sample`;
  `rng('default')` is seed 5489. `replay.m` runs in MATLAB and in GNU Octave (Octave loads the
  MT19937 state file).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `table1.csv`, `table7.csv`, `table9.csv` | the published tables, transcribed with the paper's column names |
| `replay.py` | NumPy-only replay of all three tables; writes `compare.csv`; exits non-zero on any mismatch |
| `replay.m`, `mt19937_seed5489_state.txt` | the same recipe in MATLAB / GNU Octave |
| `checks.py` | consistency checks that need no generator |
| `compare.csv` | published, exact generated value and difference for every cell |
| `screen/` | saved `rngdetect screen` output for the 16 columns not covered by the original findings |
| `requirements.txt` | `numpy` |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.m` (MATLAB/Octave), and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
octave --no-gui --quiet replay.m
cd rngdetect_replay_kit && python replay.py && octave --no-gui --quiet replay.m
```

**Funding stated** (Funding). "This research received no external funding."

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.
