# Phân tích và thiết kế: Quay lại, Tiến tới VnExpress

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Chọn menu chính | Chuỗi `"1"` đến `"6"` (`str`) | Chạy chức năng tương ứng | Nhập ngoài 1–6 hoặc chữ (`"x"`, rỗng): `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.` |
| 1. Xem bài đang đọc | Không nhập thêm | `Đang đọc: <mã>` (ban đầu là `A100`) | Không có |
| 2. Mở bài | Mã bài dạng `A` + 3 chữ số, gõ thường được (`str`) | `Đang đọc: <mã>` | Sai dạng (`"B12"`, `"A12"`, `"A1234"`, `"Aabc"`, rỗng): `Lỗi: Mã bài phải có dạng A và 3 chữ số`<br>Mở lại đúng bài đang đọc: `Lỗi: Bạn đang đọc bài <mã>`<br>Mở bài mới sau khi quay lại: tự xóa sạch `forward`; đủ 5 bài trong `back` thì bài cũ nhất tự rơi ra |
| 3. Quay lại | Không nhập thêm | `Đang đọc: <mã>` (lấy bài gần nhất trong `back`) | `back` rỗng: `Lỗi: Không có bài để quay lại` |
| 4. Tiến tới | Không nhập thêm | `Đang đọc: <mã>` (lấy bài vừa rời đi trong `forward`) | `forward` rỗng: `Lỗi: Không có bài để tiến tới` |
| 5. Xem lịch sử (menu phụ) | Chọn `"1"` (quay lại được) hoặc `"2"` (tiến tới được) (`str`) | Danh sách mã cách nhau bằng `", "` (bài sẽ tới trước đứng trước), không làm đổi `back`, `forward` | Danh sách rỗng in `(trống)`<br>Chọn sai menu phụ (`"x"`): `Lựa chọn không hợp lệ.` |
| 6. Thoát | Không nhập thêm | `Cảm ơn bạn đã đọc VnExpress!` rồi thoát | Không có |

## 2. Luồng chương trình

1. Khởi tạo `reader = Reader()` (`current = "A100"`, `back = deque(maxlen=5)`, `forward = []`).
2. Vào vòng lặp `while True`:
   - Gọi `show_menu()` in menu 6 chức năng.
   - Đọc lựa chọn `choice = input("Chọn chức năng (1-6): ").strip()`.
   - Nếu `choice == "1"`: in `Đang đọc: <reader.current>`.
   - Nếu `choice == "2"`: nhập `Mã bài`, gọi `visit(reader, code_input)` trong `try ... except ValueError`: hợp lệ thì đẩy `current` vào `back`, xóa sạch `forward`, đổi `current` sang mã mới và in `Đang đọc: <mã>`; lỗi thì in `Lỗi: <thông báo>`.
   - Nếu `choice == "3"`: gọi `go_back(reader)` trong `try ... except ValueError`: nếu `back` có bài thì đẩy `current` vào `forward`, lấy bài cuối của `back` làm `current` và in `Đang đọc: <mã>`; nếu rỗng in `Lỗi: Không có bài để quay lại`.
   - Nếu `choice == "4"`: gọi `go_forward(reader)` trong `try ... except ValueError`: nếu `forward` có bài thì đẩy `current` vào `back`, lấy đỉnh `forward` làm `current` và in `Đang đọc: <mã>`; nếu rỗng in `Lỗi: Không có bài để tiến tới`.
   - Nếu `choice == "5"`: in menu phụ và đọc `sub_choice`:
     - `"1"` gọi `history(reader, "back")`, `"2"` gọi `history(reader, "forward")`, có phần tử thì in nối bằng `", "`, rỗng thì in `(trống)`.
     - Khác: in `Lựa chọn không hợp lệ.`.
   - Nếu `choice == "6"`: in `Cảm ơn bạn đã đọc VnExpress!` rồi `break`.
   - Khác: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.`.

## 3. Trạng thái sau từng thao tác

| Thao tác | current | back (cũ -> mới) | forward (đáy -> đỉnh) |
|---|---|---|---|
| Ban đầu (`Reader()`) | `A100` | `[]` | `[]` |
| Quay lại (lỗi: không có bài) | `A100` | `[]` | `[]` |
| Mở bài `a201` | `A201` | `[A100]` | `[]` |
| Mở bài `A202` | `A202` | `[A100, A201]` | `[]` |
| Mở bài `A202` (lỗi: đang đọc) | `A202` | `[A100, A201]` | `[]` |
| Quay lại lần 1 | `A201` | `[A100]` | `[A202]` |
| Quay lại lần 2 | `A100` | `[]` | `[A202, A201]` |
| Tiến tới | `A201` | `[A100]` | `[A202]` |
| Mở bài mới `A305` (xóa sạch `forward`) | `A305` | `[A100, A201]` | `[]` |
| Mở tiếp `A306`, `A307`, `A308`, `A309` (`back` đầy 5 bài -> `A100` tự rơi ra) | `A309` | `[A201, A305, A306, A307, A308]` | `[]` |

## 4. deque(maxlen) và Big-O

**Vì sao xóa phần tử đầu list mỗi lần đầy là chậm và dễ sai:**
- Dùng `list.pop(0)` khi lịch sử đầy phải dồn toàn bộ các phần tử còn lại sang trái (`O(n)` với `n` là giới hạn lịch sử); nếu giới hạn lớn sẽ tốn thời gian.
- Tự viết đoạn `if len(back) == MAX_BACK: back.pop(0)` phải nhớ đặt đúng thứ tự và lặp lại ở mọi chỗ thêm vào `back` (cả `visit` lẫn `go_forward`). Nếu gõ nhầm thành `pop()` (xóa cuối) thì lại xóa nhầm chính bài vừa đọc thay vì bài cũ nhất.

**`deque(maxlen=5)` làm gì khi `append` lúc đã đủ:**
- Khi `back` đã có đủ 5 phần tử và gọi `back.append(x)` (thêm bài vừa đọc vào đầu phải), `deque` tự động bỏ phần tử ở **đầu trái** (bài cũ nhất) rồi mới thêm `x` vào đầu phải — tất cả trong `O(1)` và không bao giờ vượt quá 5 phần tử.

**Big-O của các thao tác (với giới hạn `M = 5`, `k` là số phần tử hiện có trong `forward`):**

| Thao tác | Big-O | Lý do |
|---|---|---|
| `visit` | `O(1)` (hoặc `O(k)` khi xóa `forward`) | `check_code` cố định 4 ký tự, `back.append` tốn `O(1)`, `forward.clear()` giải phóng `k` phần tử đang có trong `forward`. |
| `go_back` | `O(1)` | `forward.append` và `back.pop()` đều thao tác ở đầu phải trong `O(1)`. |
| `go_forward` | `O(1)` | `back.append` và `forward.pop()` đều thao tác ở đầu phải trong `O(1)`. |
| `history(reader, "back")` | `O(1)` | `back` có tối đa `MAX_BACK = 5` phần tử cố định. |
| `history(reader, "forward")` | `O(k)` | Tạo bản sao đảo ngược gồm `k` phần tử của `forward` để không làm đổi dữ liệu gốc. |
