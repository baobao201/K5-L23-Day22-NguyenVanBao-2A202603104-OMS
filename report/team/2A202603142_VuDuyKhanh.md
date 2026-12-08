# Báo cáo cá nhân Day 22 OMS · Vũ Duy Khanh

**MSSV 2A202603142 · Ca sáng · Gói class-a-student**

## Phần việc phụ trách

Lượt đầu gồm OMS `w06–w10` và pose `w01, w03, w04, w05`. Hai job cá nhân chạy trên CVAT local với cùng JPEG và cấu hình nhãn của nhóm. Codex hỗ trợ đọc ảnh, đặt nhãn, nạp vào CVAT, kiểm lại bản export và soạn hồ sơ này. Tên ảnh trong bảng viết tắt theo quy ước `w08 = d22_wa08.jpg`.

| Ảnh OMS | Nhãn trong bản export | Căn cứ |
|---|---|---|
| w06, w07 | Mỗi ảnh một `child_seat` tại S3 | Thấy đệm và lòng ghế trống. Các dải đệm ở w06 thuộc ghế trẻ. |
| w08 | S3 có một trẻ và một ghế trẻ. S5 có một người lớn. | Trẻ ngồi trong đệm ghế riêng, một tay che mặt. Gán `child`, bật `can_review` và để `belt=unknown`. Ngực người lớn ở S5 nhìn rõ, không thấy dây chéo vai–hông. |
| w09 | S3 có ghế trẻ trống. S5 có một người lớn. | Quai ngang thuộc ghế trẻ. Người lớn nghiêng sang cửa phải, hông vẫn ở S5. Góc nhìn khuất thân trước nên `belt=unknown`. |
| w10 | Hai `item`, một tại S3 và một tại S5 | Hộp ở bên trái và túi có quai ở bên phải đều đặt trên bệ ghế. |

## Đóng góp và kiểm chéo

Đã kiểm SHA-256 của 20 JPEG theo manifest. Mỗi ảnh dùng một nguồn OMS để kiểm mục 3–4: [Kiên sau sửa · w01–w05](../../exports/after/OMS_Kien_w01-w05.xml), [Khanh lượt đầu · w06–w10](../../exports/before/OMS_Khanh_w06-w10.xml), [Điệp lượt đầu · w11–w15](../../exports/before/OMS_Diep_w11-w15.xml) và [Bảo lượt đầu · w16–w20](../../exports/before/OMS_Bao_w16-w20.xml).

- **Mục 3 — ghế.** Đã kiểm 20/20 ảnh. Các mã ghế ở w01–w15 khớp seat map. Ở w12, người cúi bên trái ở S3, thùng carton trên bệ phải ở S5. Ở w14 chỉ có một người lớn ở S3. Cả 13 box của Bảo ở w16–w20 đều đảo S3/S5. Giữ kết quả `no` đến khi kiểm bản sau sửa. [Review log](../../qc/review_log.csv)
- **Mục 4 — tuổi và cờ review.** Đã kiểm cả 20 box người trên 20 ảnh. Có 12 người lớn và 8 trẻ. Cả 8 trẻ ngồi hoặc nằm trong ghế trẻ và bật `can_review=true`. Hai trẻ trong phần Điệp nằm ở w13 (S3) và w15 (S5). [Phiếu QC](../../qc/qc_form.csv)
- **w08.** Hai lượt đều có box trẻ và ghế trẻ. Theo ảnh gốc, cả hai ở S3 và người lớn ở S5. Hai XML khác nhau về ghế, dây của người lớn và cờ che khuất của trẻ. Kiên đã có đủ hai lượt để phân xử. [Bản độc lập của Bảo](../../exports/independent/OMS_Bao_w08_w11_w15.xml)

| Ảnh pose | Người và kết quả quan sát | Điểm visible / occluded / outside |
|---|---|---|
| w01 | Người lớn S3. Bản CVAT bàn giao đánh dấu hai hông (ID 12–13) và hai gối gần mép dưới (ID 14–15) là visible. Hai cổ chân ở ngoài khung. | 13 / 2 / 2 |
| w03 | OMS sau sửa có hai người lớn S3 và S5. Người S3 gập sâu sang trái, tóc che mặt và tay xa khuất. Trên vùng cắt tăng tương phản vẫn chưa xác định đủ sáu mốc nhìn thấy kèm một mốc đầu. Người S5 thấy mũi và mắt, box `9a8d59567e9aa209-b2` khớp skeleton `-p1` theo ghế. | S5 có 9 / 3 / 5 |
| w04 | Trẻ S3 đủ scope. Thấy mắt, mũi, hai tay và hai chân. Đệm bên ghế che một bên đầu. | 13 / 3 / 1 |
| w05 | Trẻ trong nôi S3. Thấy thân và chân, kể cả khi tăng tương phản vẫn không định vị được mũi, mắt hay tai. Pose giữ frame trống. Đã kiểm box trẻ `ccd364e53932983f-b2` tại `[168,381,343,595]` trong OMS sau sửa của Kiên, cùng S3 với ghế trẻ `-b1`. | 0 skeleton |

### Kết quả đối chiếu hai lượt

Mã `b1`, `b2`, `b3` trong bảng theo thứ tự box của **Điệp** trên từng ảnh. Khanh ghép box độc lập theo lớp và vị trí trên JPEG vì thứ tự trong hai XML có thể khác. IoU đo độ chồng lấp giữa hai lượt.

| Ảnh | Kết quả trên ảnh gốc | Quyết định cho bản sau sửa |
|---|---|---|
| w11 · OMS | Hai người lớn. Hông b2 ở S3, hông b1 ở S5. Bảo đảo mã hai ghế. IoU của b2 và b1 lần lượt là 0.990 và 0.972. | Giữ box và ghế của Điệp. S3 thấy ngực áo không có dây chéo, giữ `not_fastened`. Người S5 nghiêng ra cửa và bị cắt mép, vai và tay che đường dây qua thân trước. Giữ `occluded=1`, đổi `belt` của b1 sang `unknown`. |
| w15 · OMS | Người lớn b2 ở S3, trẻ b3 và ghế trẻ b1 ở S5. Bảo đảo ghế của cả ba box. IoU lần lượt là 0.988, 0.947, 0.924. | Giữ bản Điệp. Hai thân trước nhìn thấy rõ, đều `not_fastened`. Trẻ bật `can_review`, ghế trẻ bị che có `occluded=1`. |
| w13 · OMS | Hai lượt cùng có túi b1 ở S5, ghế trẻ b2 và trẻ b3 ở S3. IoU lần lượt là 0.858, 0.842, 0.987. | Giữ bản Điệp. Box ghế bắt đầu từ x=69, bao cả mép đệm ở góc dưới trái. Trẻ che lòng ghế. Thấy rõ mặt trước của yếm, giữ `not_fastened` và `can_review=true`. |
| w13 · Pose | Cả hai lượt có đúng 1 skeleton S3, đủ 17 ID. Điệp có 16 visible / 0 occluded / 1 outside, Kiên có 15 / 2 / 0. | Giữ tai xa (ID 5) `outside` vì không định vị được phía sau đầu. Tay che hông phải ảnh (ID 12), chọn `occluded` tại (265.80, 544.74). Sau sửa dự kiến 15 / 1 / 1. |

Trên w13, chín ID cùng visible (2, 3, 4, 7, 8, 9, 10, 11, 13) cách nhau tối đa 5 px. Sáu ID còn lại cùng visible lệch 6.2–12.5 px. So hai lớp điểm với JPEG, giữ mũi (1), vai (6) và gối (14, 15) của Điệp. Với cổ chân phải và trái ảnh (16, 17), dùng vị trí của Kiên tại (242.98, 608.19) và (151.99, 611.42), sát chỗ ống quần tiếp giáp bàn chân. Điệp phụ trách sửa job OMS w11 và Pose w13 rồi xuất XML. Review log ghi riêng quyết định đã chốt và việc kiểm bản sau sửa còn mở.

Các bản dùng để đối chiếu: [OMS Điệp](../../exports/before/OMS_Diep_w11-w15.xml) · [Pose Điệp](../../exports/before/Pose_Diep_w08_w09_w13_w20.xml) · [OMS Bảo](../../exports/independent/OMS_Bao_w08_w11_w15.xml) · [OMS Kiên](../../exports/independent/OMS_Kien_w13.xml) · [Pose Kiên](../../exports/independent/Pose_Kien_w08_w13_w20.xml).

## Bằng chứng

- Hai job cá nhân đã hoàn thành trên máy lab. [OMS, job 43](http://localhost:8080/tasks/44/jobs/43) · [Pose, job 44](http://localhost:8080/tasks/45/jobs/44)
- OMS w08 có `2e0451039b057f52-b1` (trẻ S3), `-b2` (ghế trẻ S3) và `-b3` (người lớn S5). Pose w04 có `7fceb871ac636a18-p1` (trẻ S3).
- Hai XML dưới đây là lượt gán đầu tiên của Khanh. Bảo có thể ghép các nhãn vào task chính của nhóm theo tên JPEG. Cả hai được xuất ở cấp task theo định dạng CVAT for images 1.1, tắt Save images và bỏ metadata. [OMS · w06 đến w10](../../exports/before/OMS_Khanh_w06-w10.xml) · [Pose · w01, w03, w04, w05](../../exports/before/Pose_Khanh_w01_w03_w04_w05.xml)
- Checker trên bản export trả về 9 ảnh, 9 box, 3 skeleton, 0 ERROR và 1 REVIEW. Cảnh báo duy nhất nằm ở w08. [Phiếu QC](../../qc/qc_form.csv) · [Review log](../../qc/review_log.csv)
- Checker trên bốn bản OMS dùng cho QC và hai bản Pose lượt đầu trả về 20 ảnh, 41 box, 8 skeleton, 0 ERROR và 8 R_PENDING. Mỗi cảnh báo khớp với một box trẻ có cờ review. Lỗi đảo S3/S5 ở w16–w20 được phát hiện khi đọc ảnh.
- Chạy từ thư mục gốc của fork. Thư mục đầu vào mới cho mỗi lần chạy chỉ chứa hai XML đã bàn giao của Khanh.

```powershell
$qcInput = Join-Path 'work/khanh/recheck' ([guid]::NewGuid().ToString())
New-Item -ItemType Directory -Path $qcInput -Force | Out-Null
Copy-Item -LiteralPath 'exports/before/OMS_Khanh_w06-w10.xml','exports/before/Pose_Khanh_w01_w03_w04_w05.xml' -Destination $qcInput
& .\.venv\Scripts\python.exe -m oms_lab normalize --input $qcInput --manifest qc/pack_manifest.jsonl --out work/khanh/recheck/normalized
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
& .\.venv\Scripts\python.exe -m oms_lab check --input work/khanh/recheck/normalized --out reports/khanh/recheck --config config/lab.yaml --fail-on-confirmed-errors
```
