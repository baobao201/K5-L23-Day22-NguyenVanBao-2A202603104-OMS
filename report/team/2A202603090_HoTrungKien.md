# Báo cáo cá nhân Day 22 OMS · Hồ Trung Kiên

**MSSV 2A202603090 · Ca sáng (`class-a`) · Gói `class-a-student`**

## Phần việc phụ trách

1. **Gán nhãn chính OMS (vẽ mới từ ảnh trống trên CVAT local — Job 18):**
   - Phạm vi: 5 ảnh `d22_wa01.jpg` – `d22_wa05.jpg` (`w01`–`w05`), xuất định dạng CVAT for images 1.1 và xóa `<meta>`.
2. **Gán nhãn độc lập lần 2 (trên các job độc lập trống trên CVAT local, không mở XML lượt 1):**
   - **OMS độc lập (Job 23):** `d22_wa13.jpg` (`w13`) để Khanh đối chiếu với bản của Điệp.
   - **Pose 17 điểm độc lập (Job 22):** `d22_wa08.jpg`, `d22_wa13.jpg`, `d22_wa20.jpg` (`w08`, `w13`, `w20`) để Bảo đối chiếu `w08, w20` và Khanh đối chiếu `w13`.
3. **Đối chiếu chéo (Reviewer OMS):**
   - Phụ trách đối chiếu `d22_wa08.jpg` (Khanh vs Bảo) và `d22_wa17.jpg` (Bảo vs Điệp), cập nhật vào [review_log.csv](../../qc/review_log.csv).
4. **Phụ trách Phiếu QC 4 ([qc_form.csv](../../qc/qc_form.csv)):**
   - Kiểm tra toàn bộ 20 ảnh của gói `class-a` và điền bằng chứng cho **Mục 1** (độ phủ `person` kể cả trẻ em), **Mục 2** (độ phủ `child_seat` kể cả ghế trống) và **Mục 7** (độ ôm khít box theo phần nhìn thấy và cờ `occluded`).
   - *Ghi chú công cụ theo `RULES.md`:* Các box và skeleton được gán thủ công trên CVAT local; sử dụng Antigravity AI hỗ trợ chạy `oms_lab` kiểm lỗi schema, tăng tương phản kiểm vùng tối trên ảnh SVIRO và định dạng hồ sơ báo cáo/CSV.

## Đóng góp và kiểm chéo

- **Phát hiện và khắc phục ca tối sâu `d22_wa05.jpg` giữa bản `before` và `after` (`w01`–`w05`):**
  - Ở lượt đầu ([OMS_Kien_w01-w05.xml (before)](../../exports/before/OMS_Kien_w01-w05.xml)), vùng ghế `S3` của `d22_wa05.jpg` rất tối nên chỉ mới vẽ `child_seat` (`S3`). Khi tăng sáng/tương phản rà soát **QC Mục 1** (đồng thời khớp với ghi chú kiểm chéo của Khanh ở phần Pose `w05`), tôi xác nhận có **trẻ sơ sinh nằm trong ghế nôi `S3`** (lộ hai bàn chân đi tất hướng lên lưng ghế và phần thân tại `[168.00, 381.00, 343.00, 595.00]`).
  - Đã bổ sung box `person` (`seat=S3`, `age=child`, `belt=unknown`, `can_review=true`, `occluded=0`) và chuẩn hóa cờ `occluded=1` cho `child_seat` có trẻ ngồi (`w04 S3`, `w05 S3`) cùng `person` sát mép trái (`w03 S3`) vào bản sau rà soát [OMS_Kien_w01-w05.xml (after)](../../exports/after/OMS_Kien_w01-w05.xml), giúp nhóm tránh lỗi `missed_child` dẫn tới `Rework`.
- **Gán độc lập `w13` (OMS + Pose) và `w08, w20` (Pose 17):**
  - Trên `d22_wa13.jpg` ([OMS_Kien_w13.xml](../../exports/independent/OMS_Kien_w13.xml)), vẽ đủ 3 box: `child_seat` ở `S3`, `person` (`age=child, can_review=true`) ở `S3` (mà `work_noisy.xml` gốc cố ý bỏ sót) và `item` túi xách ở `S5`.
  - Trên 3 ảnh Pose độc lập ([Pose_Kien_w08_w13_w20.xml](../../exports/independent/Pose_Kien_w08_w13_w20.xml)), vẽ 4 skeleton tuân thủ ID chẵn (`2..16`) bên phải ảnh, ID lẻ (`3..17`) bên trái ảnh: `w08` có 2 skeleton ở `S3` (trẻ em, đủ 17 điểm trong khung) và `S5` (người lớn, 2 cổ chân ID `16, 17` ngoài mép dưới đặt `outside=1`); `w13` có 1 skeleton trẻ sơ sinh ở `S3`; `w20` có 1 skeleton trẻ em ở `S5`.
- **Kiểm chéo cho thành viên khác (`d22_wa08.jpg` và `d22_wa17.jpg`):**
  - **Đã kiểm lượt đầu `d22_wa08.jpg` của Khanh** ([OMS_Khanh_w06-w10.xml](../../exports/before/OMS_Khanh_w06-w10.xml)): Xác nhận Khanh đã gán đủ 3 box đúng vị trí và mã ghế (`2e0451039b057f52-b1` trẻ `S3` `can_review=true`, `-b2` ghế trẻ `S3` `occluded=1`, `-b3` người lớn `S5` `belt=not_fastened`); ghi chú nhỏ để chốt cùng bản độc lập của Bảo là thân trẻ `-b1` nhìn thấy trọn từ đầu tới giày nên có thể đặt `occluded=0`.
  - **Chuẩn bị căn cứ chốt `d22_wa17.jpg` (Bảo vs Điệp):** Đối chiếu `work_noisy.xml` với ảnh gốc phát hiện prelabel thiếu hẳn box `person` (`age=child, can_review=true`) ngồi trên ghế trẻ `S3` và gán sai `occluded=1` cho chiếc `child_seat` đỏ-đen trống hoàn toàn ở `S5`; đã ghi sẵn tiêu chí nghiệm thu vào `qc/review_log.csv` để chốt ngay khi Bảo và Điệp đẩy XML lên.

## Bằng chứng

- **Các tệp XML bàn giao (đã làm sạch `<meta>`, kiểm qua `oms_lab check` đạt `0 ERROR`):**
  - Lượt đầu OMS `w01`–`w05` (5 ảnh, 7 box): [exports/before/OMS_Kien_w01-w05.xml](../../exports/before/OMS_Kien_w01-w05.xml)
  - Sau rà soát QC OMS `w01`–`w05` (5 ảnh, 8 box): [exports/after/OMS_Kien_w01-w05.xml](../../exports/after/OMS_Kien_w01-w05.xml)
  - OMS độc lập `w13` (1 ảnh, 3 box): [exports/independent/OMS_Kien_w13.xml](../../exports/independent/OMS_Kien_w13.xml)
  - Pose 17 độc lập `w08, w13, w20` (3 ảnh, 4 skeleton): [exports/independent/Pose_Kien_w08_w13_w20.xml](../../exports/independent/Pose_Kien_w08_w13_w20.xml)
- **Hồ sơ QC & Review:** Mục `1`, `2`, `7` trong [qc_form.csv](../../qc/qc_form.csv) và 4 dòng ghi nhận của `Kien` trong [review_log.csv](../../qc/review_log.csv).
- **Lệnh kiểm chứng lại phần gán nhãn:**

```powershell
python -m oms_lab normalize --input exports/before --manifest work/images.jsonl --out work/check_before
python -m oms_lab check --input work/check_before --out reports/check_before --config config/lab.yaml --fail-on-confirmed-errors
python -m oms_lab normalize --input exports/after/OMS_Kien_w01-w05.xml --manifest work/images.jsonl --out work/check_kien_after
python -m oms_lab check --input work/check_kien_after --out reports/check_kien_after --config config/lab.yaml --fail-on-confirmed-errors
```
