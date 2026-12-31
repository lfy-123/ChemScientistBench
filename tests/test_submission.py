"""Offline checks. No judge endpoint or real workspaces required."""
from unittest.mock import patch
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from zipfile import ZipFile
import hashlib

from evaluation.submission import JUDGES
from evaluation.submission.__main__ import plan
from evaluation.submission.archive import package, verify, text_chunks
from evaluation.submission.scanner import catalog, collect_rounds, read, scan
from evaluation.settings import TASKS_DIR
from evaluation.submission.statistics import aggregate, summarize
from evaluation.submission.validation import problems, reject_reason


def sample():
    run = dict(task="T01", run_id="AR-unit", paper_id="sample", task_type="autonomous_research",
               task_package_content_sha256="a" * 64, submission_sha256="b" * 64,
               current_package=True, issues=[], config={"model": "test", "effort": "medium"},
               status="completed", usage=dict(calls=3, jobs=2, failed_jobs=0, time={}, tokens={}),
               workspace=Path("/nonexistent/AR-unit"), excluded=[], maxima={"a": 100})
    slots = {}
    for judge, scores in zip(JUDGES, ((0, 30, 30), (40, 40, 40), (50, 60, 70))):
        slots[judge] = {}
        for n, score in enumerate(scores, 1):
            keys = ("run_id", "task_type", "paper_id", "submission_sha256", "task_package_content_sha256")
            slots[judge][n] = dict({k: run[k] for k in keys}, round=n, judge_model=judge, status="scored",
                                   score_id=f"{judge}-{n}", submission_status="valid", score=score,
                                   score_max=100, criteria=[dict(id="a", score=score, max_score=100)])
    return dict(run, rounds=slots)


class SubmissionTests(TestCase):
    def test_isolate_mode_before_loading_unrelated_runs(self):
        with TemporaryDirectory() as folder, patch("evaluation.submission.scanner.inspect") as inspect:
            for run in ("AR-1", "MG-1"):
                (Path(folder) / run).mkdir()
            inspect.return_value = {"task": "T01", "task_type": "autonomous_research"}
            self.assertEqual(len(scan(folder, mode="ar")), 1)
            self.assertEqual(inspect.call_args.args[0].name, "AR-1")
            with self.assertRaisesRegex(ValueError, "not found"):
                scan(folder, ["MG-1"], mode="ar")
            with self.assertRaisesRegex(ValueError, "disagree"):
                scan(folder, mode="mg")

    def test_no_excel_required_and_issue_fingerprint(self):
        with TemporaryDirectory() as folder, patch.dict("sys.modules", {"openpyxl": None}):
            out = package([sample()], [], Path(folder) / "bundle", scores_only=True)
            self.assertFalse((out / "results.xlsx").exists())
            fingerprint = hashlib.sha256((out / "results.json").read_bytes()).hexdigest()
            with patch("evaluation.submission.scanner.catalog", return_value={"sample": "T01"}):
                self.assertEqual(verify(out / "submission.zip", results_sha256=fingerprint)["rounds"], 9)
                with self.assertRaisesRegex(ValueError, "SHA-256"):
                    verify(out / "submission.zip", results_sha256="0" * 64)

    def test_multipart_transport_and_limits(self):
        from evaluation.submission.transport import assembled, part_count, split_archive
        self.assertEqual([part_count(n) for n in (25_000_000, 25_000_001, 48_000_000, 48_000_001,
                                                  72_000_000, 72_000_001, 96_000_000)], [1, 2, 2, 3, 3, 4, 4])
        self.assertEqual(part_count(96_000_001), 0)
        self.assertEqual(part_count(512_000_000), 0)
        with self.assertRaisesRegex(ValueError, "512 MB"):
            part_count(512_000_001)
        with TemporaryDirectory() as folder:
            root = Path(folder)
            archive = root / "submission.zip"
            with ZipFile(archive, "w") as src:
                src.writestr("results.json", '{"upload_parts":3}')
                src.writestr("test", b"demo" * 860)
            split_archive(archive, 3)
            first, second, third = sorted((root / "upload").iterdir())
            with assembled(first) as restored:
                self.assertEqual(archive.read_bytes(), restored.read_bytes())
            self.assertFalse(restored.exists())
            second.unlink()
            with self.assertRaisesRegex(ValueError, "Missing ZIP part"):
                with assembled(first):
                    self.fail()
            second.write_bytes(third.read_bytes())
            with self.assertRaisesRegex(ValueError, "Mismatched ZIP part"):
                with assembled(first):
                    self.fail()
            with self.assertRaisesRegex(ValueError, "first part"):
                with assembled(third):
                    self.fail()

    def test_three_separate_endpoints(self):
        import os
        from evaluation.submission.scoring import connection
        with patch.dict(os.environ, {}, clear=True):
            for i, field in enumerate(("GPT", "DEEPSEEK", "QWEN")):
                url = f"https://judge-{i}.example.org/v1"
                with self.assertRaises(ValueError):
                    connection(JUDGES[i])
                os.environ[f"CSB_JUDGE_{field}_API_KEY"] = f"test-{i}"
                os.environ[f"CSB_JUDGE_{field}_API_URL"] = url
            for i, name in enumerate(JUDGES):
                self.assertEqual(connection(name), (f"https://judge-{i}.example.org/v1", f"test-{i}"))

    def test_text_redaction_at_buffer_boundary(self):
        from io import BytesIO
        numeric = b"1.3 2.5 3.9\n" * 87000
        secret = b"private-value-123"
        original = numeric + b" " * (2**20 - len(numeric) - 4) + b'{"api_key":"' + secret + b'"}\n'
        actual = b"".join(text_chunks(BytesIO(original)))
        self.assertNotIn(secret, actual)
        self.assertTrue(actual.startswith(numeric))

    def test_synthetic_full_submission_uses_real_rubrics(self):
        """Exercise the on-disk contract without running or uploading any real agent."""
        tasks = []
        for paper, tid in catalog().items():
            run = sample()
            pkg = TASKS_DIR / run["task_type"] / paper
            spec = read(pkg / "evaluation/scoring_rules.json")
            run.update(paper_id=paper, task=tid, run_id="AR-test-" + tid,
                       task_package_content_sha256=read(pkg / "package_manifest.json")["package_content_sha256"])
            run["maxima"] = {x["id"]: x["max_score"] for x in spec["scientific_rubric"]}
            run["config"]["mode"] = run["task_type"]
            run["config"]["framework"] = "claude"
            for slots in run["rounds"].values():
                for row in slots.values():
                    row.update({key: run[key] for key in ("paper_id", "run_id", "task_package_content_sha256")})
                    row["criteria"] = [dict(id=k, max_score=v, score=row["score"] * v / 100)
                                       for k, v in run["maxima"].items()]
            tasks.append(run)

        def test_files(payload, r, prefix):
            payload.write(prefix + "report/report.md", [b"test"])
            payload.write(prefix + "trajectory.jsonl", [b'{}\n'] * 3)
            payload.data(prefix + "report/results.json", {"scientific_response": "test"})
            payload.data(prefix + "visuals.json", {"frames": [], "figures": []})
            return dict(files=4, calls=3, jobs=2, frames=0, figures=0)

        with TemporaryDirectory() as d, patch("evaluation.submission.archive.evidence", test_files):
            dest = Path(d) / "out"
            package(tasks, problems(tasks, catalog().values()), dest, strict=True)
            result = verify(dest / "submission.zip")
            self.assertEqual((result["status"], result["tasks"], result["rounds"]),
                             ("ready_for_review", 40, 360))
            self.assertEqual(read(dest / "results.json")["mean_judge_sd"], 20)
            self.assertEqual(sum(len(t["maxima"]) for t in tasks), 280)
            with ZipFile(dest / "submission.zip") as z:
                self.assertEqual(z.read("results.json"), (dest / "results.json").read_bytes())
                self.assertNotIn("results.xlsx", z.namelist())
            with patch("evaluation.submission.archive.MAX_ARCHIVE", 100):
                with self.assertRaisesRegex(ValueError, "512 MB"):
                    verify(dest / "submission.zip")
            with patch("evaluation.submission.archive.part_count", return_value=2):
                pair = package(tasks, [], Path(d) / "multi", strict=True)
            fingerprint = hashlib.sha256((pair / "results.json").read_bytes()).hexdigest()
            first = pair / "upload/submission-01.zip"
            self.assertEqual(verify(first, results_sha256=fingerprint)["rounds"], 360)
            self.assertEqual(read(pair / "results.json")["upload_parts"], 2)
            with self.assertRaisesRegex(ValueError, "SHA-256"):
                verify(first, results_sha256="1" * 64)
            with patch("evaluation.submission.archive.part_count", return_value=0):
                linked = package(tasks, [], Path(d) / "linked", strict=True)
            self.assertFalse((linked / "upload").exists())
            self.assertEqual(read(linked / "results.json")["upload_parts"], 0)
            with ZipFile(linked / "submission.zip") as z:
                self.assertEqual(z.read("results.json"), (linked / "results.json").read_bytes())
            copy = package(tasks, [], Path(d) / "copy", reuse_evidence=dest / "submission.zip")
            self.assertEqual(verify(copy / "submission.zip")["status"], "draft")

    def test_website_package_omits_raw_files_and_binds_public_data(self):
        with TemporaryDirectory() as folder, patch("evaluation.submission.archive.submission_hash",
                                                  return_value="b" * 64):
            r = sample()
            root = Path(folder)
            p = root / r["run_id"]
            r["workspace"] = p
            for sub in ("outputs", "report", "logs"):
                (p / sub).mkdir(parents=True)
            (p / "outputs/input.gbw").write_bytes(b"private")
            (p / "report/report.md").write_text("public report")
            (p / "report/results.json").write_text('{"geometry":"outputs/test.xyz"}')
            (p / "outputs/test.xyz").write_text("2\nprivate\nC 1 0 0\nO 0 0 0\n")
            row = dict(tool="compute", run_id=r["run_id"], arguments="private", result_preview="private")
            (p / "logs/_tool_trace.jsonl").write_text("".join(
                json.dumps(dict(row, sequence=i)) + "\n" for i in range(3)))
            dest = package([r], ["partial"], root / "out")
            with ZipFile(dest / "submission.zip") as src, ZipFile(root / "edited.zip", "w") as dst:
                manifest = json.loads(src.read("manifest.json"))
                key = next(n for n in src.namelist() if n.endswith("/visuals.json"))
                self.assertEqual(json.loads(src.read(key))["frames"][0]["atoms"][1], ["O", 0, 0, 0])
                for name in manifest["files"]:
                    data = src.read(name)
                    self.assertNotIn(b"private", data)
                    if name.endswith("/report.md"):
                        data = b"edited report"
                        manifest["files"][name] = dict(bytes=len(data), sha256=hashlib.sha256(data).hexdigest())
                    dst.writestr(name, data)
                dst.writestr("manifest.json", json.dumps(manifest))
            with patch("evaluation.submission.scanner.catalog", return_value={"sample": "T01"}):
                with self.assertRaisesRegex(ValueError, "contents do not match"):
                    verify(root / "edited.zip")

    def test_nine_observations_and_missing_zero(self):
        run = sample()
        result = summarize(run)
        self.assertEqual(result["judge_means"], [20, 40, 60])
        self.assertEqual(result["score"], 40)
        self.assertEqual(result["judge_sd"], 20)
        self.assertEqual(summarize(run, "a"), result)
        self.assertFalse(plan([run]))
        del run["rounds"][JUDGES[0]][1]
        self.assertIsNone(summarize(run)["score"])
        self.assertEqual([j[3:5] for j in plan([run])], [(JUDGES[0], 1)])
        run["issues"].append("not_finished")
        self.assertFalse(plan([run]))

    def test_mismatches_and_nonfinite_values(self):
        run = sample()
        row = run["rounds"][JUDGES[0]][1]
        self.assertIsNone(reject_reason(row, run, JUDGES[0]))
        for key, value in (("score", 1), ("score", float("nan")), ("submission_sha256", None),
                           ("run_id", "other"), ("task_package_content_sha256", "c" * 64),
                           ("status", "judge_error"), ("criteria", row["criteria"] * 2)):
            self.assertTrue(reject_reason(dict(row, **{key: value}), run, JUDGES[0]), key)

    def test_one_mode_forty_tasks_and_mean_sd(self):
        ids = [f"T{i:02}" for i in range(1, 41)]
        batch = [dict(sample(), task=i, run_id="run-" + i) for i in ids]
        self.assertEqual(problems(batch, ids), [])
        panels = [{"panel": dict(score=60, judge_sd=1)}] * 20 + [{"panel": dict(score=40, judge_sd=9)}] * 20
        self.assertEqual(aggregate(panels, True), {"score": 50, "mean_judge_sd": 5})
        self.assertTrue(problems(batch[1:], ids))
        self.assertTrue(problems(batch + batch[:1], ids))
        batch[1]["config"]["effort"] = "high"
        self.assertTrue(problems(batch, ids))
        batch[1]["config"]["effort"] = "medium"
        batch[0]["current_package"] = False
        self.assertTrue(problems(batch, ids))

    def test_round_eligibility_and_archive_verification(self):
        run = sample()
        with TemporaryDirectory() as d:
            dest = Path(d) / "out"
            p = Path(d) / "AR-unit"
            j = p / "scores" / JUDGES[0]
            j.mkdir(parents=True)
            row = run["rounds"][JUDGES[0]][1]
            for n, record in enumerate((row, row, dict(row, submission_sha256=None)), 1):
                (j / f"round_{n:02}.json").write_text(json.dumps(dict(record, round=n)))
            run["rounds"] = {m: {} for m in JUDGES}
            collect_rounds(p, run)
            self.assertEqual(summarize(run)["count"], 1)
            self.assertEqual([x["reason"] for x in run["excluded"]],
                             ["duplicate_round", "legacy_missing_submission_hash"])
            package([run], ["partial"], dest, scores_only=True)
            with patch("evaluation.submission.scanner.catalog", return_value={"sample": "T01"}):
                self.assertEqual(verify(dest / "submission.zip")["rounds"], 1)
                with ZipFile(dest / "submission.zip") as source, ZipFile(dest / "tamper.zip", "w") as edited:
                    for name in source.namelist():
                        data = source.read(name)
                        edited.writestr(name, data.replace(b'"count":1', b'"count":2', 1)
                                        if name == "results.json" else data)
                with self.assertRaisesRegex(ValueError, "checksum"):
                    verify(dest / "tamper.zip")

    def test_draft_and_strict(self):
        run = sample()
        with TemporaryDirectory() as d:
            dest = Path(d) / "out"
            with self.assertRaises(ValueError):
                package([run], ["missing tasks"], dest, strict=True)
            self.assertFalse(dest.exists())
            package([run], ["missing tasks"], dest, scores_only=True)
            with ZipFile(dest / "submission.zip") as z:
                self.assertIsNone(json.loads(z.read("results.json"))["score"])
                self.assertEqual(len([name for name in z.namelist() if "/round_" in name]), 9)
                for name, member in json.loads(z.read("manifest.json"))["files"].items():
                    self.assertEqual(hashlib.sha256(z.read(name)).hexdigest(), member["sha256"])
            with self.assertRaises(ValueError):
                package([run], [], dest, scores_only=True)
