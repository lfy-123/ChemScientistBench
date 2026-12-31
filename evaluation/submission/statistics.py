"""Unrounded task-level judge panels and review workbook."""
from statistics import mean, stdev

from . import JUDGES, ROUNDS


def summarize(run, criterion=None):
    values, means = [], []
    for model in JUDGES:
        scores = []
        for slot in range(1, ROUNDS + 1):
            row = run["rounds"][model].get(slot)
            value = None
            if row:
                value = row["score"] if criterion is None else next(
                    c["score"] for c in row["criteria"] if c["id"] == criterion)
                scores.append(value)
            values.append(value)
        means.append(mean(scores) if scores else None)
    complete = None not in values
    return dict(values=values, judge_means=means, score=mean(means) if complete else None,
                judge_sd=stdev(means) if complete else None, count=sum(v is not None for v in values))


def aggregate(tasks, eligible):
    return dict(score=mean(t["panel"]["score"] for t in tasks) if eligible else None,
                mean_judge_sd=mean(t["panel"]["judge_sd"] for t in tasks) if eligible else None)


def workbook(file, data):
    from openpyxl import Workbook
    from openpyxl.styles import Font, PatternFill
    from openpyxl.utils import get_column_letter

    book = Workbook()
    book.remove(book.active)
    tasks = data["tasks"]
    def table(name, headers, rows):
        sh = book.create_sheet(name)
        sh.append(headers)
        for row in rows:
            sh.append(row)
        for col in sh.columns:
            width = min(68, max(13, max(len(str(c.value or "")) for c in col) + 3))
            sh.column_dimensions[get_column_letter(col[0].column)].width = width
            for c in col:
                if c.data_type == "f":
                    c.data_type = "s"
                if c.row == 1:
                    c.fill = PatternFill("solid", fgColor="16374C")
                    c.font = Font(color="FFFFFF", bold=True)
                elif isinstance(c.value, float):
                    c.number_format = "0.00"
        sh.freeze_panes = "B2"
        sh.auto_filter.ref = sh.dimensions

    table("Overview", ["Field", "Value"], [
        ["Schema", data["schema"]], ["Status", data["status"]],
        ["Tasks", len(tasks)], ["Complete panels", sum(t["panel"]["count"] == 9 for t in tasks)],
        ["Scientific score", data["score"]], ["Mean Judge SD", data["mean_judge_sd"]],
        *[["Judge " + str(i), m] for i, m in enumerate(JUDGES, 1)],
        *[[key, ", ".join(sorted({str(t["config"][key]) for t in tasks}))] for key in tasks[0]["config"]]])
    table("Task Scores", ["Task", "Run", "State", "Original (reference only)", "Rounds", "Score", "Judge SD", "Task version"],
          ([t["task"], t["run_id"], t["status"], t.get("original_score"), t["panel"]["count"], t["panel"]["score"],
            t["panel"]["judge_sd"], t["task_package_content_sha256"]] for t in tasks))
    header = [f"{m} R{n}" for m in JUDGES for n in range(1, ROUNDS + 1)]
    header += [m + " mean" for m in JUDGES] + ["Score", "Judge SD"]
    def row(panel):
        return [*panel["values"], *panel["judge_means"], panel["score"], panel["judge_sd"]]
    table("Judge Scores", ["Task", "Run", *header],
          ([t["task"], t["run_id"], *row(t["panel"])] for t in tasks))
    table("Criterion Scores", ["Task", "Run", "Criterion", "Max", *header],
          ([t["task"], t["run_id"], k, t["maxima"][k], *row(v)]
           for t in tasks for k, v in t["criteria"].items()))
    table("Resource Usage", ["Task", "Run", "Time (s)", "Calls", "Jobs", "Failed jobs", "Tokens"],
          ([t["task"], t["run_id"], (u["time"] or {}).get("used_seconds"), u["calls"], u["jobs"],
            u["failed_jobs"], (u["tokens"].get("tokens") or {}).get("total")]
           for t in tasks for u in [t["usage"]]))
    table("Validation", ["Type", "Finding"], [["Blocking", x] for x in data["issues"]] +
          [[t["task"], f"{e['model']} #{e['number']}: {e['reason']}"] for t in tasks for e in t["excluded"]])
    book.save(file)
