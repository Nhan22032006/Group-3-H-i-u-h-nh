"""Data models representing processes (PCB), states, and scheduling outputs."""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Optional


class ProcessState(str, Enum):
    """Lifecycle states of a process in the CPU scheduling simulation."""

    NEW = "NEW"
    READY = "READY"
    RUNNING = "RUNNING"
    TERMINATED = "TERMINATED"


@dataclass
class Process:
    """Simulated Process Control Block (PCB) for Priority Scheduling.

    Priority convention: smaller integer means higher priority (e.g., 0 > 1 > 2).
    """

    pid: str
    arrival_time: int
    burst_time: int
    priority: int
    remaining_time: int = field(init=False)
    state: ProcessState = field(default=ProcessState.NEW, init=False)
    start_time: Optional[int] = field(default=None, init=False)
    completion_time: Optional[int] = field(default=None, init=False)
    waiting_time: Optional[int] = field(default=None, init=False)
    turnaround_time: Optional[int] = field(default=None, init=False)
    response_time: Optional[int] = field(default=None, init=False)

    def __post_init__(self) -> None:
        self.pid = str(self.pid).strip()
        if not self.pid:
            raise ValueError("pid must be a non-empty string")
        if isinstance(self.arrival_time, bool) or not isinstance(self.arrival_time, int):
            raise ValueError(f"arrival_time must be an integer, got {self.arrival_time!r}")
        if isinstance(self.burst_time, bool) or not isinstance(self.burst_time, int):
            raise ValueError(f"burst_time must be an integer, got {self.burst_time!r}")
        if isinstance(self.priority, bool) or not isinstance(self.priority, int):
            raise ValueError(f"priority must be an integer, got {self.priority!r}")
        if self.arrival_time < 0:
            raise ValueError(f"arrival_time must be >= 0, got {self.arrival_time}")
        if self.burst_time <= 0:
            raise ValueError(f"burst_time must be > 0, got {self.burst_time}")
        if self.priority < 0:
            raise ValueError(f"priority must be >= 0, got {self.priority}")
        self.remaining_time = self.burst_time

    def reset(self) -> None:
        """Reset runtime fields so the same dataset can be simulated across algorithms."""
        self.remaining_time = self.burst_time
        self.state = ProcessState.NEW
        self.start_time = None
        self.completion_time = None
        self.waiting_time = None
        self.turnaround_time = None
        self.response_time = None

    def tie_break_key(self) -> tuple[int, int, str]:
        """Deterministic tie-breaking key: (priority, arrival_time, pid)."""
        return (self.priority, self.arrival_time, self.pid)

    def to_dict(self) -> dict[str, object]:
        """Serialize process input and computed scheduling metrics."""
        return {
            "pid": self.pid,
            "arrival_time": self.arrival_time,
            "burst_time": self.burst_time,
            "priority": self.priority,
            "state": self.state.value,
            "start_time": self.start_time,
            "completion_time": self.completion_time,
            "waiting_time": self.waiting_time,
            "turnaround_time": self.turnaround_time,
            "response_time": self.response_time,
        }


@dataclass(frozen=True)
class GanttSegment:
    """Single contiguous execution (or IDLE) interval on the CPU timeline."""

    pid: str
    start_time: int
    end_time: int
    priority: Optional[int] = None
    is_idle: bool = False

    def __post_init__(self) -> None:
        if self.start_time < 0:
            raise ValueError(f"start_time must be >= 0, got {self.start_time}")
        if self.end_time <= self.start_time:
            raise ValueError(
                f"end_time ({self.end_time}) must be greater than start_time ({self.start_time})"
            )

    @property
    def duration(self) -> int:
        return self.end_time - self.start_time


@dataclass
class ScheduleResult:
    """Complete output of a scheduling run for reporting, metrics, and visualization."""

    algorithm: str
    processes: list[Process]
    gantt_chart: list[GanttSegment]
    total_time: int
    context_switches: int = 0
    avg_waiting_time: float = 0.0
    avg_turnaround_time: float = 0.0
    avg_response_time: float = 0.0
    cpu_utilization: float = 0.0
    throughput: float = 0.0
