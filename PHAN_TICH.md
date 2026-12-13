# Phân tích và thiết kế: hàng đợi thanh toán MoMo

## 1. Input / Output và xử lý lỗi

| Chức năng | Input | Output / trạng thái sau xử lý | Edge cases |
|---|---|---|---|
| 1. Xem hàng đợi | Không có | In từng yêu cầu theo FIFO: `mã \| số điện thoại \| số tiền`; cuối cùng in `Đang chờ: <số> yêu cầu`. | Hàng trống in `Đang chờ: 0 yêu cầu`. |
| 2. Gửi yêu cầu | Số điện thoại và số tiền dạng chuỗi | Nếu hợp lệ, thêm tuple `(mã, số điện thoại, số tiền)` vào cuối deque, cấp mã tăng dần và in `Đã nhận YCxxxxx: <tiền>.` | Điện thoại sai: `Lỗi: Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0`. Tiền không phải số nguyên hoặc ngoài [1.000, 50.000.000]: `Lỗi: Số tiền phải là số nguyên từ 1.000 đến 50.000.000`. Không thêm yêu cầu nếu dữ liệu sai. |
| 3. Xử lý yêu cầu | Số nguyên dương `k` dạng chuỗi | Trả về tối đa `k` yêu cầu đầu hàng và loại chúng bằng `popleft()`; CLI in từng yêu cầu đã xử lý. | `k` không phải số nguyên dương: `Lỗi: Số yêu cầu phải là số nguyên dương`. Hàng trống: `Lỗi: Không có yêu cầu đang chờ`. Nếu `k` lớn hơn số yêu cầu, xử lý hết mà không báo lỗi. |
| 4. Đo hiệu năng/bộ nhớ | Cỡ hàng đợi `n`; theo đề là 20.000, 40.000, 80.000 | In thời gian lấy hết hàng đợi bằng list, `LinkedQueue`, deque theo mili giây; in byte của list/deque ở 80.000 phần tử. | Ba cấu trúc được dựng trước khi bắt đầu từng bộ đếm giờ. Thời gian và bộ nhớ tùy máy/Python. |
| 5. Thoát | Lựa chọn `5` | In `MoMo cảm ơn bạn!` và kết thúc. | EOF cũng được xử lý như kết thúc có kiểm soát. |
| Menu | Lựa chọn `1` đến `5` | Chạy chức năng tương ứng. | Chữ, số ngoài khoảng hoặc lựa chọn khác in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` rồi hiện lại menu. |

Các hàm nghiệp vụ trong `thanh_toan.py` không đọc/ghi terminal. Chúng trả dữ liệu hoặc ném `ValueError` với thông báo quy định; `main.py` chịu trách nhiệm nhập liệu, in kết quả và bắt lỗi đó.

## 2. Luồng chương trình

1. Tạo `PaymentQueue` mẫu gồm bốn yêu cầu; `requests` là `collections.deque`.
2. Lặp lại: in menu, nhận lựa chọn. EOF kết thúc êm.
3. Với lựa chọn 1, duyệt deque theo thứ tự hiện tại, định dạng tiền bằng `money()`, rồi in số lượng đang chờ.
4. Với lựa chọn 2, nhận cả điện thoại và tiền; `submit()` kiểm tra dữ liệu trước khi tăng số mã và thêm yêu cầu vào cuối deque. CLI hiển thị thông báo lỗi nếu validation thất bại.
5. Với lựa chọn 3, `process()` kiểm tra `k`, kiểm tra hàng rỗng, sau đó lấy `min(k, số_lượng)` phần tử liên tiếp bằng `popleft()`.
6. Với lựa chọn 4, lần lượt chuẩn bị list, linked queue và deque cho từng `n`, đo riêng vòng lặp lấy hết phần tử, rồi đo `sys.getsizeof` cho list/deque 80.000 phần tử.
7. Với lựa chọn 5, in lời cảm ơn và thoát; lựa chọn sai chỉ báo lỗi rồi quay lại bước 2.

## 3. Độ phức tạp thời gian

| Cách lấy một phần tử từ đầu | Một thao tác | Lấy hết `n` phần tử |
|---|---:|---:|
| `list.pop(0)` | O(n), do phải dời các phần tử còn lại | O(n²), tổng số phần tử cần dời giảm dần |
| `LinkedQueue.dequeue()` | O(1), cập nhật `head` (và `tail` khi cần) | O(n) |
| `deque.popleft()` | O(1) | O(n) |

Số đo trên máy chạy bài, Python 3.14.6:

| n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms) |
|---:|---:|---:|---:|
| 20.000 | 321,5 | 1,7 | 0,4 |
| 40.000 | 1.280,2 | 3,4 | 0,8 |
| 80.000 | 5.175,0 | 7,1 | 1,9 |

Khi `n` gấp đôi, hệ số thời gian đo được:

| Khoảng tăng | list.pop(0) | LinkedQueue | deque |
|---|---:|---:|---:|
| 20.000 → 40.000 | 3,98 lần | 2,02 lần | 1,79 lần |
| 40.000 → 80.000 | 4,04 lần | 2,11 lần | 2,52 lần |

Các hệ số dao động do độ phân giải đồng hồ và tải máy, nhất là với thao tác rất nhanh. Xu hướng vẫn phù hợp với phân tích: list tăng gần bốn lần (bậc hai), hai hàng đợi tăng xấp xỉ hai lần (bậc tuyến tính). Kết quả là số đo của một lần chạy, không phải hằng số hiệu năng.

## 4. Bộ nhớ

Đo bằng `sys.getsizeof` với 80.000 số nguyên, trên Python 3.14.6:

| Cấu trúc | Kích thước container |
|---|---:|
| list | 640.056 byte |
| deque | 660.760 byte |

Các số trên chỉ là kích thước của container theo `sys.getsizeof`; không cộng kích thước của từng đối tượng số nguyên. `deque` ở lần đo này lớn hơn list khoảng 20.704 byte. Giá trị phụ thuộc phiên bản Python và cách container cấp phát bộ nhớ.

## 5. So sánh và kết luận

- **list + `pop(0)`**: đơn giản, nhưng mỗi lần lấy đầu phải dịch chuyển phần tử; không phù hợp hàng đợi lớn.
- **`LinkedQueue` tự cài**: enqueue/dequeue O(1), chủ động hiểu và điều khiển cấu trúc. Đổi lại, mỗi node có overhead đối tượng/tham chiếu, thường tốn bộ nhớ hơn; mã phải tự duy trì `head`, `tail`, kích thước và các trường hợp rỗng nên dễ phát sinh lỗi và tốn công bảo trì.
- **`collections.deque`**: có sẵn, tối ưu cho thêm cuối/lấy đầu O(1), triển khai và bảo trì đơn giản hơn linked queue. Trong lần đo, dequeue nhanh hơn linked queue; dung lượng container lớn hơn list một chút ở kích thước được đo, nhưng tránh chi phí dịch chuyển của list.

Với yêu cầu FIFO và lưu lượng lớn của hệ thống ví MoMo, chọn `collections.deque`: thao tác đầu hàng hiệu quả, API chuẩn, ít mã tự quản lý và giảm rủi ro bảo trì. Benchmark trong bài chỉ đo thao tác lấy hết; không tính thời gian dựng cấu trúc.
