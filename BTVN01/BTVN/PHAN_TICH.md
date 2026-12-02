# Phân tích và thiết kế: Viettel Tower Access Log CLI

## 1. Input / Output

| Chức năng | Input | Output khi hợp lệ | Trường hợp lỗi / biên |
|---|---|---|---|
| 1. Xem lượt gần nhất | `k`: số nguyên dương | In tối đa k lượt, mới nhất trước, dạng `1. HH:MM | MÃ_THẺ` | k không phải số nguyên hoặc k <= 0: `Lỗi: Số lượt phải là số nguyên dương`. Nếu k lớn hơn số lượt thì in tất cả. |
| 2. Ghi lượt mới | Mã thẻ và giờ `HH:MM` | Thêm lượt vào cuối nhật ký, in mã thẻ, giờ và tổng số lượt | Mã thẻ sai: `Lỗi: Mã thẻ phải gồm VT và 4 chữ số`. Giờ sai: `Lỗi: Giờ quẹt phải có dạng HH:MM từ 00:00 đến 23:59`. Giờ sớm hơn lượt cuối: `Lỗi: Giờ quẹt không được sớm hơn lượt trước (<HH:MM>)`. Nếu giờ bằng lượt cuối thì vẫn thêm được. Khi lỗi, nhật ký không thay đổi. |
| 3.1. Đếm lượt theo thẻ | Mã thẻ | In tổng số lượt của thẻ, không phân biệt chữ hoa/chữ thường | Không tìm thấy thẻ thì kết quả là 0. |
| 3.2. Giờ đông nhất | Không cần nhập | In khung giờ có nhiều lượt nhất và số lượt | Nếu nhiều giờ bằng nhau, lấy giờ sớm hơn. Nhật ký rỗng trả về `(None, 0)`. |
| 4. Đo hiệu năng | Không cần nhập; dùng n = 20.000, 40.000, 80.000 | In thời gian trung bình một lần gọi (ms) và tỉ lệ so với n trước | Tỉ lệ chỉ in từ dòng thứ hai. |
| Menu phụ | Chọn 1 hoặc 2 | Chạy chức năng tương ứng | Lựa chọn khác: `Lựa chọn không hợp lệ.` |
| Menu chính | Chọn 1 đến 5 | Chạy chức năng tương ứng; 5 thì thoát | Lựa chọn sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

### Quy ước dữ liệu

Mỗi lượt quẹt là một list gồm mã thẻ và số phút tính từ 00:00, ví dụ `["VT1024", 485]`. Nhật ký được sắp xếp theo thời gian tăng dần. Mã thẻ được chuẩn hóa bằng cách bỏ khoảng trắng ở hai đầu và chuyển thành chữ hoa.

## 2. Luồng chương trình

1. Gọi `make_logs()` để lấy bản sao của 8 lượt quẹt mẫu.
2. Hiển thị menu chính và nhận lựa chọn.
3. Nếu chọn chức năng 1:
   - Đọc k, chuyển sang số nguyên.
   - Kiểm tra k phải lớn hơn 0.
   - Lấy các phần tử cuối danh sách theo thứ tự ngược và in giờ cùng mã thẻ.
4. Nếu chọn chức năng 2:
   - Nhập mã thẻ và giờ quẹt.
   - Kiểm tra mã thẻ có dạng `VT` + 4 chữ số.
   - Kiểm tra giờ có đúng định dạng `HH:MM`, giờ từ 00 đến 23 và phút từ 00 đến 59.
   - Đổi giờ thành số phút. Nếu nhật ký không rỗng, so sánh với giờ của lượt cuối.
   - Chỉ khi tất cả hợp lệ mới thêm lượt vào cuối danh sách.
5. Nếu chọn chức năng 3, hiển thị menu phụ:
   - Chọn 1: duyệt nhật ký, đếm các lượt có mã thẻ trùng nhau sau khi chuẩn hóa.
   - Chọn 2: duyệt nhật ký và tăng bộ đếm của giờ tương ứng trong list 24 phần tử; sau đó tìm vị trí có số đếm lớn nhất.
6. Nếu chọn chức năng 4:
   - Với từng n, tạo nhật ký giả lập bằng `make_big_logs(n)`.
   - Dùng `timeit` đo `count_card` và `busiest_hour`.
   - Chia tổng thời gian cho số lần lặp để lấy thời gian trung bình một lần gọi, sau đó đổi sang mili giây.
   - Tính tỉ lệ thời gian hiện tại chia thời gian của kích thước trước.
7. Nếu chọn chức năng 5, in `Đã lưu nhật ký. Tạm biệt!` và kết thúc. Nếu lựa chọn không hợp lệ, báo lỗi rồi quay lại menu.

Các hàm nghiệp vụ trong `quet_the.py` chỉ nhận dữ liệu qua tham số và trả kết quả hoặc phát sinh `ValueError`; không gọi `input()` hay `print()`. Phần nhập và hiển thị được đặt trong `main.py`.

## 3. Big-O

Gọi n là tổng số lượt trong nhật ký và k là số lượt cần xem.

| Thao tác | Thời gian | Bộ nhớ phụ | Lý do |
|---|---:|---:|---|
| Xem k lượt gần nhất | O(k) | O(k) nếu tạo list kết quả | Chỉ lấy và đảo tối đa k phần tử cuối; không duyệt toàn bộ n phần tử. |
| Ghi lượt mới | O(1) trung bình | O(1) | Kiểm tra mã và giờ có độ dài cố định; `append()` vào cuối list có thời gian trung bình O(1). |
| Đếm lượt theo thẻ | O(n) | O(1) | Duyệt từng lượt, chỉ giữ một biến đếm. |
| Tìm giờ đông nhất | O(n) | O(1) | Duyệt n lượt và dùng list đúng 24 bộ đếm. Duyệt thêm 24 phần tử để tìm giờ lớn nhất; 24 là hằng số. |

**Lưu ý về bộ nhớ của chức năng tìm giờ đông nhất:** `dem_gio = [0] * 24` luôn có 24 phần tử, không phụ thuộc nhật ký có bao nhiêu lượt. Vì vậy bộ nhớ phụ là O(1), đúng yêu cầu không tăng theo số lượt.

Với chức năng xem k lượt, list kết quả chứa tối đa k bản sao lượt quẹt nên bộ nhớ phụ là O(k). Nếu chỉ xét thao tác lấy từng phần tử và in trực tiếp mà không tạo list kết quả thì có thể dùng O(1), nhưng hàm `latest()` hiện trả về một list nên O(k) là cách phân tích phù hợp.

## 4. Số đo trên máy thực thi

- Phiên bản Python: **3.13.5**.
- Cách đo: `timeit`, `number=10`; mỗi số đo là thời gian trung bình một lần gọi, đổi sang mili giây.
- Nhật ký giả lập được tạo trước khi đo từng thao tác.

| n | Đếm lượt một thẻ (ms) | Giờ đông nhất (ms) |
|---:|---:|---:|
| 20.000 | 0.89 | 0.97 |
| 40.000 | 1.66 (x1.9) | 2.22 (x2.3) |
| 80.000 | 3.62 (x2.2) | 4.12 (x1.9) |

### Nhận xét

Khi số lượt tăng gấp đôi, thời gian đo được tăng khoảng 1,9 đến 2,3 lần. Kết quả nhìn chung phù hợp với độ phức tạp O(n) của cả `count_card()` và `busiest_hour()`, vì hai hàm đều duyệt qua toàn bộ nhật ký một lần.

Không nên kết luận chỉ từ một lần chạy vì thời gian thực tế còn chịu ảnh hưởng của CPU, tiến trình nền, bộ nhớ đệm và sai số đo. Nên đo nhiều lần, lấy trung bình và so sánh xu hướng ở nhiều kích thước dữ liệu. Các số đo có thể khác trên máy khác.
