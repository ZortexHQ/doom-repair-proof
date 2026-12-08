"""Check the historical measurements and a separate CI benchmark transcript."""
import csv
import re
from decimal import Decimal
from pathlib import Path

DATA = Path(__file__).resolve().parent / "evidence"
BATCHES = (1, 4, 16, 64, 256, 1024)
VARIANTS = ("OpenMPCC", "DOOM")
METRICS = ("pre_ms", "online_us", "pre_kb", "online_bytes", "total_kb")


def validate(rows):
    measurements = {}
    for row in rows:
        key = int(row["batch"]), row["variant"]
        if key in measurements:
            raise ValueError(f"Duplicate measurement for {key}")
        values = {name: Decimal(row[name]) for name in METRICS}
        if any(not x.is_finite() or x <= 0 for x in values.values()):
            raise ValueError(f"Invalid measurement for {key}")
        # Preprocessing and total round to 0.01 KB, online to 0.1 B.
        residual = values["total_kb"] - values["pre_kb"] - values["online_bytes"]/1000
        if abs(residual) > Decimal("0.01005"):
            raise ValueError(f"Inconsistent byte total for {key}")
        measurements[key] = values
    if set(measurements) != {(b, v) for b in BATCHES for v in VARIANTS}:
        raise ValueError("Incomplete batch or variant coverage")
    return measurements


def saving(rows, batch, metric):
    baseline = rows[batch, "OpenMPCC"][metric]
    return 100 * (1 - rows[batch, "DOOM"][metric] / baseline)


def main():
    with (DATA / "workstation.csv").open() as source:
        workstation = validate(csv.DictReader(source))
    savings = [saving(workstation, b, "online_bytes") for b in BATCHES]
    if (round(min(savings), 1), round(max(savings), 1)) != (Decimal("7.7"), Decimal("12.0")):
        raise ValueError("Historical online byte reduction disagrees with the paper")
    for batch, metric, expected in [(1, "online_us", "-0.9"), (1024, "online_us", "45.2"),
                                    (1024, "pre_ms", "22.3")]:
        if round(saving(workstation, batch, metric), 1) != Decimal(expected):
            raise ValueError(f"Historical {metric} result disagrees at batch {batch}")
    rows = []
    for line in (DATA / "linux-run.txt").read_text().splitlines():
        if re.match(r"^\s*\d+\s*\|", line):
            fields = [field.strip() for field in line.split("|")]
            if len(fields) != 7:
                raise ValueError("Unexpected benchmark row")
            rows.append(dict(zip(("batch", "variant", *METRICS), fields)))
    hosted = validate(rows)
    for key, historical in workstation.items():
        for metric in ("pre_kb", "online_bytes", "total_kb"):
            if hosted[key][metric] != historical[metric]:
                raise ValueError(f"Published communication values differ for {key}: {metric}")
    tests = (DATA / "rust-tests.txt").read_text()
    passed = re.findall(r"^test mobius_oprf::tests::(\w+) \.\.\. ok$", tests, re.M)
    if len(set(passed)) != 10 or "test result: ok. 10 passed; 0 failed;" not in tests:
        raise ValueError("Rust test transcript is incomplete")
    print("PASS Rust transcript records 10 distinct passing implementation tests")
    print("PASS Linux reproduces all reported workstation communication values")
    print("PASS both runs cover 6 batches and 2 protocols; all 24 totals reconcile")
    print("PASS workstation online byte reduction 7.7–12.0%; batch 1024 online time reduction 45.2%")
    for b in BATCHES:
        print(f"Linux batch {b}: online byte reduction {saving(hosted, b, 'online_bytes'):.1f}%")


if __name__ == "__main__":
    main()
