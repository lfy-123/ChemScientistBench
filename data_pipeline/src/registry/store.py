from __future__ import annotations

import json
import sqlite3
import tempfile
import threading
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterable

class ScreeningRegistry:
    """Persistent screening decisions and provenance for local documents."""

    def __init__(
        self,
        database: str | Path,
        *,
        export_jsonl: str | Path | None = None,
        enabled: bool = True,
    ) -> None:
        self.database = Path(database).expanduser()
        self.export_path = Path(export_jsonl).expanduser() if export_jsonl else None
        self.enabled = bool(enabled)
        self._lock = threading.RLock()
        if self.enabled:
            self.database.parent.mkdir(parents=True, exist_ok=True)
            self._initialize()

    @classmethod
    def from_config(cls, config: dict[str, Any]) -> ScreeningRegistry:
        return cls(
            config["database"],
            export_jsonl=config.get("export_jsonl"),
            enabled=bool(config.get("enabled", True)),
        )

    def start_run(
        self,
        *,
        run_id: str,
        workspace: str | Path,
        config_path: str | Path,
        config_hash: str,
    ) -> None:
        if not self.enabled:
            return
        now = _now()
        with self._transaction() as connection:
            connection.execute(
                """
                INSERT INTO runs(run_id, workspace, config_path, config_hash, status, started_at, updated_at)
                VALUES (?, ?, ?, ?, 'running', ?, ?)
                ON CONFLICT(run_id) DO UPDATE SET
                    workspace=excluded.workspace,
                    config_path=excluded.config_path,
                    config_hash=excluded.config_hash,
                    status='running',
                    updated_at=excluded.updated_at
                """,
                (run_id, str(workspace), str(config_path), config_hash, now, now),
            )

    def register_document_sources(self, *, run_id: str, documents: Iterable[dict[str, Any]]) -> None:
        """Track the original local files, including SI and deduplicated paper IDs."""
        if not self.enabled:
            return
        with self._transaction() as connection:
            connection.execute("DELETE FROM paper_sources WHERE run_id=?", (run_id,))
            connection.executemany(
                """
                INSERT INTO paper_sources(run_id, source_paper_id, canonical_paper_id,
                                          source_path, document_role, sha256)
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                ((run_id, row.get("source_paper_id") or row["paper_id"], row["paper_id"],
                  row["source_path"], row.get("document_role"), row.get("sha256"))
                 for row in documents if row.get("source_path")),
            )

    def record_stage_results(
        self,
        *,
        run_id: str,
        stage: str,
        rows: Iterable[dict[str, Any]],
    ) -> dict[str, int]:
        if not self.enabled:
            return {"recorded": 0}
        now = _now()
        count = 0
        with self._transaction() as connection:
            for row in rows:
                if not row.get("paper_id"):
                    continue
                self._upsert_paper(connection, str(row["paper_id"]), row, now)
                self._upsert_stage_result(connection, run_id=run_id, stage=stage, row=row, now=now)
                count += 1
        return {"recorded": count}

    def finish_run(self, *, run_id: str, status: str) -> dict[str, Any]:
        if not self.enabled:
            return {"enabled": False}
        with self._transaction() as connection:
            connection.execute(
                "UPDATE runs SET status=?, updated_at=? WHERE run_id=?",
                (status, _now(), run_id),
            )
        if self.export_path:
            self.export_jsonl(self.export_path)
        return self.run_summary(run_id)

    def run_summary(self, run_id: str) -> dict[str, Any]:
        if not self.enabled:
            return {"enabled": False}
        with self._connect() as connection:
            stages = {
                row["stage"]: {"papers": row["papers"], "passed": row["passed"]}
                for row in connection.execute(
                    """
                    SELECT stage, COUNT(DISTINCT paper_id) AS papers,
                           SUM(CASE WHEN passed=1 THEN 1 ELSE 0 END) AS passed
                    FROM stage_results WHERE run_id=? GROUP BY stage ORDER BY stage
                    """,
                    (run_id,),
                )
            }
            sources = connection.execute(
                "SELECT COUNT(*) FROM paper_sources WHERE run_id=?", (run_id,)
            ).fetchone()[0]
        return {
            "enabled": True,
            "database": str(self.database),
            "stages": stages,
            "source_documents": sources,
        }

    def export_jsonl(self, path: str | Path) -> int:
        target = Path(path).expanduser()
        target.parent.mkdir(parents=True, exist_ok=True)
        temporary = None
        count = 0
        try:
            # Keep only one paper's decoded history in memory. Large cohorts
            # otherwise retain several gigabytes before writing the first line.
            with self._connect() as connection, tempfile.NamedTemporaryFile(
                mode="w", encoding="utf-8", dir=target.parent, buffering=64 * 1024,
                prefix=f".{target.name}.", suffix=".tmp", delete=False,
            ) as output:
                temporary = Path(output.name)
                keys = connection.execute(
                    "SELECT DISTINCT run_id, paper_id FROM stage_results ORDER BY run_id, paper_id"
                )
                for key in keys:
                    run_id, paper_id = key["run_id"], key["paper_id"]
                    paper = connection.execute(
                        "SELECT * FROM papers WHERE paper_id=?", (paper_id,)
                    ).fetchone()
                    sources = connection.execute(
                        """
                        SELECT * FROM paper_sources
                        WHERE run_id=? AND canonical_paper_id=? ORDER BY source_paper_id, source_path
                        """,
                        (run_id, paper_id),
                    ).fetchall()
                    stage_rows = connection.execute(
                        """
                        SELECT stage, record_id, decision, passed, processing_status, result_json,
                               recorded_at
                        FROM stage_results WHERE run_id=? AND paper_id=?
                        ORDER BY stage, record_id
                        """,
                        (run_id, paper_id),
                    ).fetchall()
                    stages: dict[str, list[dict[str, Any]]] = {}
                    for stage_row in stage_rows:
                        stages.setdefault(stage_row["stage"], []).append(
                            {
                                "record_id": stage_row["record_id"],
                                "decision": stage_row["decision"],
                                "passed": bool(stage_row["passed"]),
                                "processing_status": stage_row["processing_status"],
                                "recorded_at": stage_row["recorded_at"],
                                "result": json.loads(stage_row["result_json"]),
                            }
                        )
                    row = {
                        "run_id": run_id,
                        "paper_id": paper_id,
                        "paper": dict(paper) if paper else {},
                        "sources": [dict(source) for source in sources],
                        "stages": stages,
                    }
                    output.write(_json(row) + "\n")
                    count += 1
            temporary.replace(target)
            return count
        finally:
            if temporary is not None:
                temporary.unlink(missing_ok=True)

    def _initialize(self) -> None:
        with self._transaction() as connection:
            connection.executescript(
                """
                CREATE TABLE IF NOT EXISTS runs(
                    run_id TEXT PRIMARY KEY,
                    workspace TEXT NOT NULL,
                    config_path TEXT NOT NULL,
                    config_hash TEXT NOT NULL,
                    status TEXT NOT NULL,
                    started_at TEXT NOT NULL,
                    updated_at TEXT NOT NULL
                );
                CREATE TABLE IF NOT EXISTS papers(
                    paper_id TEXT PRIMARY KEY,
                    doi TEXT,
                    title TEXT,
                    journal_name TEXT,
                    article_url TEXT,
                    metadata_json TEXT NOT NULL,
                    updated_at TEXT NOT NULL
                );
                CREATE TABLE IF NOT EXISTS paper_sources(
                    run_id TEXT NOT NULL,
                    source_paper_id TEXT NOT NULL,
                    canonical_paper_id TEXT NOT NULL,
                    source_path TEXT NOT NULL,
                    document_role TEXT,
                    sha256 TEXT,
                    PRIMARY KEY(run_id, source_paper_id, source_path)
                );
                CREATE INDEX IF NOT EXISTS paper_sources_canonical_idx
                    ON paper_sources(run_id, canonical_paper_id);
                CREATE TABLE IF NOT EXISTS stage_results(
                    run_id TEXT NOT NULL,
                    paper_id TEXT NOT NULL,
                    stage TEXT NOT NULL,
                    record_id TEXT NOT NULL,
                    decision TEXT NOT NULL,
                    passed INTEGER NOT NULL,
                    processing_status TEXT,
                    result_json TEXT NOT NULL,
                    recorded_at TEXT NOT NULL,
                    PRIMARY KEY(run_id, paper_id, stage, record_id)
                );
                CREATE INDEX IF NOT EXISTS stage_results_lookup_idx
                    ON stage_results(run_id, stage, decision, passed);
                """
            )

    def _upsert_paper(self, connection, paper_id, row, now) -> None:
        connection.execute(
            """
            INSERT INTO papers(
                paper_id, doi, title, journal_name, article_url, metadata_json, updated_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?)
            ON CONFLICT(paper_id) DO UPDATE SET
                doi=COALESCE(excluded.doi, papers.doi),
                title=COALESCE(excluded.title, papers.title),
                journal_name=COALESCE(excluded.journal_name, papers.journal_name),
                article_url=COALESCE(excluded.article_url, papers.article_url),
                metadata_json=excluded.metadata_json,
                updated_at=excluded.updated_at
            """,
            (
                paper_id,
                row.get("doi"),
                row.get("title"),
                row.get("journal_name"),
                row.get("article_url"),
                _json(_paper_metadata(row)),
                now,
            ),
        )

    def _upsert_stage_result(self, connection, *, run_id, stage, row, now) -> None:
        paper_id = str(row["paper_id"])
        record_id = str(
            row.get("task_pair_id") or row.get("candidate_id") or row.get("record_id") or paper_id
        )
        connection.execute(
            """
            INSERT INTO stage_results(
                run_id, paper_id, stage, record_id, decision, passed,
                processing_status, result_json, recorded_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            ON CONFLICT(run_id, paper_id, stage, record_id) DO UPDATE SET
                decision=excluded.decision,
                passed=excluded.passed,
                processing_status=excluded.processing_status,
                result_json=excluded.result_json,
                recorded_at=excluded.recorded_at
            """,
            (
                run_id,
                paper_id,
                stage,
                record_id,
                str(row.get("decision") or "missing"),
                int(_passed(row)),
                row.get("processing_status"),
                _json(row),
                now,
            ),
        )

    def _connect(self) -> sqlite3.Connection:
        connection = sqlite3.connect(self.database, timeout=60)
        connection.row_factory = sqlite3.Row
        connection.execute("PRAGMA foreign_keys=ON")
        connection.execute("PRAGMA busy_timeout=60000")
        connection.execute("PRAGMA journal_mode=DELETE")
        connection.execute("PRAGMA synchronous=FULL")
        return connection

    def _transaction(self):
        return _Transaction(self)


class _Transaction:
    def __init__(self, registry: ScreeningRegistry) -> None:
        self.registry = registry
        self.connection: sqlite3.Connection | None = None

    def __enter__(self) -> sqlite3.Connection:
        self.registry._lock.acquire()
        self.connection = self.registry._connect()
        self.connection.execute("BEGIN IMMEDIATE")
        return self.connection

    def __exit__(self, exc_type, exc, traceback) -> None:
        assert self.connection is not None
        try:
            if exc_type is None:
                self.connection.commit()
            else:
                self.connection.rollback()
        finally:
            self.connection.close()
            self.registry._lock.release()


def _passed(row: dict[str, Any]) -> bool:
    if "passed" in row:
        return bool(row.get("passed"))
    return str(row.get("decision") or "").casefold() in {"pass", "passed"}


def _paper_metadata(row: dict[str, Any]) -> dict[str, Any]:
    keys = (
        "doi",
        "title",
        "journal_name",
        "article_url",
        "dataset",
        "source_record",
        "toolbox_profile_id",
        "toolbox_catalog_hash",
    )
    return {key: row.get(key) for key in keys if row.get(key) is not None}


def _json(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, default=str)


def _now() -> str:
    return datetime.now(timezone.utc).isoformat()
