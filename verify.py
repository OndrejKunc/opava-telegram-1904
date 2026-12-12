"""Reproduce the Opava results locally. Python 3.10+ and the standard library."""
import argparse
from collections import Counter
import csv
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"

TESTS = [
    ("grid", [], ["cap 2 candidate tuples 23786672 accepted tuples 2",
                  "cap None candidate tuples 23786672 accepted tuples 20"]),
    ("ablation", [], ["1904 only, omit None accepted 20 ",
                      "1904 only, omit None accepted 2 ", "lost with comparison []"]),
    ("challenge", [], ["literal False 0", "literal True 0",
                       "distinct fixed witness tatraháza 2 1"]),
    ("check_shared", [], ["5 4 6720", "8 2 40320", "2 / 1440"]),
    ("verify_trip", ["data/target.txt", "data/comparison.txt"],
     ["1915 prefix fits 17 366 values ['de']", "['kider', 'kinder']", "Including von 30"]),
    ("verify_request", [], ["ersuche um sofortigen bericht compatible: True",
                            "ersuche um unauffällige überwachung compatible: True"]),
    ("consistency", [], ["with 522=von: 4 fits, all mit|fünf|seiner",
                         "distinct: True mit seinen fünf kindern 0",
                         "um|bericht|thun", "um|vorsorge|thun"]),
    ("word_order", [], ["Last group before second und: 779", "discard 607",
                        "If 607=en: gleichentags reisen 1648 ['überwachen']"]),
    ("numbering", [], ["384000 coefficient triples; 0 cyclic fits",
                       "Lexicographic leading digit, letters / all: [] []"]),
    ("predict", ["data/comparison.txt"], ["occupied slots 6 of 28"]),
]


def table(name):
    with (DATA / name).open(encoding="utf-8") as file:
        return list(csv.DictReader(file, delimiter="\t"))


def check_data():
    from src.unanchored import align, gloss_words
    target, comparison = [(DATA / filename).read_text(encoding="utf-8").split()
                          for filename in ("target.txt", "comparison.txt")]
    counts = Counter(target + comparison)
    rows = table("reading.tsv")
    assert [row["original"] for row in rows] == target
    key = {}
    number = 0
    for i, row in enumerate(rows, 1):
        assert int(row["token"]) == i
        code = row["original"]
        value = row["example_fragment"]
        if code.isdigit():
            number += 1
            assert len(code) == 3 and int(row["numeric_position"]) == number
            assert int(row["occurrences_in_both"]) == counts[code]
            if value != "-":
                assert key.setdefault(code, value) == value
        else:
            assert row["interpretation"] == "plain" and value == code
    assert number == 52 and len(comparison) == 28
    main = [row for row in rows if row["interpretation"] not in
            {"unknown", "plain", "provisional"}]
    assert len(main) == 30
    assert sum(counts[r["original"]] == 1 for r in main) == 10
    predictions = table("predictions.tsv")
    assert {r["code"]: r["fragment"] for r in predictions} == {
        c: key[c] for c in set(target) & set(comparison)
    }
    assert len(set(key.values())) == len(key)
    assert next(align(comparison, gloss_words(False, "reis"), key, True, True), None)
    print("PASS  transcriptions and annotated reading")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verbose", action="store_true", help="Print all intermediate results")
    args = parser.parse_args()
    if not __debug__ or sys.version_info < (3, 10):
        sys.exit("Use Python 3.10 or later with assertions enabled.")
    check_data()
    for test, inputs, checks in TESTS:
        command = [sys.executable, "-B", "-X", "utf8", f"src/{test}.py", *inputs]
        result = subprocess.check_output(command, cwd=ROOT, encoding="utf-8")
        if args.verbose:
            print(result)
        for expected in checks:
            if expected not in result:
                raise RuntimeError(f"{test} missing expected result {expected!r}")
        print(f"PASS  {test}")


if __name__ == "__main__":
    main()
