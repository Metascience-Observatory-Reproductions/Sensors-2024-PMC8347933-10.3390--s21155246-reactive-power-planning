"""Consistency checks on Tables 1, 7 and 9 of PMC8347933 that need no random-number generator.

Run:  python checks.py      (needs only the standard library; prints numbered observations)
"""

import csv
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load(fn):
    rows = list(csv.reader(open(HERE / fn, encoding="utf-8")))
    return rows[0], rows[1:]


def num(s):
    return float(s.replace("−", "-"))


def mean(v):
    return sum(v) / len(v)


def corr(a, b):
    ma, mb = mean(a), mean(b)
    sab = sum((x - ma) * (y - mb) for x, y in zip(a, b))
    return sab / math.sqrt(sum((x - ma) ** 2 for x in a) * sum((y - mb) ** 2 for y in b))


h1, t1 = load("table1.csv")
h7, t7 = load("table7.csv")
h9, t9 = load("table9.csv")
t7_setpoints = ["4", "3.5", "3.5", "2", "3", "1", "0.5"]   # second header row of Table 7 in the article
T1 = {h1[j]: [num(r[j]) for r in t1] for j in range(1, 4)}
buses = [int(r[0]) for r in t1]
T7 = {h7[j]: [num(r[j]) for r in t7[:12]] for j in range(1, 8)}
T9 = {h9[j]: [num(r[j]) for r in t9[:12]] for j in range(1, 6)}

print("1. Every generated column sits inside one fixed interval (the draws are scaled uniform numbers)")
for label, cols, lo, hi in [("Table 1", T1, 0.9, 1.3), ("Table 7", T7, 0.0, 0.09), ("Table 9", T9, 0.0, 0.5)]:
    allv = [v for c in cols.values() for v in c]
    inside = all(lo <= v <= hi for v in allv)
    print(f"   {label}: {len(allv)} values, min {min(allv)}, max {max(allv)}, all within [{lo}, {hi}]: {inside}")

print("\n2. Column means and spreads: each Table 7 column has the same range whatever its stated Q*PCC / PWF")
print("   Table 7 (header PWF / Q*PCC): column, mean, min, max, sum of the 12 QWT values")
for j in range(1, 8):
    name = h7[j]
    v = T7[name]
    print(f"   {name:<16} mean {mean(v):.4f}  min {min(v):.4f}  max {max(v):.4f}  sum {sum(v):.4f}")
setpoints = [num(h) for h in t7_setpoints]
sums = [sum(T7[h7[j]]) for j in range(1, 8)]
print(f"   Table 7 stated set points Q*PCC: {', '.join(t7_setpoints)}; correlation of column sum with set point: "
      f"{corr(setpoints, sums):+.2f} (n = 7 columns)")
print("   Table 9 (Strategy): mean, min, max")
for name, v in T9.items():
    print(f"   {name}: mean {mean(v):.4f}  min {min(v):.4f}  max {max(v):.4f}")

print("\n3. Correlations between the three Table 1 columns")
names = list(T1)
for i in range(3):
    for j in range(i + 1, 3):
        r = corr(T1[names[i]], T1[names[j]])
        t = r * math.sqrt((len(buses) - 2) / (1 - r * r))
        print(f"   corr({names[i]}, {names[j]}) = {r:+.3f} (n = {len(buses)} buses, t = {t:+.1f} on {len(buses) - 2} df)")

print("\n4. Buses the text names as 'most talented' do not coincide with the lowest or the highest values of the matching column")
stated = {
    "L-Index": ({3, 7, 9, 14, 15, 17, 23, 24}, "L-Index"),
    "U/U0": ({4, 7, 15, 17, 20, 21, 25}, "U/U0"),
    "voltage criterion": ({4, 7, 15, 16, 17, 21, 24}, "Voltage Fluctuation (%)"),
}
for label, (sel, col) in stated.items():
    v = T1[col]
    k = len(sel)
    order = sorted(range(len(v)), key=lambda i: v[i])
    low = {buses[i] for i in order[:k]}
    high = {buses[i] for i in order[-k:]}
    missing = sorted(sel - set(buses))
    vals = sorted(v[buses.index(b)] for b in sel)
    print(f"   {label} (column '{col}'): text names {k} buses; in table: {not missing}; "
          f"{len(sel & low)} of {k} are among the {k} lowest values, {len(sel & high)} of {k} among the {k} highest; "
          f"their values run {vals[0]} to {vals[-1]}")
print("   Section 5.2 does not say which direction of each criterion counts as better, so this is a")
print("   description of the table, not a test of the paper's selection rule.")

print("\n5. Values above 1 in the L-Index column")
li = T1["L-Index"]
print(f"   {sum(v > 1 for v in li)} of {len(li)} L-Index values exceed 1 (max {max(li)}); the paper states no range for it")

print("\n6. Chance of a match, per cell and per column (rough, for scale only)")
print("   A value printed to 4 decimals and lying in a range of width w agrees with one given draw")
print("   with probability about 1e-4 / w. The ranges below are those of the recipe, found from the")
print("   data, so this ignores the search over generators, seeds and positions.")
tot = 0.0
for label, w, n in [("Table 1", 0.4, 57), ("Table 7", 0.09, 83), ("Table 9", 0.5, 60)]:
    lg = n * math.log10(1e-4 / w)
    tot += lg
    print(f"   {label}: {n} cells, log10(chance) = {lg:.1f}")
print(f"   all three: log10(chance) = {tot:.1f}")

print("\n7. Cells outside the recipe")
print("   Table 7 QWT7 'PWF 80% / 3.5' is printed 0.022; replay.py gives 0.0200 (see 'not reproduced' there).")
print("   Table 7 'Tab' and 'Comp' rows, and the Table 9 'Comp', 'Tab', 'QST', 'Plosses', 'QPCC*-QPCCmeas'")
print("   rows, are discrete or single numbers and are not part of any matched block.")
