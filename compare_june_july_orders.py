"""Run with the Iowa source CSV ZIP as the argument. Writes the comparison to stdout."""
import argparse
import csv
import io
import sys
import zipfile
from collections import Counter, defaultdict

from build_market_data import family


def compare(archive):
    totals = defaultdict(Counter)
    with zipfile.ZipFile(archive) as bundle:
        [entry] = [name for name in bundle.namelist() if name.lower().endswith(".csv")]
        with io.TextIOWrapper(bundle.open(entry), encoding="utf-8-sig", newline="") as source:
            for row in csv.DictReader(source):
                month = row["date"][:7]
                if month in ("2021-06", "2021-07"):
                    totals[family(row["category_name"])][month] += int(row["bottles_sold"])
    return totals


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive")
    totals = compare(parser.parse_args().archive)
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["Spirits group", "June bottles", "July bottles", "Bottle change", "Percent change"])
    for group, months in sorted(totals.items()):
        june, july = months["2021-06"], months["2021-07"]
        delta = july - june
        writer.writerow([group, june, july, delta, round(100 * delta / june, 2) if june else ""])
