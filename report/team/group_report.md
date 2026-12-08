# Báo cáo nhóm Day 22 OMS

## Seat map và bộ dữ liệu

Ca sáng `class-a`, gói `class-a-student.zip`. Manifest có 20 JPEG gốc `d22_wa01.jpg` đến `d22_wa20.jpg`, mỗi ảnh 960 × 640 px. Lệnh `install-pack` đã kiểm SHA-256 cho đủ 20 ảnh. Mười ảnh đầu vẽ OMS từ đầu, mười ảnh cuối có prelabel cần sửa. Tám ảnh cần xét pose là `w01, w03, w04, w05, w08, w09, w13, w20`. Repo có riêng 6 ảnh demo và 4 ảnh calibration. [Manifest ca sáng](../../qc/pack_manifest.jsonl)

Camera `sviro_zoe_rear` nhìn băng sau Renault Zoe. Seat map `zoe_rear_v1` quy ước trái ảnh là S3, giữa là S4, phải là S5. S1 và S2 ở ngoài góc quan sát. Với người, chọn ghế theo vị trí hông đặt trên bệ. Ví dụ ở `d22_wa09.jpg`, đầu lệch ra mép phải còn hông vẫn ở S5. Trong `d22_wa08.jpg`, trẻ và ghế trẻ cùng ở S3. [Seat map](../../config/seat_maps/zoe_rear.json)

Ảnh RGB tổng hợp thuộc tập train SVIRO của DFKI, do Dias da Cruz và cộng sự công bố tại WACV 2020. Giấy phép CC BY-NC-SA 4.0 yêu cầu ghi công, giới hạn sử dụng phi thương mại và chia sẻ bản phái sinh theo cùng giấy phép. JPEG bài làm và prelabel được giữ trên máy lab. Tập này không có hành khách thật hay nhãn dây an toàn đã được thẩm định. [Giấy phép và nguồn dữ liệu](../../data/licenses/SVIRO.md)

## Before/after và ca khó

Ghi tên ảnh, mã annotation khi có, bất đồng giữa hai lượt gán và cách reviewer xử lý. Nêu trường hợp pose chưa đủ scope kèm bằng chứng.

Ở `d22_wa04.jpg`, skeleton của trẻ S3 có 13 mốc visible. Ở `d22_wa05.jpg`, Kiên đã bổ sung box trẻ S3 vào OMS sau sửa. Khanh đối chiếu vùng nôi với ảnh gốc và giữ frame Pose với 0 skeleton vì chưa xác định được mốc đầu. Ở `d22_wa03.jpg`, OMS có hai box người lớn, chỉ người S5 đủ căn cứ để gán skeleton. Khanh đã kiểm các lượt độc lập của Bảo (OMS w11, w15) và Kiên (OMS và Pose w13) với JPEG. Cả bốn đối chiếu hai lượt còn chờ bản đầu của Điệp. [Bằng chứng từng ảnh của Khanh](2A202603142_VuDuyKhanh.md)

## QC và quyết định bàn giao

Liên kết phiếu QC và review log. Ghi Release, Hold hoặc Rework cùng căn cứ.

Khanh đã kiểm ghế và tuổi trên 15 ảnh OMS đã bàn giao. Cả 6 box trẻ đều bật `can_review`. Mục ghế còn lỗi ở 13 box trên `w16–w20` trong lượt đầu của Bảo. Review log ghi mã box và mã ghế theo ảnh để kiểm lại sau khi Bảo sửa. [Phiếu QC mục 3–4](../../qc/qc_form.csv) · [Review log](../../qc/review_log.csv)

## Phân công và lệnh chạy lại

Liên kết TEAM.md. Ghi lệnh dùng để chuẩn hóa, chạy checker và kiểm bài nộp.
