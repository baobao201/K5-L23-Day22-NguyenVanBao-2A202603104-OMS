# Báo cáo cá nhân Day 22 OMS · Nguyễn Tuấn Điệp

**MSSV 2A202603057 · Ca sáng (`class-a`) · Gói `class-a-student`**

## Phần việc phụ trách

Theo phân công tại [TEAM.md](../../TEAM.md), tôi phụ trách các đầu việc sau trên CVAT local (`960 × 640`, ảnh gốc gói `class-a-student`):

- **Sửa OMS lượt đầu (`w11`–`w15`):** Rà soát và sửa toàn bộ lỗi cố ý từ prelabel `work_noisy.xml` trên 5 ảnh `d22_wa11.jpg` đến `d22_wa15.jpg` (Task `#19`, Job `#20`).
- **Gán OMS độc lập (`w17`):** Tự gán từ ảnh gốc `d22_wa17.jpg` trong một task CVAT trống (không nạp prelabel) để Kiên đối chiếu hai lượt với phần của Bảo.
- **Gán Pose 17 điểm lượt đầu (`w08`, `w09`, `w13`, `w20`):** Vẽ skeleton `person` trên 4 ảnh được giao (Task `#21`, Job `#24`), tuân thủ quy ước ID lẻ bên trái ảnh, ID chẵn bên phải ảnh và gắn `outside=1` cho điểm ngoài khung.
- **Phiếu QC mục 5–6 và tổng hợp review log:** Rà thuộc tính `belt` (Mục 5) và `item` (Mục 6) trên toàn bộ 20 ảnh OMS của nhóm trong [qc_form.csv](../../qc/qc_form.csv), đồng thời cập nhật kết quả đối chiếu hai lượt vào [review_log.csv](../../qc/review_log.csv).
- *Ghi chú công cụ theo `RULES.md`:* Toàn bộ box OMS và skeleton Pose được tôi vẽ và chỉnh trực tiếp trên CVAT local. Antigravity AI hỗ trợ rà soát khung hình trước khi export, tách đúng lát cắt ảnh theo phân công, bỏ thẻ `<meta>`, chạy lệnh `oms_lab` kiểm schema và biên tập định dạng CSV/báo cáo từ số liệu thật.

## Đóng góp và kiểm chéo

### 1. Sửa OMS lượt đầu (`w11`–`w15`) và gán độc lập (`w17`)

Trong quá trình rà 5 ảnh prelabel `w11`–`w15`, tôi đã xử lý dứt điểm các lỗi nặng từ `work_noisy.xml` (sai layout `S1`, gán nhầm `item` thành `person` có `belt=fastened`, bỏ sót trẻ và ghế trẻ, trùng box) trước khi export lượt đầu:

| Ảnh | Box đã chốt (`annotation_uid`) | Lỗi prelabel đã sửa và căn cứ từ ảnh |
|---|---|---|
| `d22_wa11.jpg` | `865da63d190cf090-b2` (`person` S3, `adult`, `not_fastened`, `occ=0`); `-b1` (`person` S5, `adult`, `not_fastened`, `occ=1`) | Sửa mã ghế sai `S1 → S3` cho người bên trái, vẽ bổ sung người lớn nghiêng sang cửa phải ở `S5` và bật `occluded=1` do cắt nửa đầu sát mép phải. Cả hai đều không có dây chéo ngực, dây đỏ treo dọc sau vai. |
| `d22_wa12.jpg` | `aa8c7f45444d6f79-b1` (`person` S3, `adult`, `unknown`, `occ=0`); `-b2` (`item` S5, `occ=0`) | Prelabel gán nhầm thùng carton ở `S5` thành `person` với `belt=fastened` → đổi sang `item` `S5`. Người lớn ở `S3` cúi trong vùng tối nên giữ `belt=unknown`. |
| `d22_wa13.jpg` | `a227a59d85cedf62-b1` (`item` S5); `-b2` (`child_seat` S3, `occ=1`); `-b3` (`person` S3, `child`, `not_fastened`, `can_review=true`, `occ=0`) | Bổ sung box trẻ sơ sinh nằm trong ghế trẻ `S3` mà prelabel bỏ sót, bật `can_review=true` và giữ `child_seat` `occ=1`. Túi hồng bên phải giữ `item` `S5`. |
| `d22_wa14.jpg` | `16596c5ce08d9d01-b1` (`person` S3, `adult`, `not_fastened`, `occ=0`) | Xóa 1 box `person` bị vẽ đúp chồng lên nhau ở `S3`. Ngực áo sáng rõ không có dây chéo, dây đỏ treo dọc sau vai nên đặt `belt=not_fastened`. |
| `d22_wa15.jpg` | `74ee075b719f8332-b2` (`person` S3, `adult`, `not_fastened`); `-b3` (`person` S5, `child`, `not_fastened`, `can_review=true`); `-b1` (`child_seat` S5, `occ=1`) | Prelabel thiếu ghế trẻ `S5` và gán nhầm trẻ `S5` thành `adult` → vẽ thêm `child_seat` `S5` (`occ=1` vì có trẻ ngồi đè) và sửa trẻ sang `age=child`, `can_review=true`. |
| `d22_wa17.jpg` *(độc lập)* | `1de5b86e08166adf-b1` (`child_seat` S3, `occ=1`); `-b3` (`person` S3, `child`, `unknown`, `can_review=true`); `-b2` (`child_seat` S5, `occ=0`) | Vẽ mới 100% trên task trống riêng: trẻ ngồi trên ghế trẻ bên trái (`S3`, ghế `occ=1`) và ghế trẻ trống bên phải (`S5`, `occ=0`), khớp với ảnh gốc để Kiên đối chiếu cùng lượt đầu của Bảo. |

### 2. Gán Pose 17 điểm (`w08`, `w09`, `w13`, `w20`) và đối chiếu với bản độc lập của Kiên

Tất cả 5 skeleton trên 4 ảnh đều mang nhãn `person`, đủ 17 ID (`1`–`17`), đúng chiều trái/phải ảnh và không có điểm `outside` nào đặt giả ở `(0, 0)`:

| Ảnh Pose | Skeleton (`annotation_uid`) & ghế | Mốc `visible / occluded / outside` | Quan sát thực tế & so với bản độc lập của Kiên |
|---|---|---|---|
| `d22_wa08.jpg` | `2e0451039b057f52-p1` (trẻ `S3`) · `-p2` (người lớn `S5`) | Trẻ `S3`: `12 / 3 / 2` (`occ`: `1, 7, 16`; `out`: `3, 5`) · Người lớn `S5`: `14 / 0 / 3` (`out`: `4, 16, 17`) | Hai lượt cùng có 2 skeleton đúng ghế `S3` và `S5`. Chênh lệch chủ yếu ở quy ước điểm mặt/tai bị che hẳn phía sau đầu (`outside` ở bản tôi vs `occluded` ở bản Kiên: `15/2/0` và `14/1/2`). Chờ Bảo chốt. |
| `d22_wa09.jpg` | `bfbfd55b1e3ce714-p1` (người lớn `S5`) | `6 / 2 / 9` (`vis`: `5, 7, 9, 11, 14, 15`; `occ`: `12, 13`; `out`: `1–4, 6, 8, 10, 16, 17`) | Người lớn nghiêng sâu sang cửa phải nhưng vẫn thấy rõ 6 mốc gồm tai `ID 5`, vai-khuỷu-cổ tay trái ảnh (`7, 9, 11`) và hai gối sát mép dưới (`14, 15`), vừa đủ ngưỡng scope (`≥ 6 visible` kèm mốc đầu). Ghế trẻ `S3` trống nên giữ 1 skeleton. |
| `d22_wa13.jpg` | `a227a59d85cedf62-p1` (trẻ `S3`) | `16 / 0 / 1` (`out`: `5`) | Khớp hoàn toàn ghế `S3` với bản độc lập của Kiên (`15 / 2 / 0`, `occ`: `5, 12`). Chỉ khác tai trái `ID 5` khuất sau đầu (`outside` vs `occluded`) và hông `ID 12`. Chờ Khanh chốt. |
| `d22_wa20.jpg` | `693a2f20979fcd5f-p1` (trẻ `S5`) | `14 / 2 / 1` (`occ`: `12, 13`; `out`: `4`) | Cả bản tôi và bản độc lập của Kiên (`15 / 2 / 0`, `occ`: `4, 13`) đều thống nhất trẻ ở **`S5`**. Khi ghép thử `before`, chỉ riêng `w20` bị lệch ghế với OMS lượt đầu của Bảo (đang ghi `S3`); sẽ khớp 100% ngay sau khi Bảo xuất `after`. |

### 3. Kiểm tra QC mục 5 (Belt) và mục 6 (Item) trên toàn bộ 20 ảnh OMS

- **Mục 5 — `belt`:** Rà đủ 20 box `person` trên 20 ảnh mới nhất của nhóm (`w01–w05` Kiên after, `w06–w10` Khanh before, `w11–w15` Điệp before, `w16–w20` Bảo before): ghi nhận **0 `fastened`**, **10 `not_fastened`** (những ca thấy rõ ngực không có dây chéo và dây đỏ treo dọc sau vai) và **10 `unknown`** (những ca khuất thân trước, tối sâu hoặc trẻ ngồi trong ghế trẻ chưa đủ căn cứ). Các khác biệt nhỏ giữa `not_fastened` và `unknown` ở hai lượt (`w08`, `w11`, `w13`, `w15`) đã được tổng hợp vào [review_log.csv](../../qc/review_log.csv) để reviewer chốt ở bản `after`.
- **Mục 6 — `item`:** Có đúng **6 box `item`** trên 5 ảnh (`w10` 2 box, `w12` 1 box, `w13` 1 box, `w16` 1 box, `w19` 1 box), cạnh ngắn đều từ `157` đến `241 px` (lớn hơn nhiều ngưỡng `20 px`), đều là hộp/túi rời trên bệ ghế, không gán nhầm bộ phận xe hay quai/đệm ghế trẻ. Hai box của Bảo ở `w16` và `w19` đúng lớp và đủ cỡ, chỉ chờ sửa mã ghế `S5 → S3` trong bản `after`.

## Bằng chứng

- **Ba tệp XML bàn giao của Điệp** (CVAT for images 1.1, đã bỏ `<meta>`, chạy `oms_lab check --fail-on-confirmed-errors` đạt **0 `ERROR`**):
  - OMS lượt đầu `w11`–`w15` (5 ảnh, 11 box, `0 ERROR`, `2 R_PENDING` tại `w13`, `w15`): [exports/before/OMS_Diep_w11-w15.xml](../../exports/before/OMS_Diep_w11-w15.xml)
  - OMS độc lập `w17` (1 ảnh, 3 box, `0 ERROR`, `1 R_PENDING` tại `w17`): [exports/independent/OMS_Diep_w17.xml](../../exports/independent/OMS_Diep_w17.xml)
  - Pose lượt đầu `w08, w09, w13, w20` (4 ảnh, 5 skeleton, `0 ERROR`, `0 REVIEW`): [exports/before/Pose_Diep_w08_w09_w13_w20.xml](../../exports/before/Pose_Diep_w08_w09_w13_w20.xml)
- **Hồ sơ QC và đối chiếu:** Mục `5`, `6` trong [qc_form.csv](../../qc/qc_form.csv), các dòng đối chiếu của `Diep` trong [review_log.csv](../../qc/review_log.csv) và bảng phân công [TEAM.md](../../TEAM.md).
- **Lệnh kiểm chứng lại toàn bộ phần bài làm của Điệp** (chạy từ gốc repo trong `.venv`):

```powershell
$py = ".\.venv\Scripts\python.exe"
& $py -m oms_lab normalize --input exports/before/OMS_Diep_w11-w15.xml --manifest qc/pack_manifest.jsonl --out work/diep/oms_before
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
& $py -m oms_lab check --input work/diep/oms_before --out reports/diep/oms_before --config config/lab.yaml --fail-on-confirmed-errors
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

& $py -m oms_lab normalize --input exports/independent/OMS_Diep_w17.xml --manifest qc/pack_manifest.jsonl --out work/diep/oms_indep
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
& $py -m oms_lab check --input work/diep/oms_indep --out reports/diep/oms_indep --config config/lab.yaml --fail-on-confirmed-errors
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

& $py -m oms_lab normalize --input exports/before/Pose_Diep_w08_w09_w13_w20.xml --manifest qc/pack_manifest.jsonl --out work/diep/pose_before
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
& $py -m oms_lab check --input work/diep/pose_before --out reports/diep/pose_before --config config/lab.yaml --fail-on-confirmed-errors
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
```
