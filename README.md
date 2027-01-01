# OS_SCH_03 — Priority Scheduling: Non-preemptive và Preemptive

Đồ án môn học **Hệ điều hành** — Nhóm 3: Mô phỏng, so sánh và trực quan hóa thuật toán lập lịch CPU **Priority Scheduling** ở hai biến thể **Non-preemptive** (không trưng dụng) và **Preemptive** (có trưng dụng), làm rõ quy ước độ ưu tiên, cơ chế **tie-breaking** và hiện tượng **starvation**.

---

## 1. Cấu trúc Repository

```text
os-sch-03-priority-scheduling/
├── README.md
├── requirements.txt
├── .gitignore
├── data/
│   ├── sample_normal.csv          # Bộ dữ liệu chuẩn (5 tiến trình)
│   ├── sample_tie_edge.csv        # Bộ dữ liệu kiểm tra tie-breaking & CPU idle
│   ├── sample_starvation.csv      # Bộ dữ liệu minh họa hiện tượng starvation
│   └── invalid/                   # Các tệp CSV lỗi để kiểm thử validation
├── src/
│   ├── __init__.py
│   ├── models.py                  # Process (PCB), ProcessState, GanttSegment, ScheduleResult
│   ├── csv_handler.py             # Đọc/ghi CSV & xử lý dữ liệu sai (CSVValidationError)
│   ├── scheduler.py               # [Thành viên 2] Thuật toán Non-preemptive & Preemptive
│   ├── metrics.py                 # [Thành viên 2] Tính chỉ số WT, TAT, RT, CPU util, starvation
│   └── gui.py                     # [Thành viên 3] Giao diện & biểu đồ Gantt so sánh
├── tests/
│   ├── __init__.py
│   ├── test_csv_handler.py        # Unit test cho models.py và csv_handler.py (Thành viên 1)
│   ├── test_scheduler.py          # [Thành viên 2] Unit test thuật toán & test oracle
│   └── test_performance.py        # [Thành viên 3] Stress & performance test
└── docs/
    ├── plan_8_weeks.md            # Kế hoạch 8 tuần & nhật ký theo dõi tiến độ
    ├── report.md                  # Báo cáo đồ án (Bìa, Tóm tắt, Mục 1..7, Q1..Q6)
    └── diagrams/
        └── model_architecture.md  # Sơ đồ luồng dữ liệu, trạng thái tiến trình & lớp dữ liệu
```

---

## 2. Quy ước mô hình & Tie-breaking (Thành viên 1)

- **Quy ước độ ưu tiên (`priority`):** Số nguyên không âm (`>= 0`), **số càng nhỏ độ ưu tiên càng cao** (`0` cao nhất).
- **Quy tắc Tie-breaking (3 cấp, xác định 100%):**
  1. `priority` nhỏ hơn chạy trước.
  2. Nếu bằng `priority`, `arrival_time` nhỏ hơn (đến sớm hơn) chạy trước.
  3. Nếu bằng cả hai, `pid` nhỏ hơn theo thứ tự từ điển (`P1 < P2`) chạy trước.
- **Điều kiện Preemption:** Chỉ trưng dụng khi tiến trình mới đến có `priority < running.priority` (nhỏ hơn nghiêm ngặt).

---

## 3. Hướng dẫn chạy kiểm thử (từ repo sạch)

Yêu cầu Python `>= 3.10` (mô-đun `models.py`, `csv_handler.py` và `test_csv_handler.py` chỉ dùng thư viện chuẩn của Python, không cần cài gói ngoài).

```bash
python -m unittest discover -s tests -v
```

---

## 4. Tài liệu & Theo dõi tiến độ

- **Kế hoạch 8 tuần & nhật ký tiến độ:** [docs/plan_8_weeks.md](docs/plan_8_weeks.md)
- **Sơ đồ mô hình hệ thống:** [docs/diagrams/model_architecture.md](docs/diagrams/model_architecture.md)
- **Báo cáo đồ án:** [docs/report.md](docs/report.md)
