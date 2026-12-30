# Phân tích: Be Peak Hours CLI

> Lưu ý: đề không kèm bản gốc `chuyen_theo_gio.py`/`kiem_tra.py`, nên tên hàm (ngoài `make_trips`, `check_window`), cách nhập `k`, thông báo ngoài đề (`Chức năng phải từ 1 đến 5`) và test là do mình tự đặt; có thể khác bản của thầy.

## 1. Input / Output

| Chức năng | Input | Output thường | Bẫy |
|---|---|---|---|
| 1. Số chuyến từng giờ | không | `0h: 40 chuyến` ... rồi `Có 24 giờ` | không đổi dữ liệu (bẫy 4) |
| 2. Đông nhất | `k` | `Đông nhất: 17h-19h, 1410 chuyến` | bằng nhau lấy khung sớm: `k = 1` ra `8h-8h` (bẫy 1); `k = 24`: `0h-23h` (bẫy 2) |
| 3. Vắng nhất | `k` | `Vắng nhất: 0h-5h, 170 chuyến` (k = 6) | bằng nhau cũng lấy khung sớm |
| 4. Trung bình trượt | `k` | `Trung bình trượt 3 giờ (22 khung): 26.7 16.7 15.0 ...` | `k` sai: báo lỗi |
| 5. Thoát | không | `Tạm biệt!` | EOF cũng thoát |

`k` không hợp lệ (0, 25, chữ, số lẻ, rỗng): chương trình in `Lỗi: Số giờ phải là số nguyên từ 1 đến 24` và quay lại menu (bẫy 3). Các hàm nghiệp vụ nhận `k` sai thì trả `[]` (`window_sums`, `moving_average`) hoặc `None` (`busiest`, `quietest`), không báo lỗi chỉ số.

Luồng: `lặp: in menu → đọc lựa chọn → match: "1" xem giờ | "2" đông nhất | "3" vắng nhất | "4" trung bình | "5" thoát | khác: báo lỗi`. Ở 2-4: hỏi `k`, kiểm tra bằng `check_window`, sai thì in lỗi, đúng thì gọi hàm nghiệp vụ.

## 2. Các bước của `window_sums` và lưu đồ

- **B1** `k` không hợp lệ hoặc `k > n` thì trả `[]`.
- **B2** Tính tổng `k` giờ đầu: `total = sum(trips[:k])`.
- **B3** Ghi `total` vào kết quả.
- **B4** Còn giờ kế tiếp `i` (từ `k` đến `n - 1`) thì `total = total + trips[i] - trips[i - k]` (thêm giờ mới, bỏ giờ vừa ra khỏi khung).
- **B5** Ghi `total` mới, quay lại B4. Hết giờ thì trả kết quả.

Lưu đồ: `Bắt đầu → k hợp lệ? —không→ trả [] ; —có→ total = tổng k giờ đầu, ghi → còn giờ i? —có→ total += trips[i] - trips[i-k], ghi → quay lại; —không→ trả kết quả`.

### Bảng chạy tay `k = 3` (năm khung đầu)

Dữ liệu đầu: 40, 25, 15, 10, 20, 60, 180...

| Khung | Giờ thêm vào | Giờ bỏ ra | Tổng mới |
|---|---|---|---|
| 0h-2h | (tính trực tiếp 40+25+15) | | **80** |
| 1h-3h | giờ 3: 10 | giờ 0: 40 | 80 + 10 - 40 = **50** |
| 2h-4h | giờ 4: 20 | giờ 1: 25 | 50 + 20 - 25 = **45** |
| 3h-5h | giờ 5: 60 | giờ 2: 15 | 45 + 60 - 15 = **90** |
| 4h-6h | giờ 6: 180 | giờ 3: 10 | 90 + 180 - 10 = **260** |

Đối chiếu trực tiếp: 25+15+10 = 50, 15+10+20 = 45, 10+20+60 = 90, 20+60+180 = 260. Đúng.

## 3. Số khung và vì sao `k > n` không có khung

Khung bắt đầu ở giờ `s` gồm các giờ `s` đến `s + k - 1`, phải nằm trong `0 .. n - 1` nên `s + k - 1 <= n - 1`, tức `s <= n - k`. Giờ bắt đầu chạy từ 0 đến `n - k`, nên có **`n - k + 1`** khung. `k = 1` cho `n` khung; `k = n` cho đúng 1 khung; `k = n + 1` cho `n - k + 1 = 0` khung, tức không có khung nào (một khung dài hơn cả dữ liệu thì không thể nằm gọn), nên trả `[]`. Với n = 24, k = 3: 22 khung (khớp màn hình mẫu).

## 4. `>` hay `>=` trong `busiest`

Duyệt các khung từ sớm đến muộn, giữ `best` là chỉ số khung tốt nhất. Dùng **`>`**: chỉ đổi `best` khi khung mới **lớn hơn hẳn**, nên khi bằng nhau thì **giữ khung đã có (sớm hơn)**. Dùng `>=` thì khi bằng nhau lại chuyển sang khung muộn, đó chính là lỗi bản cũ.

Ví dụ `k = 1`: giờ 8 có 510, giờ 18 cũng 510. Khi duyệt đến giờ 18, `510 > 510` sai nên `best` vẫn là 8, ra `8h-8h` (đúng bẫy 1). Với `>=` thì `510 >= 510` đúng, `best` thành 18 và ra `18h-18h` (sai). `quietest` làm ngược lại, dùng `<` để cũng giữ khung sớm.

## 5. Số phép cộng và Big-O (n = 300.000, k = 100.000)

- Số khung: `n - k + 1 = 200.001`.
- **Bản cũ** (cộng lại từng khung): mỗi khung cộng `k` số (`k - 1 = 99.999` phép cộng), tổng `200.001 × 99.999` ≈ **20 tỉ** phép cộng. Độ phức tạp **O(n·k)** (chính xác hơn O((n - k + 1)·k)).
- **Bản mới** (cửa sổ trượt): khung đầu 99.999 phép cộng, rồi 200.000 lần trượt, mỗi lần 1 cộng và 1 trừ (400.000 phép), tổng khoảng **500.000** phép. Độ phức tạp **O(n)**, bộ nhớ O(n - k + 1) cho list tổng.
- Tỉ lệ khoảng 40.000 lần. Đo thực tế `window_sums` + `busiest` trên 300.000 giờ, k = 100.000: dưới 2 giây (xem `kiem_tra.py`; bạn chạy lại trên máy mình).

## 6. Kiểm tra

`python kiem_tra.py` đạt cả 4 mục: cửa sổ trượt (đối chiếu cộng lại từ đầu trên 300 dãy ngẫu nhiên); đông nhất/vắng nhất + bẫy 1-4; 300.000 giờ + không gọi `sum()` trong vòng lặp; chạy `main.py` với dữ liệu sai.
