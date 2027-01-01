"""Unit tests for Process model and CSV handler (Member 1: Model & Data)."""

from __future__ import annotations

import csv
import tempfile
import unittest
from pathlib import Path

from src.csv_handler import (
    CSVValidationError,
    load_processes_from_csv,
    save_gantt_to_csv,
    save_processes_to_csv,
    save_results_to_csv,
)
from src.models import GanttSegment, Process, ProcessState

REPO_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = REPO_ROOT / "data"
INVALID_DIR = DATA_DIR / "invalid"


class TestProcessModel(unittest.TestCase):
    def test_valid_process_creation_and_reset(self) -> None:
        p = Process(pid=" P1 ", arrival_time=0, burst_time=5, priority=2)
        self.assertEqual(p.pid, "P1")
        self.assertEqual(p.remaining_time, 5)
        self.assertEqual(p.state, ProcessState.NEW)
        self.assertEqual(p.tie_break_key(), (2, 0, "P1"))

        p.remaining_time = 2
        p.state = ProcessState.RUNNING
        p.start_time = 0
        p.reset()

        self.assertEqual(p.remaining_time, 5)
        self.assertEqual(p.state, ProcessState.NEW)
        self.assertIsNone(p.start_time)

    def test_invalid_process_fields_raise_value_error(self) -> None:
        with self.assertRaises(ValueError):
            Process(pid="   ", arrival_time=0, burst_time=5, priority=1)
        with self.assertRaises(ValueError):
            Process(pid="P1", arrival_time=-1, burst_time=5, priority=1)
        with self.assertRaises(ValueError):
            Process(pid="P1", arrival_time=0, burst_time=0, priority=1)
        with self.assertRaises(ValueError):
            Process(pid="P1", arrival_time=0, burst_time=5, priority=-1)
        with self.assertRaises(ValueError):
            Process(pid="P1", arrival_time=True, burst_time=5, priority=1)  # type: ignore[arg-type]


class TestCSVHandler(unittest.TestCase):
    def test_load_sample_normal(self) -> None:
        processes = load_processes_from_csv(DATA_DIR / "sample_normal.csv")
        self.assertEqual(len(processes), 5)
        self.assertEqual(processes[0].pid, "P1")
        self.assertEqual(processes[3].priority, 0)

    def test_load_sample_tie_edge_and_starvation(self) -> None:
        tie_procs = load_processes_from_csv(DATA_DIR / "sample_tie_edge.csv")
        self.assertEqual(len(tie_procs), 5)
        # P1 and P2 share arrival_time=0 and priority=1; tie-breaker orders P1 before P2
        ordered = sorted(tie_procs, key=lambda p: p.tie_break_key())
        self.assertEqual([p.pid for p in ordered[:2]], ["P1", "P2"])

        starv_procs = load_processes_from_csv(DATA_DIR / "sample_starvation.csv")
        self.assertEqual(starv_procs[0].pid, "P_LOW")
        self.assertEqual(starv_procs[0].priority, 10)

    def test_missing_file_raises_file_not_found(self) -> None:
        with self.assertRaises(FileNotFoundError):
            load_processes_from_csv(DATA_DIR / "does_not_exist.csv")

    def test_invalid_csv_files_raise_validation_error(self) -> None:
        for bad_file in (
            "empty.csv",
            "missing_columns.csv",
            "invalid_values.csv",
            "duplicate_and_non_numeric.csv",
        ):
            with self.subTest(file=bad_file):
                with self.assertRaises(CSVValidationError) as ctx:
                    load_processes_from_csv(INVALID_DIR / bad_file, strict=True)
                self.assertGreater(len(ctx.exception.errors), 0)

    def test_skip_invalid_mode_returns_valid_rows_and_errors(self) -> None:
        processes, errors = load_processes_from_csv(
            INVALID_DIR / "duplicate_and_non_numeric.csv",
            strict=False,
        )
        self.assertEqual(len(processes), 1)
        self.assertEqual(processes[0].pid, "P1")
        self.assertEqual(len(errors), 2)

    def test_roundtrip_save_processes_results_and_gantt(self) -> None:
        processes = load_processes_from_csv(DATA_DIR / "sample_normal.csv")
        processes[0].start_time = 0
        processes[0].completion_time = 5
        processes[0].waiting_time = 0
        processes[0].turnaround_time = 5
        processes[0].response_time = 0

        segments = [
            GanttSegment(pid="P1", start_time=0, end_time=1, priority=2),
            GanttSegment(pid="IDLE", start_time=1, end_time=2, is_idle=True),
        ]

        with tempfile.TemporaryDirectory() as tmpdir:
            tmp = Path(tmpdir)
            in_path = save_processes_to_csv(processes, tmp / "out_input.csv")
            reloaded = load_processes_from_csv(in_path)
            self.assertEqual(
                [(p.pid, p.arrival_time, p.burst_time, p.priority) for p in reloaded],
                [(p.pid, p.arrival_time, p.burst_time, p.priority) for p in processes],
            )

            res_path = save_results_to_csv(processes, tmp / "out_results.csv")
            with res_path.open("r", encoding="utf-8", newline="") as f:
                rows = list(csv.DictReader(f))
            self.assertEqual(len(rows), 5)
            self.assertEqual(rows[0]["completion_time"], "5")

            gantt_path = save_gantt_to_csv(segments, tmp / "out_gantt.csv")
            with gantt_path.open("r", encoding="utf-8", newline="") as f:
                g_rows = list(csv.DictReader(f))
            self.assertEqual(len(g_rows), 2)
            self.assertEqual(g_rows[1]["is_idle"], "True")


if __name__ == "__main__":
    unittest.main()
