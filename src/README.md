# Mã bài làm

Đặt mã công cụ hoặc thí nghiệm bonus trong thư mục này nếu nhóm thực hiện. Ghi lệnh chạy, đầu vào và kết quả có thể tái hiện trong báo cáo.

## Công cụ kiểm bàn giao của Bảo

Chạy từ môi trường Python đã cài `requirements.txt`, sau khi `install-pack` tạo manifest và nhóm đã export XML thật:

```powershell
& .\.venv\Scripts\python.exe src/check_handoff.py --phase before
& .\.venv\Scripts\python.exe src/check_handoff.py --phase after
& .\.venv\Scripts\python.exe src/check_handoff.py --phase final
```

- `before`: kiểm hai XML lượt đầu; cho phép checker báo ERROR để nhóm review.
- `after`: kiểm lại cả hai lượt, dừng nếu bản sau còn ERROR, so sánh thống kê.
- `final`: làm như `after`, sau đó **xóa metadata CVAT trong bốn XML** và kiểm cấu trúc hồ sơ nộp.

Thiếu manifest/XML thì dừng trước khi chạy lệnh. Mọi lỗi CLI giữ nguyên exit code và dừng quy trình. Kết quả sinh trong `work/` và `reports/`; không sửa nhãn hay tự điền QC. `before`/`after` giữ nguyên XML nguồn. Không tự commit, push hoặc tạo tag.

```powershell
& .\.venv\Scripts\python.exe -m pytest tests/test_handoff.py -q --basetemp=work/pytest-handoff
```

Các test kiểm thứ tự lệnh, chặn khi thiếu đầu vào, dừng khi lỗi và giới hạn bước xóa metadata. Chưa kiểm trên gói ca sáng thực tế. Công cụ tái sử dụng CLI của lab, không tính accuracy so gold, không thay việc xem ảnh và chưa có điểm bonus được xác nhận.
