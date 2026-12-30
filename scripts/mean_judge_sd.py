# /// script
# requires-python = ">=3.10"
# dependencies = ["openpyxl>=3.1,<4"]
# ///
"""Recompute judge disagreement from the nine raw scores in Supplementary Data 1."""

import argparse
import csv
import math
import sys
from collections import Counter, defaultdict
from contextlib import closing
from statistics import mean, stdev

from openpyxl import load_workbook

TASKS = {f"T{i:02}" for i in range(1, 41)}
GROUPS = {"AR": 14, "MG": 6, "AR · Run 2": 1, "AR · Run 3": 1, "AR · High": 2}
LABELS = [f"{judge} round {i}" for judge in ("Sol", "DeepSeek", "Qwen") for i in range(1, 4)]


def panels(book):
    """Yield one triplet of judge means per report. Medium is already in S4."""
    for sheet, condition in (
        ("S4 Autonomous Research", "AR"),
        ("S7 Method-Guided Research", "MG"),
        ("S6 Nex Runs 2 and 3", "repeat"),
        ("S6 Reasoning Effort", "AR · High"),
    ):
        rows = iter(book[sheet].values)
        header = list(next(rows))
        prefix = "High, " if condition == "AR · High" else ""
        indices = [header.index(prefix + label) for label in LABELS]
        for row in rows:
            agent, task = row[header.index("Agent")], row[header.index("Task ID")]
            label = condition
            if condition == "repeat":
                label = f"AR · Run {row[header.index('Research run')]}"
            ratings = [row[i] for i in indices]
            if not all(isinstance(v, (int, float)) and 0 <= v <= 100 for v in ratings):
                raise ValueError(f"Invalid ratings: {agent}, {label}, {task}")
            judges = [mean(ratings[i:i + 3]) for i in (0, 3, 6)]
            score = row[header.index("High mean" if prefix else "Scientific score")]
            if not math.isclose(mean(judges), score, abs_tol=1e-8):
                raise ValueError(f"Score mismatch: {agent}, {label}, {task}")
            yield agent, label, task, judges


def summarize(book):
    groups = defaultdict(dict)
    for agent, label, task, judges in panels(book):
        tasks = groups[agent, label]
        if task in tasks:
            raise ValueError(f"Duplicate report: {agent}, {label}, {task}")
        tasks[task] = judges

    if Counter(label for _, label in groups) != GROUPS:
        raise ValueError("Unexpected experimental conditions")
    for (agent, label), tasks in groups.items():
        if tasks.keys() != TASKS:
            raise ValueError(f"Expected T01–T40 for {agent}, {label}")
        score = mean(mean(x) for x in tasks.values())
        mean_sd = mean(stdev(x) for x in tasks.values())
        yield agent, label, len(tasks), score, mean_sd


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("workbook", help="Path to Supplementary Data 1 (.xlsx)")
    args = parser.parse_args()
    with closing(load_workbook(args.workbook, read_only=True, data_only=True)) as book:
        rows = sorted(summarize(book), key=lambda x: (list(GROUPS).index(x[1]), -x[3]))
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["Agent", "Condition", "Tasks", "Mean score", "Mean judge SD"])
    for agent, label, count, score, sd in rows:
        writer.writerow([agent, label, count, f"{score:.8f}", f"{sd:.8f}"])
