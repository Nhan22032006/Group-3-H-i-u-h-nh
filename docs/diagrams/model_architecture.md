# Sơ đồ mô hình hệ thống — OS_SCH_03

## 1. Sơ đồ luồng dữ liệu Input – Model – Output

```mermaid
flowchart LR
    A["Input CSV / Nhập tay<br/>(pid, arrival_time, burst_time, priority)"] --> B["CSV Handler & Validator<br/>(src/csv_handler.py)"]
    B -->|Hợp lệ| C["Danh sách Process / PCB<br/>(src/models.py)"]
    B -->|Dữ liệu sai| E["CSVValidationError<br/>(Báo lỗi theo dòng / bỏ qua dòng lỗi)"]
    C --> D["Bộ lập lịch CPU<br/>Non-preemptive / Preemptive<br/>+ Tie-breaking"]
    D --> F["ScheduleResult<br/>(GanttSegment + Metrics)"]
    F --> G["Xuất CSV kết quả & Gantt<br/>(results.csv, gantt.csv)"]
    F --> H["Trực quan hóa GUI & So sánh<br/>(src/gui.py, src/metrics.py)"]
```

## 2. Sơ đồ chuyển trạng thái tiến trình (Process State Diagram)

```mermaid
stateDiagram-v2
    [*] --> NEW: Đọc từ CSV / Khởi tạo
    NEW --> READY: "t == arrival_time (vào Ready Queue)"
    READY --> RUNNING: "Được chọn theo (priority, arrival_time, pid)"
    RUNNING --> READY: "Preemptive: có tiến trình mới priority nhỏ hơn (cao hơn)"
    RUNNING --> TERMINATED: "remaining_time == 0"
    TERMINATED --> [*]
```

## 3. Cấu trúc lớp dữ liệu cốt lõi (`src/models.py`)

```mermaid
classDiagram
    class ProcessState {
        <<enumeration>>
        NEW
        READY
        RUNNING
        TERMINATED
    }

    class Process {
        +str pid
        +int arrival_time
        +int burst_time
        +int priority
        +int remaining_time
        +ProcessState state
        +int? start_time
        +int? completion_time
        +int? waiting_time
        +int? turnaround_time
        +int? response_time
        +reset() None
        +tie_break_key() tuple
        +to_dict() dict
    }

    class GanttSegment {
        +str pid
        +int start_time
        +int end_time
        +int? priority
        +bool is_idle
        +duration() int
    }

    class ScheduleResult {
        +str algorithm
        +list~Process~ processes
        +list~GanttSegment~ gantt_chart
        +int total_time
        +int context_switches
        +float avg_waiting_time
        +float avg_turnaround_time
        +float avg_response_time
        +float cpu_utilization
        +float throughput
    }

    Process --> ProcessState
    ScheduleResult --> Process
    ScheduleResult --> GanttSegment
```
