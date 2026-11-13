"""Regenerate Tables 1, 7 and 9 of PMC8347933 from MATLAB's default random stream.

Paper: Syah R., et al. "A New Hybrid Algorithm for Multi-Objective Reactive Power Planning via
FACTS Devices and Renewable Wind Resources", Sensors 2021, 21(15), 5246 (retracted 2024).
https://doi.org/10.3390/s21155246

MATLAB's `rand` in a fresh session (or after `rng('default')`) is the Mersenne Twister seeded
with 5489, and each double is built from two 32-bit outputs exactly as NumPy's legacy
`RandomState.random_sample` builds it. So `np.random.RandomState(5489).random_sample()` gives the
same doubles as MATLAB's `rand`. MATLAB fills a matrix column by column, so `rand(12, 5)` is 60
consecutive draws, 12 per column. `replay.m` is the MATLAB / GNU Octave version.

Every value is compared with the printed cell after rounding to 4 decimals (the tables drop
trailing zeros, e.g. "1.227" is 1.2270). One cell does not reproduce (Table 7, QWT7, PWF 80%);
it is written to compare.csv and reported, but is not counted as reproduced.

Run:  python replay.py      (needs only numpy; exits non-zero if any claimed cell fails)
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sci = lambda d: "0" if d == 0 else f"{d:.2e}"   # published minus generated


def matlab_rand(rs, rows, cols):
    """MATLAB rand(rows, cols): consecutive draws, filled column by column."""
    return rs.random_sample(rows * cols).reshape(cols, rows).T


# --- the generating recipe (one MATLAB session, drawn in this order) ----------------------
rs = np.random.RandomState(5489)        # MATLAB: rng('default')  (or a fresh session)
matlab_rand(rs, 12, 5)                  # draws 0-59: not found in the paper
T9 = 0.5 * matlab_rand(rs, 12, 5)       # draws 60-119:  Table 9, QWT1-QWT12, Strategies 2-6
matlab_rand(rs, 12, 7)                  # draws 120-203: not found in the paper
T7 = 0.09 * matlab_rand(rs, 12, 7)      # draws 204-287: Table 7, QWT1-QWT12, 7 columns
T1 = 0.9 + 0.4 * matlab_rand(rs, 19, 3)  # draws 288-344: Table 1, L-Index, U/U0, Voltage Fluctuation
# every value is then printed with 4 decimals

TABLES = [  # (label, csv, generated matrix, first stream position)
    ("Table 9", "table9.csv", T9, 60),
    ("Table 7", "table7.csv", T7, 204),
    ("Table 1", "table1.csv", T1, 288),
]
NOT_CLAIMED = {("Table 7", "QWT7", "PWF 80% / 3.5")}   # see README, "Not explained"

out, n_ok, n_claimed, misses = [], 0, 0, []
for label, fn, G, pos0 in TABLES:
    rows = list(csv.reader(open(HERE / fn, encoding="utf-8")))
    hdr, body = rows[0], rows[1:1 + G.shape[0]]
    for j in range(G.shape[1]):
        for i, r in enumerate(body):
            g = float(G[i, j])
            p = float(r[j + 1])
            same = round(g, 4) == p
            key = (label, r[0], hdr[j + 1])
            claimed = key not in NOT_CLAIMED
            if claimed:
                n_claimed += 1
                n_ok += same
                if not same:
                    misses.append(key)
            elif same:
                misses.append(key + ("(unexpectedly reproduced)",))
            out.append({
                "table": label, "row": r[0], "column": hdr[j + 1],
                "stream_position": pos0 + j * G.shape[0] + i,
                "published": r[j + 1], "generated": repr(g), "diff": sci(p - g),
            })

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

for label, fn, G, pos0 in TABLES:
    sub = [o for o in out if o["table"] == label]
    k = sum(round(float(o["generated"]), 4) == float(o["published"]) for o in sub)
    print(f"{label}: {k} of {len(sub)} cells equal the generated value at 4 decimals "
          f"(stream positions {pos0}-{pos0 + G.size - 1})")
for o in out:
    if (o["table"], o["row"], o["column"]) in NOT_CLAIMED:
        print(f"not reproduced: {o['table']}, {o['row']}, '{o['column']}': published {o['published']}, "
              f"generated {round(float(o['generated']), 4):.4f}")
for m in misses:
    print("MISMATCH:", m)
print(f"\n{n_ok} of {n_claimed} claimed cells (Tables 1, 7 and 9) reproduced exactly at 4 decimals.")
sys.exit(0 if n_ok == n_claimed and not misses else 1)
