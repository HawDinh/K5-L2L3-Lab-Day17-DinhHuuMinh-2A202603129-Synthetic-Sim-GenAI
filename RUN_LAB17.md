# Lab 17 · Bản thực hiện

- [Review 30 ảnh CARLA](report/carla_review.md): quan sát từng ảnh, kiểm tra mask/box, tổng kết và đề xuất kịch bản.
- [Báo cáo 20 ảnh AI](report/ai_images.md): 5 nhóm × 4 ảnh, prompt nguyên văn, nhận xét chất lượng và ảnh xem nhãn.
- [Ảnh AI và CVAT XML](ai_images/): `boxes.xml` chứa 99 box thuộc person, car, bus.
- [Kết quả kiểm tra](report/validation.json).

Đã dùng Codex hỗ trợ review/gán nhãn và công cụ OpenAI image_gen để tạo ảnh. Chi tiết và giới hạn được ghi trong hai report.

## Chạy trên Windows

Yêu cầu Python 3.12, Git. Mở PowerShell trong repo:

```powershell
.\setup.ps1
```

Nếu máy chặn chạy script, chạy từng lệnh sau, không cần kích hoạt môi trường:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe scripts\validate_submission.py
.\.venv\Scripts\python.exe scripts\label_ai.py --resume ai_images\boxes.xml
```

Mở `out/label_ai.html` để xem/sửa box, tải XML và lưu đúng `ai_images/boxes.xml`. Không đổi tên hoặc thêm ảnh sau khi đã gán nhãn nếu chưa cập nhật XML.

`scripts/build_carla_report.py` tái tạo report CARLA từ quan sát đã lưu và kiểm tra box/class/instance mask. `scripts/export_ai_annotations.py` tái tạo XML từ `report/ai_annotations.json` và overlay ở `out/`; lệnh này ghi đè XML, vì vậy chỉ dùng khi muốn tái tạo nhãn ban đầu.

## Nộp

Repo public: [HawDinh/Lab Day 17](https://github.com/HawDinh/K5-L2L3-Lab-Day17-DinhHuuMinh-2A202603129-Synthetic-Sim-GenAI).

Người học đọc lại báo cáo, xem nhãn và dán link repo vào LMS trước **12:00 ngày 02/12/2026 (giờ Việt Nam)**. Việc dán link LMS cần được thực hiện riêng; bộ kiểm tra không xác nhận đã nộp LMS.
