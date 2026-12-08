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

Đã đối chiếu 20 JPEG với SHA-256 trong manifest và ghi phần seat map, dữ liệu, giấy phép SVIRO trong [báo cáo nhóm](group_report.md). Để kiểm QC mục 3–4, dùng một bản OMS cho mỗi ảnh đã bàn giao: [Kiên sau sửa · w01–w05](../../exports/after/OMS_Kien_w01-w05.xml), [Khanh lượt đầu · w06–w10](../../exports/before/OMS_Khanh_w06-w10.xml) và [Bảo lượt đầu · w16–w20](../../exports/before/OMS_Bao_w16-w20.xml).

- **Mục 3 — ghế.** Cả 10 ảnh w01–w10 khớp seat map. Cả 13 box ở w16–w20 đều ghi ngược S3/S5. Ví dụ ở w19, túi `d040befb22eec86a-b1` nằm trên bệ trái (S3), hông người lớn `-b2` ở bệ phải (S5). Đã ghi mã box và chiều sửa cho từng ảnh để Bảo xuất bản sau sửa. [Review log](../../qc/review_log.csv)
- **Mục 4 — tuổi và cờ review.** Trong 15 ảnh trên có 7 người lớn và 6 trẻ. Cả 6 trẻ đều ngồi hoặc nằm trong ghế trẻ và đều có `can_review=true`. Checker trả 6 `R_PENDING` đúng các box trẻ ở w04, w05, w08, w17, w18, w20. Phần OMS chính còn thiếu w11–w15. [Phiếu QC](../../qc/qc_form.csv)
- **w08.** Hai lượt đều có box trẻ và ghế trẻ. Theo ảnh gốc, cả hai ở S3 và người lớn ở S5. Hai XML khác nhau về ghế, dây của người lớn và cờ che khuất của trẻ. Kiên đã có đủ hai lượt để phân xử. [Bản độc lập của Bảo](../../exports/independent/OMS_Bao_w08_w11_w15.xml)

| Ảnh pose | Người và kết quả quan sát | Điểm visible / occluded / outside |
|---|---|---|
| w01 | Người lớn S3. Bản CVAT bàn giao đánh dấu hai hông (ID 12–13) và hai gối gần mép dưới (ID 14–15) là visible. Hai cổ chân ở ngoài khung. | 13 / 2 / 2 |
| w03 | OMS sau sửa có hai người lớn S3 và S5. Người S3 gập sâu sang trái, tóc che mặt và tay xa khuất. Trên vùng cắt tăng tương phản vẫn chưa xác định đủ sáu mốc nhìn thấy kèm một mốc đầu. Người S5 thấy mũi và mắt, box `9a8d59567e9aa209-b2` khớp skeleton `-p1` theo ghế. | S5 có 9 / 3 / 5 |
| w04 | Trẻ S3 đủ scope. Thấy mắt, mũi, hai tay và hai chân. Đệm bên ghế che một bên đầu. | 13 / 3 / 1 |
| w05 | Trẻ trong nôi S3. Thấy thân và chân, kể cả khi tăng tương phản vẫn không định vị được mũi, mắt hay tai. Pose giữ frame trống. Đã kiểm box trẻ `ccd364e53932983f-b2` tại `[168,381,343,595]` trong OMS sau sửa của Kiên, cùng S3 với ghế trẻ `-b1`. | 0 skeleton |

**Các ảnh Khanh phụ trách đối chiếu hai lượt**

| Ảnh | Bản độc lập đã kiểm với JPEG | Kết quả và phần còn chờ |
|---|---|---|
| w11 · OMS | Bảo · hai box adult, cả hai ghi `belt=unknown`. | Theo hông, `865da63d190cf090-b1` ở S3, `-b2` ở S5. Bản độc lập ghi đảo hai ghế. Chờ OMS của Điệp. |
| w15 · OMS | Bảo · trẻ `74ee075b719f8332-b1` bật `can_review`, cùng ghế trẻ `-b2`. | Trẻ và ghế trẻ ở S5, người lớn `-b3` ở S3. Bản độc lập đảo ghế của cả ba box. Chờ OMS của Điệp. |
| w13 · OMS và Pose | Kiên · ghế trẻ `a227a59d85cedf62-b1` và trẻ `-b3` ở S3, túi `-b2` ở S5. Trẻ có `age=child`, `belt=unknown`, `can_review=true`. | Skeleton `-p1` ở S3, đủ 17 ID, có 15 visible và 2 occluded (ID 5, 12). Ảnh thấy mũi và tai bên phải ảnh. Chờ OMS và Pose của Điệp để đối chiếu box, thuộc tính, vị trí và trạng thái từng điểm. |

Nguồn đối chiếu là [OMS độc lập của Bảo](../../exports/independent/OMS_Bao_w08_w11_w15.xml), [OMS w13 của Kiên](../../exports/independent/OMS_Kien_w13.xml) và [Pose độc lập của Kiên](../../exports/independent/Pose_Kien_w08_w13_w20.xml). Cả bốn đối chiếu hai lượt còn mở trong khi chờ bản đầu của Điệp.

## Bằng chứng

- Hai job cá nhân đã hoàn thành trên máy lab. [OMS, job 43](http://localhost:8080/tasks/44/jobs/43) · [Pose, job 44](http://localhost:8080/tasks/45/jobs/44)
- OMS w08 có `2e0451039b057f52-b1` (trẻ S3), `-b2` (ghế trẻ S3) và `-b3` (người lớn S5). Pose w04 có `7fceb871ac636a18-p1` (trẻ S3).
- Hai XML dưới đây là lượt gán đầu tiên của Khanh. Bảo có thể ghép các nhãn vào task chính của nhóm theo tên JPEG. Cả hai được xuất ở cấp task theo định dạng CVAT for images 1.1, tắt Save images và bỏ metadata. [OMS · w06 đến w10](../../exports/before/OMS_Khanh_w06-w10.xml) · [Pose · w01, w03, w04, w05](../../exports/before/Pose_Khanh_w01_w03_w04_w05.xml)
- Checker trên bản export trả về 9 ảnh, 9 box, 3 skeleton, 0 ERROR và 1 REVIEW. Cảnh báo duy nhất nằm ở w08. [Phiếu QC](../../qc/qc_form.csv) · [Review log](../../qc/review_log.csv)
- Chạy từ thư mục gốc của fork. Thư mục đầu vào mới cho mỗi lần chạy chỉ chứa hai XML đã bàn giao của Khanh.

```powershell
$qcInput = Join-Path 'work/khanh/recheck' ([guid]::NewGuid().ToString())
New-Item -ItemType Directory -Path $qcInput -Force | Out-Null
Copy-Item -LiteralPath 'exports/before/OMS_Khanh_w06-w10.xml','exports/before/Pose_Khanh_w01_w03_w04_w05.xml' -Destination $qcInput
& .\.venv\Scripts\python.exe -m oms_lab normalize --input $qcInput --manifest qc/pack_manifest.jsonl --out work/khanh/recheck/normalized
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
& .\.venv\Scripts\python.exe -m oms_lab check --input work/khanh/recheck/normalized --out reports/khanh/recheck --config config/lab.yaml --fail-on-confirmed-errors
```
