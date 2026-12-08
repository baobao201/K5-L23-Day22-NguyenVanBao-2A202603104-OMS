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

Đã điền phần seat map, manifest và giấy phép trong [báo cáo nhóm](group_report.md) và QC mục 3–4 cho năm ảnh OMS. Với w08, cùng vị trí S3 có hai lớp khác nhau. Giữ cả box trẻ và box ghế trẻ. Cảnh báo `R_PENDING` trên box trẻ đúng với cờ yêu cầu review. Kiên phụ trách đối chiếu w08 khi nhận bản gán riêng của Bảo.

| Ảnh pose | Người và kết quả quan sát | Điểm visible / occluded / outside |
|---|---|---|
| w01 | Người lớn S3. Bản CVAT bàn giao đánh dấu hai hông (ID 12–13) và hai gối gần mép dưới (ID 14–15) là visible. Hai cổ chân ở ngoài khung. | 13 / 2 / 2 |
| w03 | Người lớn S5 cúi đầu, còn thấy mũi và mắt. Người S3 gập sâu sang trái, tóc che mặt và khuỷu tay phía xa bị thân che. Không xác định đủ sáu mốc nhìn thấy kèm một mốc đầu đáng tin để lập skeleton thứ hai. | S5 có 9 / 3 / 5 |
| w04 | Trẻ S3 đủ scope. Thấy mắt, mũi, hai tay và hai chân. Đệm bên ghế che một bên đầu. | 13 / 3 / 1 |
| w05 | Trẻ nằm quay lưng về camera trong nôi S3. Có thể thấy thân và chân, nhưng không định vị được mũi, mắt hay tai trong vùng đầu tối. Giữ frame trong XML pose với 0 skeleton. Cần giữ box trẻ ở OMS của Kiên. | 0 skeleton |

**Các lượt đối chiếu còn chờ**

| Ảnh | Hai bản cần nhận | Dấu hiệu để so trên ảnh gốc |
|---|---|---|
| w11 · OMS | Điệp và Bảo | Hai người ở S3 và S5, người bên phải nghiêng và bị cắt ở mép khung. |
| w15 · OMS | Điệp và Bảo | Người lớn ở S3, trẻ và ghế trẻ ở S5. Kiểm tuổi và cờ review của trẻ. |
| w13 · OMS và pose | Điệp và Kiên | Trẻ ngồi trong ghế ở S3, túi có quai ở S5. Đối chiếu ghế của skeleton với box trẻ và các mốc đầu. |

Những nhận xét trên dựa trên JPEG. Kết quả đồng thuận, bất đồng và nhãn sau sửa sẽ do Khanh ghi khi có hai lượt export cho từng ảnh.

## Bằng chứng

- Hai job cá nhân đã hoàn thành trên máy lab. [OMS, job 43](http://localhost:8080/tasks/44/jobs/43) · [Pose, job 44](http://localhost:8080/tasks/45/jobs/44)
- OMS w08 có `2e0451039b057f52-b1` (trẻ S3), `-b2` (ghế trẻ S3) và `-b3` (người lớn S5). Pose w04 có `7fceb871ac636a18-p1` (trẻ S3).
- Trên nhánh `khanh/day22-before`, hai XML chứa phần lượt đầu của Khanh để Bảo ghép theo tên JPEG vào task chính của nhóm. Cả hai được xuất ở cấp task theo định dạng CVAT for images 1.1, tắt Save images và bỏ metadata. [OMS · w06 đến w10](../../exports/before/OMS_Khanh_w06-w10.xml) · [Pose · w01, w03, w04, w05](../../exports/before/Pose_Khanh_w01_w03_w04_w05.xml)
- Checker trên bản export trả về 9 ảnh, 9 box, 3 skeleton, 0 ERROR và 1 REVIEW. Cảnh báo duy nhất nằm ở w08. [Phiếu QC](../../qc/qc_form.csv) · [Review log](../../qc/review_log.csv)
- Trong thư mục gốc của fork, kích hoạt môi trường của bài rồi chạy lại hai lệnh sau.

```powershell
python -m oms_lab normalize --input exports/before --manifest qc/pack_manifest.jsonl --out work/khanh/normalized
python -m oms_lab check --input work/khanh/normalized --out reports/khanh --config config/lab.yaml --fail-on-confirmed-errors
```
