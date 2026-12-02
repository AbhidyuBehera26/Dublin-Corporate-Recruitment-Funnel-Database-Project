# sensitivity_check.py
# Runs build_pipeline.py with different success rates and random seeds to see
# how much the results change. It works on a copy in a temporary folder, so
# the project data files are not changed.

import csv
import os
import shutil
import subprocess
import sys
import tempfile

base_dir = os.path.dirname(os.path.abspath(__file__))


# Make a copy of build_pipeline.py with a new seed and changed success rates
def make_copy(folder, multiplier, seed):
    with open(os.path.join(base_dir, "build_pipeline.py"), encoding="utf-8") as f:
        lines = f.readlines()

    new_lines = []
    seeds = 0
    probs = 0
    for line in lines:
        if line.strip() == "random.seed(42)":  # not the comment that mentions it
            line = line.replace("42", str(seed))
            seeds += 1

        # The rates are on lines like "shortlist_prob = 0.15"
        parts = line.split("_prob = ")
        if len(parts) == 2:
            rate = float(parts[1]) * multiplier
            rate = min(rate, 1.0)  # a rate cannot be more than 100%
            line = parts[0] + "_prob = " + str(rate) + "\n"
            probs += 1

        new_lines.append(line)

    # Stop if build_pipeline.py changed and the edits above no longer apply
    if seeds != 1 or probs != 10:
        sys.exit(f"Expected 1 seed line and 10 rate lines in build_pipeline.py, "
                 f"found {seeds} and {probs}")

    with open(os.path.join(folder, "build_pipeline.py"), "w", encoding="utf-8") as f:
        f.writelines(new_lines)


# Offer rate for applications with a match score from low up to high
def offer_rate(rows, low, high):
    total = 0
    offers = 0
    for row in rows:
        score = float(row["match_score"])
        if score >= low and score < high:
            total += 1
            if row["offer_made"] == "1":
                offers += 1
    return offers / total * 100


# Run the copy once and return the six percentages
def run_once(folder, multiplier, seed):
    make_copy(folder, multiplier, seed)
    subprocess.run([sys.executable, os.path.join(folder, "build_pipeline.py")],
                   check=True, stdout=subprocess.DEVNULL)

    with open(os.path.join(folder, "clean_applications.csv"), encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    shortlisted = 0
    interviewed = 0
    offered = 0
    for row in rows:
        if row["stage_reached"] != "applied":
            shortlisted += 1
        if row["interview_date"] != "":
            interviewed += 1
        if row["offer_made"] == "1":
            offered += 1

    total = len(rows)
    return [
        shortlisted / total * 100,
        interviewed / total * 100,
        offered / total * 100,
        offer_rate(rows, 1, 35),    # low match (no match is left out)
        offer_rate(rows, 35, 65),   # middle match
        offer_rate(rows, 65, 101)   # high match
    ]


def main():
    # The temporary folder is deleted at the end, even if a run fails
    with tempfile.TemporaryDirectory() as folder:
        shutil.copy(os.path.join(base_dir, "ie-companies.csv"), folder)

        print("Average of 30 runs (%)")
        print("              Offer rate by match score")
        print("Rates    Shortlist  Interview   Offer      Low   Middle     High")

        for multiplier in [0.8, 0.9, 1.0, 1.1, 1.2]:
            totals = [0, 0, 0, 0, 0, 0]
            for seed in range(1, 31):
                result = run_once(folder, multiplier, seed)
                for i in range(6):
                    totals[i] += result[i]

            avg = [t / 30 for t in totals]
            print(f"x {multiplier:<6}{avg[0]:10.1f}{avg[1]:11.1f}{avg[2]:8.1f}"
                  f"{avg[3]:9.1f}{avg[4]:9.1f}{avg[5]:9.1f}")


if __name__ == "__main__":
    main()
