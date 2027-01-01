"""CSV input/output and validation for OS_SCH_03 Priority Scheduling."""

from __future__ import annotations

import csv
from pathlib import Path
from typing import Iterable, Tuple

from .models import GanttSegment, Process

REQUIRED_INPUT_COLUMNS = ("pid", "arrival_time", "burst_time", "priority")
RESULT_COLUMNS = (
    "pid",
    "arrival_time",
    "burst_time",
    "priority",
    "start_time",
    "completion_time",
    "waiting_time",
    "turnaround_time",
    "response_time",
)
GANTT_COLUMNS = ("pid", "start_time", "end_time", "duration", "priority", "is_idle")


class CSVValidationError(ValueError):
    """Raised when a CSV input file fails structural or semantic validation."""

    def __init__(self, errors: list[str]) -> None:
        self.errors = errors
        summary = "\n".join(f"  - {err}" for err in errors)
        super().__init__(f"CSV validation failed ({len(errors)} error(s)):\n{summary}")


def _parse_int_field(raw: str | None, field_name: str, row_num: int) -> int:
    if raw is None or raw.strip() == "":
        raise ValueError(f"Row {row_num}: missing value for '{field_name}'")
    text = raw.strip()
    try:
        return int(text)
    except ValueError as exc:
        raise ValueError(
            f"Row {row_num}: '{field_name}' must be an integer, got {raw!r}"
        ) from exc


def load_processes_from_csv(
    file_path: str | Path,
    *,
    strict: bool = True,
) -> list[Process] | Tuple[list[Process], list[str]]:
    """Read and validate processes from a CSV file.

    Args:
        file_path: Path to the input CSV file.
        strict: If True (default), raises CSVValidationError on any invalid row.
            If False, skips invalid rows and returns (valid_processes, errors).

    Returns:
        List of Process objects when strict=True, or (processes, errors) when strict=False.
    """
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"CSV file not found: {path}")
    if not path.is_file():
        raise ValueError(f"Path is not a file: {path}")

    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames is None:
            raise CSVValidationError(["CSV file is empty or missing a header row."])

        normalized_fields = [name.strip() for name in reader.fieldnames if name is not None]
        reader.fieldnames = normalized_fields

        missing_cols = [col for col in REQUIRED_INPUT_COLUMNS if col not in normalized_fields]
        if missing_cols:
            raise CSVValidationError(
                [f"Missing required column(s): {', '.join(missing_cols)}"]
            )

        processes: list[Process] = []
        seen_pids: set[str] = set()
        errors: list[str] = []

        for row_num, row in enumerate(reader, start=2):
            # Skip completely blank lines
            if all((v is None or str(v).strip() == "") for v in row.values()):
                continue

            if None in row:
                errors.append(
                    f"Row {row_num}: extra column(s) detected ({row[None]!r})."
                )
                continue

            try:
                pid_raw = row.get("pid")
                pid = "" if pid_raw is None else str(pid_raw).strip()
                if not pid:
                    raise ValueError(f"Row {row_num}: 'pid' cannot be empty")
                if pid in seen_pids:
                    raise ValueError(f"Row {row_num}: duplicate pid '{pid}'")

                arrival_time = _parse_int_field(row.get("arrival_time"), "arrival_time", row_num)
                burst_time = _parse_int_field(row.get("burst_time"), "burst_time", row_num)
                priority = _parse_int_field(row.get("priority"), "priority", row_num)

                proc = Process(
                    pid=pid,
                    arrival_time=arrival_time,
                    burst_time=burst_time,
                    priority=priority,
                )
                seen_pids.add(proc.pid)
                processes.append(proc)
            except ValueError as exc:
                msg = str(exc)
                if not msg.startswith(f"Row {row_num}:"):
                    msg = f"Row {row_num}: {msg}"
                errors.append(msg)

        if strict and errors:
            raise CSVValidationError(errors)

        if not processes and strict:
            raise CSVValidationError(["CSV contains no valid process rows."])

        return processes if strict else (processes, errors)


def save_processes_to_csv(processes: Iterable[Process], file_path: str | Path) -> Path:
    """Write a list of Process definitions to an input-format CSV file."""
    path = Path(file_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=REQUIRED_INPUT_COLUMNS)
        writer.writeheader()
        for proc in processes:
            writer.writerow(
                {
                    "pid": proc.pid,
                    "arrival_time": proc.arrival_time,
                    "burst_time": proc.burst_time,
                    "priority": proc.priority,
                }
            )
    return path


def save_results_to_csv(processes: Iterable[Process], file_path: str | Path) -> Path:
    """Write simulated process metrics to an output CSV file."""
    path = Path(file_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=RESULT_COLUMNS)
        writer.writeheader()
        for proc in processes:
            writer.writerow(
                {
                    "pid": proc.pid,
                    "arrival_time": proc.arrival_time,
                    "burst_time": proc.burst_time,
                    "priority": proc.priority,
                    "start_time": proc.start_time,
                    "completion_time": proc.completion_time,
                    "waiting_time": proc.waiting_time,
                    "turnaround_time": proc.turnaround_time,
                    "response_time": proc.response_time,
                }
            )
    return path


def save_gantt_to_csv(segments: Iterable[GanttSegment], file_path: str | Path) -> Path:
    """Write Gantt chart segments to a CSV file for trace inspection."""
    path = Path(file_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=GANTT_COLUMNS)
        writer.writeheader()
        for seg in segments:
            writer.writerow(
                {
                    "pid": seg.pid,
                    "start_time": seg.start_time,
                    "end_time": seg.end_time,
                    "duration": seg.duration,
                    "priority": "" if seg.priority is None else seg.priority,
                    "is_idle": seg.is_idle,
                }
            )
    return path
