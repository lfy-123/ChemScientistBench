from __future__ import annotations

import logging

LOGGER_NAME = "chem_pipeline"



def pipeline_logger() -> logging.Logger:
    return logging.getLogger(LOGGER_NAME)


def log_progress(
    stage: str,
    current: int,
    total: int,
    label: str = "",
    *,
    status: str | None = None,
) -> None:
    total = max(total, 1)
    current = min(max(current, 0), total)
    width = 30
    filled = round(width * current / total)
    bar = "#" * filled + "-" * (width - filled)
    percent = 100.0 * current / total
    suffix = f" | status={status}" if status else ""
    pipeline_logger().info(
        "PROGRESS | %s | [%s] %d/%d %5.1f%% | %s%s",
        stage,
        bar,
        current,
        total,
        percent,
        label,
        suffix,
    )
