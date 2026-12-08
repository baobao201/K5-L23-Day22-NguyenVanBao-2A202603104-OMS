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

- **OMS.** Mỗi người mở task hoặc job của mình trên CVAT lớp cấp, dùng JPEG gốc và [cấu hình nhãn OMS](config/cvat_oms_labels.json). `w01`–`w10` bắt đầu trống. Với `w11`–`w20`, tiếp tục từ prelabel của gói và kiểm lại nhãn trên ảnh. Các task đã có nhãn được dùng tiếp để export phần việc của từng người.
- **Pose.** Khanh và Điệp làm nhóm ảnh đã giao trên task Pose riêng, dùng [cấu hình nhãn Pose](config/cvat_pose_labels.json). Lượt Pose bắt đầu trống.
- Giữ JPEG bài làm, gói ZIP và prelabel trên máy lab. Giữ riêng các bản gán độc lập đến khi reviewer nhận đủ hai lượt. Giữ nguyên `qc/pack_manifest.jsonl` do lệnh cài gói tạo để đưa vào [bộ hồ sơ nộp cuối](SUBMISSION.md#tệp-cần-có-trong-fork).

## Thành viên

| STT | Họ tên | MSSV | Vai trò và phần việc |
|---:|---|---|---|
| 1 | Nguyễn Văn Bảo | 2A202603104 | Trưởng nhóm. Cài gói, điều phối CVAT và phụ trách export. Sửa OMS `w16`–`w20`. Gán độc lập OMS `w08`, `w11`, `w15`. Phụ trách QC mục 8, tổng hợp báo cáo nhóm, chốt quyết định và kiểm bản nộp. |
| 2 | Hồ Trung Kiên | 2A202603090 | Vẽ OMS `w01`–`w05`. Gán độc lập OMS `w13` và pose `w08`, `w13`, `w20`. Phụ trách QC mục 1, 2, 7 và chuẩn bị bằng chứng về người, ghế trẻ và độ ôm box. |
| 3 | Vũ Duy Khanh | 2A202603142 | Vẽ OMS `w06`–`w10`. Gán pose `w01`, `w03`, `w04`, `w05`. Phụ trách QC mục 3, 4 và ghi phần seat map, manifest, giấy phép SVIRO trong báo cáo nhóm. |
| 4 | Nguyễn Tuấn Điệp | 2A202603057 | Sửa OMS `w11`–`w15`. Gán pose `w08`, `w09`, `w13`, `w20`. Gán độc lập OMS `w17`. Phụ trách QC mục 5, 6 và tổng hợp review log từ ghi chú của các reviewer. |
| 5 | | | |

Giữ các cột của bảng để lệnh tự kiểm đối chiếu MSSV. Nhóm 4 người để trống hàng số 5. Mỗi thành viên nộp một [báo cáo cá nhân](report/team/MSSV_HoTen.md). Trưởng nhóm kiểm danh sách thành viên, báo cáo và tag trước khi nộp.

## Ghép XML từ các task trên CVAT riêng

Mỗi người có thể gán, lưu và export ngay khi xong phần của mình. Chọn **CVAT for images 1.1**, tắt **Save images** nếu có và lấy `annotations.xml` từ ZIP. Để bàn giao qua Git, lưu XML lượt đầu trong `exports/before/` với tên chứa người gán và phạm vi ảnh, ví dụ `OMS_Bao_w16-w20.xml`. Nếu có bản sửa, bàn giao XML mới trong `exports/after/`. Người nhận pull và mở XML theo đường dẫn đó.

Khi ghép, người phụ trách sao chép và đổi tên các XML trên máy mình theo bảng sau.

| Thành viên | OMS | Pose |
|---|---|---|
| Bảo | `oms_bao.xml` | |
| Kiên | `oms_kien.xml` | |
| Khanh | `oms_khanh.xml` | `pose_khanh.xml` |
| Điệp | `oms_diep.xml` | `pose_diep.xml` |

Đặt các bản sao lượt đầu trong `work/team_exports/before/` và các bản sao cuối trong `work/team_exports/after/`. Thư mục `work/` là đầu vào local của lệnh ghép và được Git bỏ qua. Với phần giữ nguyên sau review, dùng lại XML lượt đầu cho thư mục `after`. Sau khi hai lượt của ảnh đã được xuất riêng, có thể bàn giao XML độc lập cho reviewer qua `exports/independent/`. Bản bàn giao qua Git cần được bỏ metadata CVAT.

Chạy lệnh tương ứng từ gốc repo khi đủ sáu tệp của lượt đó.

```powershell
& .\.venv\Scripts\python.exe -m scripts.ghep_xml_nhom before
& .\.venv\Scripts\python.exe -m scripts.ghep_xml_nhom after
```

Lệnh lấy đúng ảnh của mỗi người theo bảng phân công, kể cả khi CVAT export cả các ảnh ngoài phạm vi của họ. Kết quả của mỗi lượt là `oms.xml` đủ 20 ảnh và `pose.xml` đúng 8 ảnh trong thư mục tương ứng dưới `exports/`.

## Đối chiếu hai lượt gán

| Loại nhãn | Ảnh | Lượt đầu | Lượt độc lập | Người đối chiếu |
|---|---|---|---|---|
| OMS | `w08` | Khanh | Bảo | Kiên |
| OMS | `w11`, `w15` | Điệp | Bảo | Khanh |
| OMS và pose | `w13` | Điệp | Kiên | Khanh |
| OMS | `w17` | Bảo | Điệp | Kiên |
| Pose | `w08`, `w20` | Điệp | Kiên | Bảo |

Mã `wNN` trong bảng tương ứng `d22_waNN.jpg`. Lượt độc lập bắt đầu từ ảnh gốc trong task trống riêng. Hai người gán song song và giữ riêng hai bản cho đến khi cả hai đã export. Reviewer có thể bắt đầu khi nhận đủ hai bản của ảnh mình kiểm. Ghi tên JPEG gốc, bất đồng, căn cứ từ ảnh và cách xử lý vào review log. Với Pose, kiểm từng người đủ điều kiện và ghi bằng chứng cho ca chưa đủ scope. Nếu có đổi người gán, ghi người thực tế trong bảng và giao việc đối chiếu cho người thứ ba.

## Mốc bàn giao

- **0–45 phút.** Cả nhóm calibration trên bốn ảnh. Mỗi người kiểm gói, phạm vi ảnh và quyền export trên CVAT của mình.
- **45–150 phút.** Hoàn thành lượt đầu và lượt độc lập song song. Mỗi người lưu bản export lượt đầu của mình trước khi sửa theo review. Bảo ghép các bản lượt đầu vào `exports/before/`.
- **150–210 phút.** Reviewer đối chiếu ảnh và hai lượt gán. Người phụ trách sửa nhãn trong task của mình rồi export lại phần đã sửa. Bảo ghép bản cuối vào `exports/after/` rồi chạy `normalize`, `check` và `compare`. Các chủ mục QC điền đủ 8 mục với bằng chứng và người kiểm. Điệp ghép review log.
- **210–240 phút.** Bảo chốt báo cáo, chạy `strip-metadata` và `verify-submission`, kiểm nội dung commit và tag `day22-submission` trên fork public. Mỗi thành viên hoàn thành báo cáo cá nhân theo MSSV và nộp cùng URL fork bằng tài khoản LMS của mình.
