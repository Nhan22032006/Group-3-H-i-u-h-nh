# Kế hoạch 8 tuần & Theo dõi tiến độ — OS_SCH_03

**Đề tài:** Priority Scheduling: Non-preemptive và Preemptive  
**Repository:** https://github.com/Nhan22032006/Group-3-H-i-u-h-nh.git  

## 1. Bảng kế hoạch 8 tuần

| Tuần | Mục tiêu chính | Sản phẩm bàn giao (Deliverables) | Phụ trách chính | Trạng thái |
| :--- | :--- | :--- | :--- | :--- |
| **Tuần 1** | Khởi tạo dự án, phân tích đề tài và thiết kế mô hình dữ liệu | Tạo repo GitHub, `.gitignore`, cấu trúc thư mục, sơ đồ mô hình, quy ước priority & tie-breaking, kế hoạch 8 tuần | Thành viên 1 | Hoàn thành |
| **Tuần 2** | Hoàn thiện lớp dữ liệu, đọc/ghi CSV và xử lý dữ liệu lỗi | `src/models.py`, `src/csv_handler.py`, bộ dữ liệu mẫu (`sample_*.csv`, `data/invalid/`), unit test CSV | Thành viên 1 | Hoàn thành |
| **Tuần 3** | Cài đặt thuật toán lập lịch Non-preemptive & Preemptive | `src/scheduler.py` (hỗ trợ cả hai biến thể, tie-breaking, ghi nhận context switch & Gantt) | Thành viên 2 | Đang triển khai |
| **Tuần 4** | Tính toán chỉ số đánh giá & minh họa hiện tượng Starvation | `src/metrics.py` (WT, TAT, RT, CPU utilization, throughput, aging/starvation analysis) | Thành viên 2 | Chưa bắt đầu |
| **Tuần 5** | Xây dựng giao diện trực quan hóa & biểu đồ Gantt so sánh | `src/gui.py` (nhập/tải CSV, vẽ Gantt 2 biến thể song song, hiển thị bảng chỉ số) | Thành viên 3 | Chưa bắt đầu |
| **Tuần 6** | Kiểm thử đơn vị, test biên, test dễ sai và stress/performance test | `tests/test_scheduler.py`, `tests/test_performance.py`, đối chiếu test oracle tính tay | Thành viên 2 & 3 | Chưa bắt đầu |
| **Tuần 7** | Tích hợp toàn hệ thống, đo hiệu năng và hoàn thiện báo cáo | Chạy end-to-end trên dữ liệu lớn, tổng hợp số liệu, hoàn thiện `docs/report.md` (Mục 1–7, Q1–Q6) | Cả nhóm | Chưa bắt đầu |
| **Tuần 8** | Rà soát rubric, quay video demo và nộp bài | Kiểm tra checklist trước khi nộp, quay video demo, tag release cuối trên GitHub | Cả nhóm | Chưa bắt đầu |

## 2. Nhật ký theo dõi tiến độ (Progress Log)

| Mốc thời gian | Công việc đã thực hiện | Bằng chứng / Ghi chú | Người thực hiện |
| :--- | :--- | :--- | :--- |
| Tuần 1–2 | Tạo repo, thiết kế cấu trúc thư mục, cài đặt `Process`, `ProcessState`, `GanttSegment`, `ScheduleResult`, `csv_handler.py`, tạo bộ dữ liệu mẫu + invalid CSV, viết 8 unit test (`unittest`) đều PASS, vẽ sơ đồ Mermaid, viết Bìa, Tóm tắt, Mục 1, Mục 6, Q1 và phần kế hoạch Q6 | `src/models.py`, `src/csv_handler.py`, `data/`, `tests/test_csv_handler.py`, `docs/diagrams/model_architecture.md`, `docs/report.md` | Thành viên 1 |
