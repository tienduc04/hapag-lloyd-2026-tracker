# Hapag-Lloyd 2026 guidance tracker

Theo dõi mục tiêu 2026 của Hapag-Lloyd so với số liệu quý thực tế, và dự báo cả năm dựa trên các giả định có ghi nguồn.

## Cấu trúc
- data/raw: tài liệu gốc (PDF báo cáo), không chỉnh sửa
- data/clean: số liệu đã chuẩn hóa, kèm nguồn và số trang
- src: code tính toán
- memo: bản memo gửi kèm

## Cập nhật mỗi quý
1. Thêm số liệu mới vào data/clean/inputs.csv, ghi đủ nguồn và số trang.
2. Chạy lại tính toán trong src.
3. Cập nhật memo.

## Nguồn
Báo cáo thường niên và báo cáo quý từ trang nhà đầu tư của Hapag-Lloyd. Không đưa dữ liệu nội bộ hay không công khai vào repo.
