## 1. Phân tích Input/Output

### Chức năng 1: Kiểm tra mã vận đơn

**Trường hợp 1: Kiểm tra một mã**

- Input: Mã vận đơn do người dùng nhập.
- Xử lý:
  - Chuyển mã về chữ hoa.
  - Loại bỏ dấu cách và dấu gạch ngang.
  - Kiểm tra mã có đúng định dạng JT và 10 chữ số không.
  - Kiểm tra chữ số cuối bằng thuật toán Luhn.
- Output:
  - Mã đúng: Mã JT8402193752 hợp lệ.
  - Mã sai checksum: Mã JT8402193753 sai chữ số kiểm tra.
  - Sai định dạng: Lỗi: Mã vận đơn phải gồm JT và 10 chữ số.

**Trường hợp 2: Tính chữ số kiểm tra**

- Input: 9 chữ số đầu.
- Xử lý: Tính tổng Luhn, sau đó tìm chữ số cuối để tổng chia hết cho 10.
- Output: Mã đầy đủ gồm JT, 9 chữ số đầu và chữ số kiểm tra.

### Chức năng 2: Nhận đơn

- Input: Mã vận đơn và tên người nhận.
- Xử lý:
  - Làm sạch mã.
  - Kiểm tra định dạng.
  - Kiểm tra chữ số kiểm tra.
  - Kiểm tra mã đã tồn tại chưa.
  - Kiểm tra tên người nhận.
  - Thêm đơn nếu dữ liệu hợp lệ.
- Output: Thông báo theo kết quả của hàm receive().

### Chức năng 3: Kiểm tra lô mã

- Input: Các mã vận đơn cách nhau bằng dấu phẩy.
- Xử lý:
  - Tách chuỗi thành danh sách mã.
  - Sử dụng invalid_codes() để tìm mã sai.
  - Đếm số mã hợp lệ.
- Output:
  - In số mã hợp lệ trên tổng số mã.
  - In danh sách mã sai nếu có.
  - Nếu không có mã sai thì không in dòng Mã sai.

### Chức năng 4: Xem đơn đã nhận

- Input: Danh sách đơn đã nhận.
- Output: Hiển thị danh sách đơn.
- Nếu danh sách rỗng: Thông báo chưa có đơn hàng.

### Chức năng 5: Thoát

- Input: Lựa chọn 5.
- Output: Cảm ơn quý khách. Hẹn gặp lại!

## 2. Luồng chương trình

1. Khởi tạo dữ liệu bằng make_parcels().
2. Hiển thị menu chính.
3. Nhận lựa chọn của người dùng.
4. Thực hiện chức năng tương ứng.
5. Nếu dữ liệu sai thì thông báo lỗi, không làm dừng chương trình.
6. Quay lại menu chính.
7. Nếu chọn 5 thì kết thúc chương trình.

## 3. Phân tích các hàm đệ quy

### 3.1. Hàm clean(text)

- Trường hợp cơ sở: Chuỗi rỗng trả về chuỗi rỗng.
- Bước đệ quy:
  - Lấy ký tự đầu tiên.
  - Chuyển thành chữ hoa.
  - Nếu là dấu cách hoặc dấu gạch ngang thì bỏ qua.
  - Nếu không thì giữ lại ký tự.
  - Gọi lại hàm với text[1:].
- Điều kiện dừng: Mỗi lần gọi, chuỗi giảm một ký tự. Khi chuỗi rỗng thì dừng.

### 3.2. Hàm luhn_sum(digits, double)

- Trường hợp cơ sở: Chuỗi rỗng trả về 0.
- Bước đệ quy:
  - Lấy chữ số cuối cùng.
  - Nếu double là True thì nhân đôi.
  - Nếu kết quả lớn hơn 9 thì trừ 9.
  - Cộng giá trị vừa tính với kết quả của phần còn lại.
  - Đảo trạng thái double khi gọi đệ quy.
- Điều kiện dừng: Mỗi lần gọi, chuỗi giảm một chữ số.

### 3.3. Hàm invalid_codes(codes)

- Trường hợp cơ sở: Danh sách rỗng trả về danh sách rỗng.
- Bước đệ quy:
  - Lấy mã đầu tiên.
  - Làm sạch mã và kiểm tra tính hợp lệ.
  - Nếu mã sai thì thêm vào danh sách kết quả.
  - Tiếp tục kiểm tra phần còn lại.
- Điều kiện dừng: Danh sách giảm một phần tử sau mỗi lần gọi.

## 4. Chạy tay hàm luhn_sum

Với lời gọi:

luhn_sum("8402193752", False)

Quy tắc: Bắt đầu từ phải sang trái. Chữ số cuối không nhân đôi, chữ số tiếp theo được nhân đôi.

| Chữ số | Có nhân đôi? | Giá trị sau xử lý |
|---|---|---|
| 2 | Không | 2 |
| 5 | Có | 10 - 9 = 1 |
| 7 | Không | 7 |
| 3 | Có | 6 |
| 9 | Không | 9 |
| 1 | Có | 2 |
| 2 | Không | 2 |
| 0 | Có | 0 |
| 4 | Không | 4 |
| 8 | Có | 16 - 9 = 7 |

Tổng:

2 + 1 + 7 + 6 + 9 + 2 + 2 + 0 + 4 + 7 = 40.

Vì 40 chia hết cho 10 nên mã vận đơn hợp lệ.

## 5. Độ phức tạp của clean()

Giả sử chuỗi ban đầu có n ký tự.

Mỗi lần gọi clean(), chương trình sử dụng text[1:] để tạo chuỗi mới.

Số ký tự phải chép:

- Lần 1: n - 1 ký tự.
- Lần 2: n - 2 ký tự.
- Lần 3: n - 3 ký tự.
- ...
- Lần cuối: 1 ký tự.

Tổng số ký tự phải chép:

(n-1) + (n-2) + ... + 1

= n(n-1)/2

= (n²-n)/2.

Do đó:

- Độ phức tạp thời gian: O(n²).
- Độ phức tạp bộ nhớ phụ do tạo chuỗi mới: O(n²) nếu tính tổng các chuỗi tạm thời được tạo trong quá trình đệ quy.
- Độ sâu đệ quy: O(n).

Kết luận: clean() có độ phức tạp thời gian O(n²) do thao tác cắt chuỗi text[1:] tạo chuỗi mới ở mỗi lần gọi.

