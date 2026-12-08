# Báo cáo nhóm Day 22 OMS

## Seat map và bộ dữ liệu

Ca sáng `class-a`, gói `class-a-student.zip`. Manifest có 20 JPEG gốc `d22_wa01.jpg` đến `d22_wa20.jpg`, mỗi ảnh 960 × 640 px. Lệnh `install-pack` đã kiểm SHA-256 cho đủ 20 ảnh. Mười ảnh đầu vẽ OMS từ đầu, mười ảnh cuối có prelabel cần sửa. Tám ảnh cần xét pose là `w01, w03, w04, w05, w08, w09, w13, w20`. Repo có riêng 6 ảnh demo và 4 ảnh calibration. [Manifest ca sáng](../../qc/pack_manifest.jsonl)

Camera `sviro_zoe_rear` nhìn băng sau Renault Zoe. Seat map `zoe_rear_v1` quy ước trái ảnh là S3, giữa là S4, phải là S5. S1 và S2 ở ngoài góc quan sát. Với người, chọn ghế theo vị trí hông đặt trên bệ. Ví dụ ở `d22_wa09.jpg`, đầu lệch ra mép phải còn hông vẫn ở S5. Trong `d22_wa08.jpg`, trẻ và ghế trẻ cùng ở S3. [Seat map](../../config/seat_maps/zoe_rear.json)

Ảnh RGB tổng hợp thuộc tập train SVIRO của DFKI, do Dias da Cruz và cộng sự công bố tại WACV 2020. Giấy phép CC BY-NC-SA 4.0 yêu cầu ghi công, giới hạn sử dụng phi thương mại và chia sẻ bản phái sinh theo cùng giấy phép. JPEG bài làm và prelabel được giữ trên máy lab. Tập này không có hành khách thật hay nhãn dây an toàn đã được thẩm định. [Giấy phép và nguồn dữ liệu](../../data/licenses/SVIRO.md)

## Before/after và ca khó

- **Cập nhật lượt đầu và đối chiếu hai lượt:** Nhóm đã có đủ XML lượt đầu cho cả 20 ảnh OMS (Kiên `w01–w05`, Khanh `w06–w10`, Điệp `w11–w15`, Bảo `w16–w20`), đủ 8 ảnh Pose (Khanh `w01, w03, w04, w05`; Điệp `w08, w09, w13, w20`) và đủ toàn bộ bản gán độc lập (`w08, w11, w15` của Bảo; `w13` và Pose `w08, w13, w20` của Kiên; `w17` của Điệp).
- **Ca tối sâu và ca Pose chưa đủ scope (`w03`, `w04`, `w05`, `w09`):**
  - Ở `d22_wa04.jpg`, skeleton trẻ `S3` có 13 mốc visible.
  - Ở `d22_wa05.jpg`, Kiên đã bổ sung box trẻ `S3` (`ccd364e53932983f-b2`) vào OMS `after`; Khanh kiểm vùng nôi trên ảnh gốc và giữ frame Pose với 0 skeleton vì không định vị được mốc đầu.
  - Ở `d22_wa03.jpg`, OMS có hai người lớn `S3` và `S5`, chỉ người `S5` đủ căn cứ gán skeleton (`9/3/5`), người `S3` gập sâu và tóc che mặt nên không đủ 6 điểm visible kèm mốc đầu.
  - Ở `d22_wa09.jpg`, người lớn `S5` (`bfbfd55b1e3ce714-p1`) nghiêng sâu sang mép phải nhưng vẫn thấy rõ 6 mốc (`ID 5, 7, 9, 11, 14, 15`) kèm mốc đầu `ID 5`, đạt ngưỡng scope (`6 visible / 2 occluded / 9 outside`).
- **Bất đồng đang chốt lên bản `after`:**
  - `w16–w20` (Bảo lượt đầu) đảo ghế `S3 ↔ S5` ở cả 13 box, làm lệch luôn khớp ghế giữa OMS `w20` (`S3`) và cả hai lượt Pose `w20` (`S5` của Điệp và Kiên); Bảo cần xuất `exports/after/OMS_Bao_w16-w20.xml` để chốt.
  - `w11`, `w15` (Điệp vs Bảo độc lập) và `w17` (Bảo vs Điệp độc lập): bản của Điệp khớp chiều `S3/S5` trên ảnh gốc; chờ Khanh (`w11, w15`) và Kiên (`w17`) chốt cuối.
  - `w13` (OMS & Pose Điệp vs Kiên) và `w08`, `w20` (Pose Điệp vs Kiên): đồng thuận 100% số đối tượng và mã ghế, chỉ cần thống nhất quy ước điểm tự che trong khung (`outside` vs `occluded`) và `belt` (`not_fastened` vs `unknown`) trước khi đóng `exports/after/`.
  - Xem chi tiết từng ảnh trong báo cáo của [Kiên](2A202603090_HoTrungKien.md), [Khanh](2A202603142_VuDuyKhanh.md), [Bảo](2A202603104_NguyenVanBao.md) và [Điệp](2A202603057_NguyenTuanDiep.md).

## QC và quyết định bàn giao

- **Hiện trạng 8 mục QC ([qc_form.csv](../../qc/qc_form.csv)) và [review_log.csv](../../qc/review_log.csv):**
  - Đã điền **7/8 mục QC**: Mục `1, 2, 7` (Kiên: `yes`), Mục `3` (Khanh: tạm `no` do lỗi đảo ghế `w16–w20`), Mục `4` (Khanh: `yes` trên 15 ảnh đầu, chờ bổ sung xác nhận `w11–w15` đã có đủ 2 trẻ bật `can_review=true`), Mục `5, 6` (Điệp: `yes` trên đủ 20 ảnh OMS: `0 fastened / 10 not_fastened / 10 unknown`, 6 `item` đủ cỡ).
  - Mục `8` (Bảo) sẽ chốt sau khi ghép đủ 4 tệp `exports/{before,after}/{oms,pose}.xml` và kiểm schema.
- **Đề xuất quyết định hiện tại: `Hold`** *(chưa đủ điều kiện `Release`)* vì còn 13 box đảo ghế `S3 ↔ S5` ở `w16–w20` chưa cập nhật sang `exports/after/`, mục QC 3 đang là `no`, mục QC 8 chưa chốt, và chưa ghép 4 XML tổng của nhóm. Sau khi Bảo xuất bản sửa `w16–w20`, Khanh/Kiên/Bảo đóng các dòng `open` trong `review_log.csv` và `verify-submission` pass sạch, trưởng nhóm sẽ cập nhật lại đề xuất quyết định bàn giao cuối dựa trên bằng chứng thực tế.

## Phân công và lệnh chạy lại

- Bảng phân công thành viên, MSSV, phạm vi ảnh và quy ước ghép XML xem tại [TEAM.md](../../TEAM.md).
- Khi đã gom đủ 6 tệp XML từng thành viên vào `work/team_exports/before/` và `work/team_exports/after/`, chạy các lệnh sau từ gốc repo (trong `.venv`):

```powershell
# 1. Ghép 4 tệp XML tổng của nhóm (20 ảnh OMS + 8 ảnh Pose cho mỗi lượt)
& .\.venv\Scripts\python.exe -m scripts.ghep_xml_nhom before
& .\.venv\Scripts\python.exe -m scripts.ghep_xml_nhom after

# 2. Chuẩn hóa, kiểm tra checker và so sánh before/after
& .\.venv\Scripts\python.exe -m oms_lab normalize --input exports/before --manifest qc/pack_manifest.jsonl --out work/before
& .\.venv\Scripts\python.exe -m oms_lab check --input work/before --out reports/before --config config/lab.yaml
& .\.venv\Scripts\python.exe -m oms_lab normalize --input exports/after --manifest qc/pack_manifest.jsonl --out work/after
& .\.venv\Scripts\python.exe -m oms_lab check --input work/after --out reports/after --config config/lab.yaml --fail-on-confirmed-errors
& .\.venv\Scripts\python.exe -m oms_lab compare --before reports/before --after reports/after --out reports/compare

# 3. Xóa metadata CVAT và kiểm định hồ sơ nộp cuối
& .\.venv\Scripts\python.exe -m oms_lab strip-metadata
& .\.venv\Scripts\python.exe -m oms_lab verify-submission
```
