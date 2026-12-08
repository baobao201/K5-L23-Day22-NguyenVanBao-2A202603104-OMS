# Nhóm Day 22 OMS

## Thông tin nhóm

- Tên nhóm
- Level theo LMS
- Ca sáng (`class-a`)
- Mã gói đề `class-a-student`
- [Fork của nhóm trên GitHub](https://github.com/baobao201/K5-L23-Day22-NguyenVanBao-2A202603104-OMS)

## Gói ca sáng và task CVAT

Giải nén gói Coach cấp ngoài fork. Nếu `class-a-student` nằm cạnh thư mục clone, chạy lệnh từ gốc fork sau khi [cài môi trường Python](README.md#cài-và-kiểm-tra).

```powershell
python -m oms_lab install-pack --pack "../class-a-student"
```

- **OMS.** Dùng 20 JPEG gốc `d22_wa01.jpg`–`d22_wa20.jpg` và [cấu hình nhãn OMS](config/cvat_oms_labels.json). Bảo nạp `data/prelabels/work_noisy.xml` vào task OMS chính. Trước khi giao job, mở `d22_wa01.jpg` và `d22_wa11.jpg` để kiểm phần vẽ mới và phần có prelabel.
- **Pose.** Dùng đúng tám JPEG theo mã `w01`, `w03`, `w04`, `w05`, `w08`, `w09`, `w13`, `w20` và [cấu hình nhãn Pose](config/cvat_pose_labels.json). Task Pose bắt đầu trống.
- Giữ JPEG bài làm, gói ZIP, prelabel và bản gán độc lập trên máy lab. Giữ nguyên `qc/pack_manifest.jsonl` do lệnh cài gói tạo để đưa vào [bộ hồ sơ nộp cuối](SUBMISSION.md#tệp-cần-có-trong-fork).

## Thành viên

| STT | Họ tên | MSSV | Vai trò và phần việc |
|---:|---|---|---|
| 1 | Bảo | | Trưởng nhóm. Cài gói, điều phối CVAT và phụ trách export. Sửa OMS `w16`–`w20`. Gán độc lập OMS `w08`, `w11`, `w15`. Phụ trách QC mục 8, tổng hợp báo cáo nhóm, chốt quyết định và kiểm bản nộp. |
| 2 | Hồ Trung Kiên | 2A202603090 | Vẽ OMS `w01`–`w05`. Gán độc lập OMS `w13` và pose `w08`, `w13`, `w20`. Phụ trách QC mục 1, 2, 7 và chuẩn bị bằng chứng về người, ghế trẻ và độ ôm box. |
| 3 | Vũ Duy Khanh | 2A202603142 | Vẽ OMS `w06`–`w10`. Gán pose `w01`, `w03`, `w04`, `w05`. Phụ trách QC mục 3, 4 và ghi phần seat map, manifest, giấy phép SVIRO trong báo cáo nhóm. |
| 4 | Điệp | | Sửa OMS `w11`–`w15`. Gán pose `w08`, `w09`, `w13`, `w20`. Gán độc lập OMS `w17`. Phụ trách QC mục 5, 6 và tổng hợp review log từ ghi chú của các reviewer. |
| 5 | | | |

Giữ các cột của bảng để lệnh tự kiểm đối chiếu MSSV. Nhóm 4 người để trống hàng số 5. Mỗi thành viên nộp một [báo cáo cá nhân](report/team/MSSV_HoTen.md). Trưởng nhóm kiểm danh sách thành viên, báo cáo và tag trước khi nộp.

## Đối chiếu hai lượt gán

| Loại nhãn | Ảnh | Lượt đầu | Lượt độc lập | Người đối chiếu |
|---|---|---|---|---|
| OMS | `w08` | Khanh | Bảo | Kiên |
| OMS | `w11`, `w15` | Điệp | Bảo | Khanh |
| OMS và pose | `w13` | Điệp | Kiên | Khanh |
| OMS | `w17` | Bảo | Điệp | Kiên |
| Pose | `w08`, `w20` | Điệp | Kiên | Bảo |

Mã `wNN` trong bảng tương ứng `d22_waNN.jpg`. Trong CVAT, kiểm danh sách ảnh của từng job trước khi giao. Lượt độc lập bắt đầu từ ảnh gốc trong task trống riêng, giữ riêng hai bản gán cho đến khi cả hai lượt đã export. Reviewer ghi tên JPEG gốc, bất đồng, căn cứ từ ảnh và cách xử lý vào review log. Với pose, kiểm từng người đủ điều kiện trên ảnh và ghi bằng chứng cho ca chưa đủ scope.

## Mốc bàn giao

- **0–45 phút.** Cả nhóm calibration trên bốn ảnh. Bảo kiểm gói, quyền sửa job và quyền export cấp task. Task OMS có bốn job, mỗi job 5 ảnh. Task pose có hai job, mỗi job 4 ảnh. Overlap của hai task là 0.
- **45–150 phút.** Hoàn thành lượt đầu và lượt độc lập. Bảo lưu hai XML `exports/before/` từ hai task chính trước khi sửa theo review. Người gán độc lập bàn giao bản export riêng cho reviewer.
- **150–210 phút.** Reviewer đối chiếu ảnh và hai lượt gán. Bảo điều phối cập nhật hai task chính, export hai XML `exports/after/` rồi chạy `normalize`, `check` và `compare`. Các chủ mục QC điền đủ 8 mục với bằng chứng và người kiểm. Điệp ghép review log.
- **210–240 phút.** Bảo chốt báo cáo, chạy `strip-metadata` và `verify-submission`, kiểm nội dung commit và tag `day22-submission` trên fork public. Mỗi thành viên hoàn thành báo cáo cá nhân theo MSSV và nộp cùng URL fork bằng tài khoản LMS của mình.
