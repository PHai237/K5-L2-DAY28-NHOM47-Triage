"""Read ONLY the approved aggregate Markdown reports; never access pack/exports."""
from fractions import Fraction
from pathlib import Path
import re

from run_t3 import BASELINE, GROUPS


def cells(line):
    return [v.strip().replace("\\|", "|") for v in re.split(r"(?<!\\)\|", line)[1:-1]]


def fraction(cell):
    match = re.search(r"(\d+)/(\d+)", cell)
    if not match:
        raise ValueError("Missing aggregate fraction")
    numerator, denominator = map(int, match.groups())
    if denominator and not 0 <= numerator <= denominator:
        raise ValueError("Invalid aggregate recall")
    return numerator, denominator


def audit(text):
    groups = {g: {} for g in GROUPS}
    ratios = 0
    tables, current = {}, ""
    for line in text.splitlines():
        if line.startswith("## "):
            current = line[3:]
        if not line.startswith("| "):
            continue
        row = cells(line)
        tables.setdefault(current, []).append(row)
        for cell in row:
            for percent, n, d in re.findall(r"(\d+\.\d+)% \((\d+)/(\d+)\)", cell):
                n, d = int(n), int(d)
                if d == 0 or f"{float(100*Fraction(n,d)):.4f}" != percent:
                    raise ValueError("Displayed aggregate percentage differs from counts")
                ratios += 1
        for group, names in GROUPS.items():
            for name in names:
                if row[0] != f"{group}: {name}":
                    continue
                if len(row) != 5 or name in groups[group]:
                    raise ValueError("Malformed or duplicate slice row")
                a, n = fraction(row[2]); b, n2 = fraction(row[3])
                if n != n2:
                    raise ValueError("Unequal GT denominators")
                if n:
                    delta = re.search(r"Δ ([+-]?\d+\.\d+) đpt", row[4])
                    if delta is None or delta[1] != f"{float(Fraction(100*(b-a),n)):+.4f}":
                        raise ValueError("Rounded aggregate delta differs from counts")
                if n < 30 and "ÍT MẪU" not in row[4]:
                    raise ValueError("Missing small-sample warning")
                groups[group][name] = (n, a, b)
    for group, names in GROUPS.items():
        if set(groups[group]) != set(names):
            raise ValueError("Missing slice")
        if tuple(sum(r[k] for r in groups[group].values()) for k in range(3)) != BASELINE:
            raise ValueError("Slice partition does not conserve baseline")
    # Sum class rows by class number, independent of table order.
    weighted = tuple(sum(groups["Class nhãn"][f"Class {c}"][k] * (2 if c >= 4 else 1)
                         for c in range(1, 6)) for k in range(3))
    weighted_rows = [r for r in tables.get("Recall có trọng số phục vụ T6", []) if r[0].startswith("Class 1–3:")]
    if len(weighted_rows) != 1:
        raise ValueError("Missing weighted recall")
    wr = weighted_rows[0]
    wa, wn = fraction(wr[1]); wb, wn2 = fraction(wr[2])
    if (wn, wa, wb) != weighted or wn2 != wn or wr[3] != f"{float(Fraction(100*(wb-wa),wn)):+.4f}":
        raise ValueError("Weighted recall does not match class counts")
    # Aggregate temporal counts: no raw frames/track rows are read here.
    hist = [r for r in tables.get("Số track đồng thời bị lỗi", []) if r[0].startswith("sequence_")]
    if len(hist) != 10 or any(sum(map(int,r[2:7])) != int(r[10]) for r in hist):
        raise ValueError("Temporal concurrency histogram does not conserve frames")
    time = [r for r in tables.get("Lỗi theo thời gian", []) if r[0].startswith("sequence_")]
    if len(time) != 30:
        raise ValueError("Missing temporal aggregates")
    for version, tp in (("v1",5683),("v2",5438)):
        selected = [r for r in time if r[1] == version]
        totals = tuple(sum(fraction(r[3])[k] for r in selected) for k in (1,0))
        if totals != (6816,tp) or sum(int(r[4]) for r in selected) != 6816-tp:
            raise ValueError("Temporal recall or FN differs from baseline")
        if sum(int(r[6]) for r in selected) != (49 if version=="v1" else 94):
            raise ValueError("Temporal label-side ID count differs from IDSW")
    return {"groups": groups, "weighted": weighted, "ratios_checked": ratios, "temporal_rows":len(time)}


def main():
    result = audit(Path("ket-qua/slices.md").read_text(encoding="utf-8"))
    n,a,b = result["weighted"]
    print(f"PASS aggregate audit: 5 partitions; {result['ratios_checked']} percentages; 30 temporal rows; weighted v1={a}/{n}, v2={b}/{n}.")


if __name__ == "__main__":
    main()
