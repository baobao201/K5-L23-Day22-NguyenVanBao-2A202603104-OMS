# Báo cáo cá nhân Day 22 OMS · Nguyễn Văn Bảo

**MSSV 2A202603104 · Ca sáng (`class-a`) · Gói `class-a-student`**

## Phần việc phụ trách

- Điều phối nhóm, chuẩn bị gói dữ liệu ca sáng và thống nhất cách bàn giao XML từ các task CVAT riêng. Phụ trách kiểm phần xuất XML ở mục 8 của phiếu QC.
- Rà soát và sửa nhãn OMS trên năm ảnh `d22_wa16.jpg` đến `d22_wa20.jpg` trong task `class-a-OMS`. Bản lượt đầu đã xuất gồm 5 ảnh và 13 box.
- Gán OMS độc lập từ ảnh gốc trên `d22_wa08.jpg`, `d22_wa11.jpg` và `d22_wa15.jpg` trong task `class-a-OMS-DocLap`. XML bàn giao gồm 3 ảnh và 8 box. Tôi cũng gán thử trong task `class-a-Pose-DocLap`. Nhóm đã có XML Pose độc lập của Kiên theo phân công.

## Đóng góp và kiểm chéo

- `d22_wa19.jpg` · Prelabel có một box `person` ở `S5` thiếu thuộc tính `belt`, gây `E_SCHEMA`. Trong bản OMS lượt đầu, ảnh có box `item` ở `S5` và box `person` ở `S3` với `belt=unknown`. Chạy lại checker trên năm ảnh của tôi cho kết quả 0 `ERROR` và 3 `REVIEW` (`R_PENDING` trên `w17`, `w18`, `w20`).
- `d22_wa08.jpg` · Bản lượt đầu của Khanh đặt trẻ và ghế trẻ ở `S3`, người lớn ở `S5`. Bản độc lập của tôi đặt trẻ và ghế trẻ ở `S5`, người lớn ở `S3`. Hai bản cũng khác nhau ở nhãn dây an toàn của người lớn. Đã ghi bất đồng vào review log để Kiên đối chiếu JPEG gốc. [OMS lượt đầu của Khanh](../../exports/before/OMS_Khanh_w06-w10.xml)
- `d22_wa17.jpg` · Bản của tôi có box trẻ `1de5b86e08166adf-b2` ở `S5` với `age=child`, `belt=unknown` và `can_review=true`. Ghi chú rà ảnh của Kiên đặt trẻ ở `S3`. Cần đối chiếu ảnh gốc và lượt OMS độc lập trước khi chốt ghế. [Ghi chú của Kiên](2A202603090_HoTrungKien.md#đóng-góp-và-kiểm-chéo)
- `d22_wa20.jpg` · Khi đối chiếu XML, box trẻ `693a2f20979fcd5f-b1` trong bản OMS của tôi ở `S3`, còn skeleton `693a2f20979fcd5f-p1` trong bản Pose độc lập của Kiên ở `S5`. Reviewer cần xác nhận ghế theo ảnh gốc và ghi quyết định vào review log trước khi xuất `after`. [Bản Pose độc lập của Kiên](../../exports/independent/Pose_Kien_w08_w13_w20.xml)
- Codex hỗ trợ tách XML theo phạm vi được giao, bỏ metadata CVAT, chạy checker và soạn báo cáo từ kết quả đã kiểm.

## Bằng chứng

- XML OMS lượt đầu gồm đúng `w16`–`w20`, giữ nguyên box và thuộc tính từ bản export CVAT. [OMS của Nguyễn Văn Bảo](../../exports/before/OMS_Bao_w16-w20.xml)
- XML OMS độc lập gồm đúng `w08`, `w11`, `w15`. Checker báo 0 `ERROR` và 2 `REVIEW` (`R_PENDING` trên `w08`, `w15`). [OMS độc lập của Nguyễn Văn Bảo](../../exports/independent/OMS_Bao_w08_w11_w15.xml)
- Mục 8 của phiếu QC sẽ được chốt khi đã kiểm đủ bốn XML của nhóm. Các kết luận kiểm chéo được ghi trong review log. [Phiếu QC](../../qc/qc_form.csv) · [Review log](../../qc/review_log.csv)
- Lệnh chạy lại kết quả cho phần OMS của tôi từ thư mục gốc của fork.

```powershell
$omsPython = ".\.venv\Scripts\python.exe"
& $omsPython -m oms_lab normalize --input exports/before/OMS_Bao_w16-w20.xml --manifest qc/pack_manifest.jsonl --out work/bao/report
& $omsPython -m oms_lab check --input work/bao/report --out reports/bao/report --config config/lab.yaml --fail-on-confirmed-errors
& $omsPython -m oms_lab normalize --input exports/independent/OMS_Bao_w08_w11_w15.xml --manifest qc/pack_manifest.jsonl --out work/bao/report-independent
& $omsPython -m oms_lab check --input work/bao/report-independent --out reports/bao/report-independent --config config/lab.yaml --fail-on-confirmed-errors
```
