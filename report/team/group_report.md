# Báo cáo nhóm Day 22 OMS

## Seat map và bộ dữ liệu

Ca sáng `class-a`, gói `class-a-student.zip`. Manifest có 20 JPEG gốc `d22_wa01.jpg` đến `d22_wa20.jpg`, mỗi ảnh 960 × 640 px. Lệnh `install-pack` đã kiểm SHA-256 cho đủ 20 ảnh. Mười ảnh đầu vẽ OMS từ đầu, mười ảnh cuối có prelabel cần sửa. Tám ảnh cần xét pose là `w01, w03, w04, w05, w08, w09, w13, w20`. Repo có riêng 6 ảnh demo và 4 ảnh calibration. [Manifest ca sáng](../../qc/pack_manifest.jsonl)

Camera `sviro_zoe_rear` nhìn băng sau Renault Zoe. Seat map `zoe_rear_v1` quy ước trái ảnh là S3, giữa là S4, phải là S5. S1 và S2 ở ngoài góc quan sát. Với người, chọn ghế theo vị trí hông đặt trên bệ. Ví dụ ở `d22_wa09.jpg`, đầu lệch ra mép phải còn hông vẫn ở S5. Trong `d22_wa08.jpg`, trẻ và ghế trẻ cùng ở S3. [Seat map](../../config/seat_maps/zoe_rear.json)

Ảnh RGB tổng hợp thuộc tập train SVIRO của DFKI, do Dias da Cruz và cộng sự công bố tại WACV 2020. Giấy phép CC BY-NC-SA 4.0 yêu cầu ghi công, giới hạn sử dụng phi thương mại và chia sẻ bản phái sinh theo cùng giấy phép. JPEG bài làm và prelabel được giữ trên máy lab. Tập này không có hành khách thật hay nhãn dây an toàn đã được thẩm định. [Giấy phép và nguồn dữ liệu](../../data/licenses/SVIRO.md)

## Before/after và ca khó

Ghi tên ảnh, mã annotation khi có, bất đồng giữa hai lượt gán và cách reviewer xử lý. Nêu trường hợp pose chưa đủ scope kèm bằng chứng.

Ở lượt đầu của Khanh, trẻ trên ghế S3 trong `d22_wa04.jpg` có 13 mốc visible. Ở `d22_wa05.jpg`, trẻ nằm quay lưng trong nôi và không xác định được mốc đầu cần thiết. Frame này có mặt trong bản pose với 0 skeleton. Người phía S3 trong `d22_wa03.jpg` cũng chưa đủ căn cứ, trong khi người S5 đủ scope. Phần đối chiếu hai lượt của `w11, w13, w15` đang chờ export của các thành viên. [Bằng chứng từng ảnh của Khanh](2A202603142_VuDuyKhanh.md)

## QC và quyết định bàn giao

Liên kết phiếu QC và review log. Ghi Release, Hold hoặc Rework cùng căn cứ.

## Phân công và lệnh chạy lại

Liên kết TEAM.md. Ghi lệnh dùng để chuẩn hóa, chạy checker và kiểm bài nộp.
