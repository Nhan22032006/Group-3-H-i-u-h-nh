OS_SCH_03 — Priority Scheduling: Non-preemptive và Preemptive
1. Cấu trúc Repository & Theo dõi tiến độ
os-sch-03-priority-scheduling/
├── README.md                  # Hướng dẫn cài đặt, chạy từ repo sạch, ví dụ CLI/GUI
├── requirements.txt           # Thư viện phụ thuộc (vd: matplotlib, pytest)
├── .gitignore
├── data/
│   ├── sample_normal.csv      # Bộ test chuẩn (so sánh Non-preemptive vs Preemptive)
│   ├── sample_tie_edge.csv    # Bộ test biên (trùng priority, trùng arrival, idle gap)
│   ├── sample_starvation.csv  # Bộ test minh họa starvation
│   └── invalid/               # Các file CSV lỗi để kiểm thử validator
├── src/
│   ├── __init__.py
│   ├── models.py              # Cấu trúc Process (PCB), GanttSegment
│   ├── csv_handler.py         # Đọc/ghi CSV và kiểm tra, xử lý dữ liệu sai
│   ├── scheduler.py           # (TV2) Thuật toán Non-preemptive & Preemptive Priority
│   ├── metrics.py             # (TV2/TV4) Tính WT, TAT, RT, CPU Util, Throughput
│   └── gui.py                 # (TV3) Giao diện trực quan hóa Gantt & trace từng bước
├── tests/
│   ├── test_csv_handler.py    # Unit test cho đọc/ghi & validate dữ liệu sai
│   ├── test_scheduler.py      # Test thường, test biên, test tie-breaking & oracle
│   └── test_performance.py    # (TV4) Stress test với N tiến trình lớn
└── docs/
    ├── report.md              # Báo cáo tổng hợp
    └── diagrams/              # Sơ đồ mô hình, flowchart, state diagram
   
