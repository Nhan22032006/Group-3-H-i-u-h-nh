# BÁO CÁO ĐỒ ÁN MÔN HỌC HỆ ĐIỀU HÀNH

---

## BÌA VÀ TÓM TẮT

### Thông tin chung
- **Mã đề tài:** `OS_SCH_03`
- **Tên đề tài:** Priority Scheduling: Non-preemptive và Preemptive
- **Nhóm thực hiện:** Nhóm 3
- **Lớp:** `[Điền tên lớp]`
- **Repository GitHub:** https://github.com/Nhan22032006/Group-3-H-i-u-h-nh.git
- **Video demo:** `[Cập nhật link video demo ở Tuần 8]`

### Danh sách thành viên & Vai trò
| STT | Họ và tên | MSSV | Vai trò |
| :--- | :--- | :--- | :--- |
| 1 | `[Họ tên Thành viên 1 - Đổng Thành Nhân]` | `[MSSV]` | **Thành viên 1:** mô hình và dữ liệu |
| 2 | `[Họ tên Thành viên 2]` | `[MSSV]` | **Thành viên 2:** Non-preemptive|
| 3 | `[Họ tên Thành viên 3]` | `[MSSV]` | **Thành viên 3:** Preemptive và hiệu năng |
| 4 | `[Họ tên Thành viên 4]` | `[MSSV]` | **Thành viên 4:** Starvation và đánh giá|
| 5 | `[Họ tên Thành viên 5]` | `[MSSV]` | **Thành viên 5:** Giao diện và trực quan hóa|
| 6 | `[Họ tên Thành viên 6]` | `[MSSV]` | **Thành viên 6:** Kiểm thử và tổng hợp|

### Tóm tắt (Abstract)
Đề tài **OS_SCH_03** xây dựng chương trình mô phỏng và trực quan hóa thuật toán lập lịch CPU theo độ ưu tiên (**Priority Scheduling**) ở cả hai biến thể **Non-preemptive** (không trưng dụng) và **Preemptive** (có trưng dụng). Mục tiêu của đồ án là chuẩn hóa mô hình tiến trình gắn với khái niệm khối điều khiển tiến trình (PCB) và vòng đời trạng thái trong môn Hệ điều hành, đồng thời làm rõ quy ước độ ưu tiên, cơ chế giải quyết tranh chấp (**tie-breaking**) và hiện tượng bỏ đói tiến trình (**starvation**). Hệ thống được thiết kế theo kiến trúc mô-đun bằng Python, hỗ trợ nạp và kiểm tra dữ liệu đầu vào từ tệp CSV, xử lý dữ liệu sai định dạng hoặc vi phạm ràng buộc, thực thi mô phỏng trên cùng một bộ dữ liệu cho hai biến thể và xuất biểu đồ Gantt cùng các chỉ số đánh giá như thời gian chờ, thời gian hoàn thành, thời gian đáp ứng và mức sử dụng CPU. Kết quả giúp người học quan sát trực tiếp sự đánh đổi giữa độ nhạy đáp ứng của lập lịch trưng dụng và chi phí chuyển ngữ cảnh.

---

## 1. BỐI CẢNH VÀ MÔ HÌNH

### 1.1. Bài toán và lý do chọn đề tài
Trong hệ điều hành đa chương (multiprogramming), nhiều tiến trình (process) cùng tồn tại trong bộ nhớ và cạnh tranh tài nguyên CPU. Bộ lập lịch CPU (CPU Scheduler) phải quyết định tiến trình nào trong hàng đợi sẵn sàng (**Ready Queue**) được cấp CPU tiếp theo.

Đề tài **OS_SCH_03** tập trung vào thuật toán **Priority Scheduling** với hai biến thể:
- **Non-preemptive Priority Scheduling:** Khi một tiến trình được cấp CPU, nó giữ CPU cho đến khi hoàn thành (`TERMINATED`). Các tiến trình mới đến có độ ưu tiên cao hơn vẫn phải chờ trong Ready Queue.
- **Preemptive Priority Scheduling:** Tại mỗi thời điểm có tiến trình mới đến, nếu tiến trình mới có độ ưu tiên **cao hơn hẳn** tiến trình đang chạy, hệ điều hành thực hiện trưng dụng (**preemption**), đưa tiến trình đang chạy về lại Ready Queue và cấp CPU cho tiến trình ưu tiên cao hơn.

**Lý do chọn đề tài:**
1. Priority Scheduling phản ánh trực tiếp bài toán phân tầng tác vụ trong thực tế (tác vụ hệ thống/thời gian thực cần ưu tiên cao hơn tác vụ nền).
2. Là nền tảng để phân tích các hiện tượng kinh điển của môn Hệ điều hành: **context switch**, **tie-breaking**, và đặc biệt là **starvation** (tiến trình độ ưu tiên thấp bị chờ vô hạn khi liên tục có tiến trình ưu tiên cao hơn đi vào).
3. Cho phép so sánh định lượng hai biến thể trên **cùng một bộ dữ liệu đầu vào**, giúp thấy rõ trade-off giữa thời gian đáp ứng và số lần chuyển ngữ cảnh.

### 1.2. Thuật ngữ và liên hệ môn Hệ điều hành
- **Process & PCB (Process Control Block):** Mỗi tiến trình trong mô phỏng được đại diện bởi lớp `Process` (`src/models.py`), đóng vai trò là PCB tối giản chứa thông tin định danh (`pid`), thông số đầu vào (`arrival_time`, `burst_time`, `priority`) và trạng thái thực thi (`state`, `remaining_time`, `start_time`, `completion_time`, `waiting_time`, `turnaround_time`, `response_time`).
- **Process State (Trạng thái tiến trình):** Gắn với mô hình vòng đời tiến trình trong hệ điều hành:
  - `NEW`: Tiến trình đã được nạp từ CSV nhưng chưa tới thời điểm `arrival_time`.
  - `READY`: Tiến trình đã đến (`t >= arrival_time`) và đang chờ trong Ready Queue.
  - `RUNNING`: Tiến trình đang chiếm giữ CPU tại thời điểm `t`.
  - `TERMINATED`: Tiến trình đã chạy hết `burst_time` (`remaining_time == 0`).
- **Quy ước độ ưu tiên (Priority Convention):** Giá trị nguyên không âm (`priority >= 0`), **số càng nhỏ độ ưu tiên càng cao** (ví dụ: `0` cao nhất, `1` cao hơn `2`). Quy ước này tương đồng với mức ưu tiên tĩnh trong nhiều hệ thống Unix/nhúng và dễ chuẩn hóa khi so sánh.
- **Preemption & Context Switch:** Xảy ra trong biến thể Preemptive khi tiến trình đang `RUNNING` bị nhường CPU cho tiến trình khác, chuyển trạng thái về `READY` và làm tăng bộ đếm `context_switches`.
- **Starvation (Đói CPU):** Tình trạng tiến trình có `priority` lớn (ưu tiên thấp) nằm trong `READY` quá lâu do liên tục có tiến trình ưu tiên cao hơn đến trước khi nó được chọn.

### 1.3. Sơ đồ mô hình hệ thống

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

```mermaid
stateDiagram-v2
    [*] --> NEW: Nạp từ CSV / Khởi tạo
    NEW --> READY: "t == arrival_time (vào Ready Queue)"
    READY --> RUNNING: "Được chọn theo (priority, arrival_time, pid)"
    RUNNING --> READY: "Preemptive: có tiến trình mới priority nhỏ hơn"
    RUNNING --> TERMINATED: "remaining_time == 0"
    TERMINATED --> [*]
```

*(Chi tiết sơ đồ lớp dữ liệu xem thêm tại [docs/diagrams/model_architecture.md](diagrams/model_architecture.md).)*

### 1.4. Định nghĩa Input và Output

#### Input (Đầu vào)
Dữ liệu đầu vào được chuẩn hóa dưới dạng tệp CSV (`UTF-8` / `UTF-8-SIG`) gồm 4 cột bắt buộc:

| Trường | Kiểu dữ liệu | Ràng buộc | Ý nghĩa |
| :--- | :--- | :--- | :--- |
| `pid` | `str` | Không rỗng, duy nhất | Mã định danh tiến trình (ví dụ: `P1`, `P2`) |
| `arrival_time` | `int` | `>= 0` | Thời điểm tiến trình vào hệ thống |
| `burst_time` | `int` | `> 0` | Tổng thời gian CPU tiến trình cần để hoàn thành |
| `priority` | `int` | `>= 0` | Độ ưu tiên (số nguyên càng nhỏ, ưu tiên càng cao) |

Ngoài ra, bộ lập lịch nhận tham số chế độ chạy: `mode ∈ {non_preemptive, preemptive}`.

#### Output (Đầu ra)
Kết quả mô phỏng được đóng gói trong `ScheduleResult` và có thể xuất ra CSV (`save_results_to_csv`, `save_gantt_to_csv`):
1. **Biểu đồ Gantt (`list[GanttSegment]`):** Danh sách các đoạn `(pid, start_time, end_time, duration, priority, is_idle)`, bao gồm cả các khoảng `IDLE` khi Ready Queue rỗng.
2. **Chỉ số từng tiến trình:**
   - `start_time`: Thời điểm lần đầu tiến trình được cấp CPU.
   - `completion_time` ($CT$): Thời điểm tiến trình hoàn thành.
   - `turnaround_time` ($TAT = CT - \text{arrival\_time}$): Thời gian lưu lại hệ thống.
   - `waiting_time` ($WT = TAT - \text{burst\_time}$): Tổng thời gian chờ trong Ready Queue.
   - `response_time` ($RT = \text{start\_time} - \text{arrival\_time}$): Thời gian từ lúc đến đến lần đầu được chạy.
3. **Chỉ số tổng hợp toàn bộ tập tiến trình:** `avg_waiting_time`, `avg_turnaround_time`, `avg_response_time`, `cpu_utilization` (%), `throughput`, và `context_switches`.

### 1.5. Giả định, Điều kiện biên và Quy tắc Tie-breaking

#### Giả định (Assumptions)
1. Hệ thống mô phỏng **1 nhân CPU đơn (Single-core CPU)**, tại mỗi đơn vị thời gian rời rạc chỉ có tối đa 1 tiến trình ở trạng thái `RUNNING` (hoặc CPU `IDLE`).
2. Thời gian được rời rạc hóa theo đơn vị nguyên ($t = 0, 1, 2, \dots$).
3. Tiến trình thuộc loại **CPU-bound**: không có thao tác I/O chặn (blocking I/O) trong lúc thực thi `burst_time`.
4. Chi phí chuyển ngữ cảnh (context switch overhead) được giả định bằng `0` đơn vị thời gian trong mô hình cơ bản, nhưng số lần chuyển ngữ cảnh được đếm lại để đánh giá.
5. Độ ưu tiên là **tĩnh** (static priority) trong suốt quá trình chạy tiêu chuẩn (trừ khi bật chế độ phân tích/giảm starvation bằng aging nếu có mở rộng).

#### Điều kiện biên & Xử lý dữ liệu sai
- **Dữ liệu rỗng / thiếu cột / sai kiểu / giá trị âm / `burst_time <= 0` / trùng `pid`:** Bộ đọc CSV (`src/csv_handler.py`) phát hiện theo từng dòng, ném `CSVValidationError` ở chế độ `strict=True`, hoặc trả về danh sách dòng hợp lệ kèm danh sách lỗi chi tiết ở chế độ `strict=False`.
- **Khoảng trống CPU (CPU Idle):** Khi tất cả tiến trình chưa đến hoặc Ready Queue rỗng nhưng vẫn còn tiến trình chưa hoàn thành ở tương lai, mô hình ghi nhận đoạn `GanttSegment(pid="IDLE", ..., is_idle=True)` thay vì nhảy sai mốc thời gian.
- **Tiến trình đến tại cùng thời điểm `t` hoặc sau `t = 0`:** Hệ thống vẫn xử lý chính xác mà không giả định luôn có tiến trình ở `t = 0`.

#### Quy tắc Tie-breaking (Giải quyết đồng hạng)
Để kết quả lập lịch luôn **xác định (deterministic)** và tái lập được 100%, khi có nhiều tiến trình trong Ready Queue cùng cạnh tranh CPU, thứ tự ưu tiên được quyết định theo khóa 3 tầng (`Process.tie_break_key()`):
1. **Ưu tiên 1 — `priority` nhỏ hơn:** Tiến trình có giá trị `priority` nhỏ hơn được chọn trước.
2. **Ưu tiên 2 — `arrival_time` nhỏ hơn (FCFS):** Nếu `priority` bằng nhau, tiến trình đến sớm hơn được chọn trước.
3. **Ưu tiên 3 — `pid` theo thứ tự từ điển (lexicographical order):** Nếu cả `priority` và `arrival_time` bằng nhau, tiến trình có `pid` nhỏ hơn (ví dụ `"P1" < "P2"`) được chọn trước.

**Quy tắc Preemption khi bằng priority:** Trong chế độ Preemptive, tiến trình mới đến chỉ trưng dụng tiến trình đang chạy khi `new_proc.priority < running_proc.priority` (nhỏ hơn **nghiêm ngặt**). Nếu `new_proc.priority == running_proc.priority`, tiến trình đang chạy tiếp tục giữ CPU để tránh chuyển ngữ cảnh dư thừa.

### 1.6. Phạm vi: Phân biệt Mô phỏng với Hiện thực & Giới hạn 8 tuần

| Khía cạnh | Trong mô phỏng đồ án (Simulation) | Trong nhân Hệ điều hành thực tế (Real OS) |
| :--- | :--- | :--- |
| **Đơn vị thời gian** | Rời rạc theo tick nguyên (`1, 2, 3...`), không phụ thuộc phần cứng thật | Đồng hồ phần cứng (nanosecond/jiffy), ngắt timer liên tục |
| **Chi phí Context Switch** | Đếm số lần xảy ra, mặc định thời gian trễ = 0 | Lưu/nạp thanh ghi, TLB flush, ảnh hưởng cache L1/L2 |
| **Trạng thái tiến trình** | 4 trạng thái: `NEW`, `READY`, `RUNNING`, `TERMINATED` | Thêm `WAITING/BLOCKED` (I/O, mutex, semaphore), `SUSPENDED` |
| **Độ ưu tiên** | Tĩnh, đọc từ CSV đầu vào | Động (dynamic priority, nice value, CFS/MLFQ, priority inheritance) |

**Giới hạn không thực hiện trong phạm vi 8 tuần:**
- Không mô phỏng đa nhân (multi-core / SMP load balancing) hay di trú tiến trình giữa các nhân.
- Không mô phỏng hàng đợi I/O hoặc đồng bộ hóa mutex/deadlock (thuộc đề tài khác).
- Không can thiệp vào nhân hệ điều hành thật (Linux/Windows kernel scheduler).

---

## 2. THUẬT TOÁN VÀ CƠ CHẾ
`[Phần của Thành viên 2 — Pseudocode, flowchart/state diagram chi tiết, cấu trúc dữ liệu Ready Queue, invariant, minh họa trace thủ công và starvation.]`

---

## 3. KIẾN TRÚC VÀ CÀI ĐẶT
`[Phần của Thành viên 2 & 3 — Chi tiết module thuật toán (scheduler.py), tính chỉ số (metrics.py), giao diện GUI (gui.py), hướng dẫn chạy từ repo sạch.]`

---

## 4. KIỂM CHỨNG VÀ TRỰC QUAN HÓA
`[Phần của Thành viên 2 & 3 — Test oracle tính tay, expected/actual trên tập normal, tie_edge, starvation, biểu đồ Gantt so sánh 2 biến thể.]`

---

## 5. HIỆU NĂNG VÀ GIỚI HẠN
`[Phần của Thành viên 3 — Stress/performance test với N lớn, đo thời gian thực thi, độ phức tạp O(N^2) / O(N log N), phân tích trade-off và hạn chế.]`

---

## 6. QUẢN LÝ NHÓM VÀ ĐÓNG GÓP

### 6.1. Kế hoạch 8 tuần
*(Chi tiết theo dõi cập nhật tại [docs/plan_8_weeks.md](plan_8_weeks.md).)*

| Tuần | Mục tiêu chính | Sản phẩm bàn giao | Phụ trách | Trạng thái |
| :--- | :--- | :--- | :--- | :--- |
| **Tuần 1** | Khởi tạo repo, phân tích đề tài, thiết kế mô hình & quy ước | Repo GitHub, cấu trúc thư mục, sơ đồ mô hình, quy ước priority & tie-breaking | Thành viên 1 | Hoàn thành |
| **Tuần 2** | Cài đặt cấu trúc tiến trình, đọc/ghi CSV, xử lý dữ liệu lỗi | `src/models.py`, `src/csv_handler.py`, bộ CSV mẫu & lỗi, unit test CSV | Thành viên 1 | Hoàn thành |
| **Tuần 3** | Cài đặt thuật toán Non-preemptive & Preemptive Priority | `src/scheduler.py` | Thành viên 2 | Đang triển khai |
| **Tuần 4** | Tính các chỉ số đánh giá & phân tích Starvation | `src/metrics.py` | Thành viên 2 | Chưa bắt đầu |
| **Tuần 5** | Xây dựng GUI & trực quan hóa Gantt so sánh 2 biến thể | `src/gui.py` | Thành viên 3 | Chưa bắt đầu |
| **Tuần 6** | Kiểm thử toàn diện (normal, edge, starvation, performance) | `tests/test_scheduler.py`, `tests/test_performance.py` | Thành viên 2 & 3 | Chưa bắt đầu |
| **Tuần 7** | Tích hợp, đo hiệu năng và hoàn thiện báo cáo cuối kỳ | Số liệu đo, hoàn thiện `docs/report.md` | Cả nhóm | Chưa bắt đầu |
| **Tuần 8** | Kiểm tra rubric, quay video demo và nộp bài | Video demo, tag release trên GitHub | Cả nhóm | Chưa bắt đầu |

### 6.2. Commit / Issue tiêu biểu (Bằng chứng trên Repository)
| Mốc / Commit | Nội dung thực hiện | Minh chứng tệp tin |
| :--- | :--- | :--- |
| Khởi tạo khung repo | Tạo repository `Group-3-H-i-u-h-nh`, thiết kế cây thư mục chuẩn | `README.md`, `.gitignore`, `requirements.txt` |
| Mô hình & CSV (Thành viên 1) | Thiết kế `Process`, `ProcessState`, `GanttSegment`, `ScheduleResult`; cài đặt đọc/ghi CSV và kiểm lỗi; tạo `sample_normal.csv`, `sample_tie_edge.csv`, `sample_starvation.csv`, `data/invalid/*`; viết 8 unit test (`unittest`) | `src/models.py`, `src/csv_handler.py`, `data/`, `tests/test_csv_handler.py` |
| Tài liệu mô hình & kế hoạch | Vẽ sơ đồ Mermaid, viết Bìa, Tóm tắt, Mục 1, Mục 6, Q1 & phần kế hoạch Q6 | `docs/diagrams/model_architecture.md`, `docs/plan_8_weeks.md`, `docs/report.md` |
| `[Cập nhật Tuần 3–8]` | `[Thành viên 2 & 3 bổ sung commit/PR khi hoàn thành module]` | `src/scheduler.py`, `src/metrics.py`, `src/gui.py` |

### 6.3. Phân công và Contribution Statement
- **Thành viên 1 (Mô hình và dữ liệu):** Phụ trách khởi tạo repository, lập kế hoạch 8 tuần và theo dõi tiến độ; thiết kế cấu trúc tiến trình (`Process`, `ProcessState`, `GanttSegment`, `ScheduleResult`), đọc/ghi CSV và xử lý dữ liệu sai (`csv_handler.py`); xây dựng bộ dữ liệu mẫu (`normal`, `tie_edge`, `starvation`, `invalid`) và unit test CSV; vẽ sơ đồ mô hình, định nghĩa input/output, giả định, tie-breaking; viết Bìa, Tóm tắt, Mục 1, Mục 6 và trả lời Q1 + phần kế hoạch Q6.
- **Thành viên 2 (Thuật toán và kiểm thử lõi):** `[Cập nhật sau khi hoàn thành Mục 2, 3, 4]`
- **Thành viên 3 (Giao diện, trực quan hóa và hiệu năng):** `[Cập nhật sau khi hoàn thành Mục 3, 4, 5]`

### 6.4. Tự đánh giá rủi ro và phương án giảm thiểu
| Rủi ro | Mức độ | Phương án giảm thiểu |
| :--- | :--- | :--- |
| Lệch giao diện dữ liệu (interface) giữa mô hình và thuật toán/GUI | Cao | Đóng băng schema `Process`, `GanttSegment`, `ScheduleResult` ngay từ Tuần 1–2; viết unit test kiểm tra hợp đồng dữ liệu. |
| Sai sót khi xử lý các trường hợp biên (đồng thời đến, CPU idle, preemption liên tiếp) | Cao | Tạo sẵn `data/sample_tie_edge.csv` và `data/sample_starvation.csv`, đối chiếu với kết quả tính tay độc lập (test oracle). |
| Dữ liệu CSV đầu vào của người dùng bị lỗi gây crash GUI | Trung bình | Tách riêng `csv_handler.py` với `CSVValidationError` và chế độ `strict=False` để báo lỗi rõ theo từng dòng. |
| Trễ tiến độ tích hợp ở Tuần 7–8 | Trung bình | Theo dõi tiến độ hàng tuần theo bảng `docs/plan_8_weeks.md`, chia nhánh làm việc độc lập theo từng module. |

---

## 7. KẾT LUẬN, NGUỒN VÀ PHỤ LỤC

`[Phần kết luận, tài liệu tham khảo và khai báo AI cập nhật ở Tuần 7–8]`

### Phụ lục: Trả lời câu hỏi kiểm tra (Phần của Thành viên 1)

#### Q1. Hệ thống biểu diễn process như thế nào?
- **Bằng chứng tối thiểu:**
  - **Sơ đồ mô hình:** Đã trình bày tại Mục 1.3 và `docs/diagrams/model_architecture.md` (gồm sơ đồ luồng Input–Model–Output, sơ đồ chuyển trạng thái `NEW -> READY -> RUNNING -> TERMINATED`, và sơ đồ lớp `Process`, `GanttSegment`, `ScheduleResult`).
  - **Định nghĩa Input/Output:** Đã quy định chi tiết tại Mục 1.4 (`pid, arrival_time, burst_time, priority` làm đầu vào; `GanttSegment` và các chỉ số `start_time, completion_time, waiting_time, turnaround_time, response_time` cùng chỉ số tổng hợp làm đầu ra).
  - **Giả định, giới hạn, tie-breaking và điều kiện biên:** Đã nêu đầy đủ tại Mục 1.5 và 1.6 (đơn nhân CPU, thời gian rời rạc, quy ước số nhỏ ưu tiên cao, tie-breaking 3 cấp `(priority, arrival_time, pid)`, chỉ preempt khi `priority` nhỏ hơn nghiêm ngặt, xử lý CPU idle và dữ liệu CSV lỗi).
- **Liên hệ môn Hệ điều hành:**
  - Lớp `Process` mô phỏng cấu trúc **PCB (Process Control Block)** rút gọn, lưu trữ định danh, thông số lập lịch và thời gian còn lại (`remaining_time`) phục vụ lưu/khôi phục trạng thái khi bị trưng dụng.
  - `ProcessState` ánh xạ trực tiếp vòng đời tiến trình trong giáo trình Hệ điều hành (`NEW`, `READY`, `RUNNING`, `TERMINATED`), trong đó cạnh `RUNNING -> READY` chỉ xuất hiện ở biến thể Preemptive Priority Scheduling.

#### Q6 (Phần kế hoạch). Kế hoạch nhóm và phân công đóng góp ban đầu là gì?
- **Bằng chứng tối thiểu:**
  - Bảng tiến độ 8 tuần được lập chi tiết tại Mục 6.1 và `docs/plan_8_weeks.md`, chia rõ mục tiêu từng tuần từ khởi tạo mô hình/dữ liệu (Tuần 1–2), cài đặt thuật toán & chỉ số (Tuần 3–4), trực quan hóa GUI (Tuần 5), kiểm thử & stress test (Tuần 6), tích hợp báo cáo (Tuần 7) đến hoàn thiện demo (Tuần 8).
  - Bảng theo dõi tiến độ và commit/bằng chứng repo tại Mục 6.2, cùng Contribution Statement và bảng tự đánh giá rủi ro tại Mục 6.3–6.4.
- **Liên hệ mô phỏng và hiện thực:** Đã phân tách rõ phần mô phỏng học thuật (đơn nhân, thời gian rời rạc, overhead context switch = 0, priority tĩnh) với bộ lập lịch trong nhân hệ điều hành thật tại Mục 1.6.
