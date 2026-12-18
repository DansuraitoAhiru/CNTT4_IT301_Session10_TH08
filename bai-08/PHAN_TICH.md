# Phân tích và thiết kế: công thức khuyến mãi Haravan

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | - | Mã SP, tên SP, giá gốc, giá khuyến mãi | Lỗi nếu công thức hiện tại không hợp lệ |
| 2 | Công thức hậu tố (str) | Thông báo áp dụng công thức mới | Thứ tự toán hạng: `5 3 -` là 2, không phải -2; `10 3 /` là 3; Thiếu, thừa toán hạng: `gia +`, `1 2`, `+`, công thức trống: không hợp lệ; Phần lạ: `%`, số âm viết liền (`-5`): không hợp lệ. |
| 3 | Giải pháp (str), công thức (str), giá gốc (int) | Kết quả tính giá | `Biểu thức không hợp lệ`, `Không chia được cho 0`, giá gốc không hợp lệ |
| 4 | - | bảng dạng "n | giải pháp 1 (ms) | giải pháp 2 (ms)" | - |
| 5| Lựa chọn (int) | Thông báo tạm biệt | Lựa chọn không hợp lệ nếu nhập ngoài 1–5 |

## 2. Luồng chương trình

1. Khởi tạo cửa hàng với danh sách sản phẩm và công thức mặc định `gia`
2. Gọi `show_menu()` để hiển thị các chức năng
3. Nhận lựa chọn chức năng và kiểm tra dữ liệu nhập
4. Dùng `match-case` để xử lý chức năng tương ứg:
   - Xem giá khuyến mãi: gọi `promo_prices()`
   - Đổi công thức: gọi `set_formula()`
   - Thử công thức: gọi `eval_v1()` hoặc `eval_v2()`
   - Đo thời gian: gọi `benchmark()`
   - Thoát: kết thúc chương trình
5. Nếu nhập sai hoặc xảy ra lỗi, thông báo và quay lại menu

## 3. Hai giải pháp

### Giải pháp 1

- Chuyển công thức thành danh sách token bằng `to_tokens()`
- Duyệt từ trái sang phải để tìm toán tử đầu tiên
- Lấy hai toán hạng đứng trước toán tử để tính toán
- Thay hai toán hạng và toán tử bằng kết quả
- Lặp lại đến khi danh sách chỉ còn một phần tử
- Độ phức tạp thời gian: O(n²), do phải tìm kiếm và thay thế nhiều lần trong danh sách

### Giải pháp 2

- Chuyển công thức thành danh sách token bằng `to_tokens()`
- Dùng Stack để lưu các toán hạng
- Duyệt từng token:
  - Gặp số: đưa vào Stack
  - Gặp toán tử: lấy hai toán hạng ra, tính toán rồi đưa kết quả trở lại Stack
- Kết thúc, Stack phải còn đúng một phần tử
- Độ phức tạp thời gian: O(n), do chỉ duyệt công thức một lần

## 4. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Tốc độ (Big-O, số đo) | O(n²), chậm hơn khi công thức dài | O(n), nhanh hơn |
| Bộ nhớ phụ | O(n), dùng danh sách token | O(n), dùng danh sách token và Stack |
| Độ dễ đọc | Dễ hiểu cách tìm và thay thế | Dễ hiểu nếu nắm được Stack |
| Dễ bảo trì | Cần xử lý việc thay đổi vị trí phần tử | Luồng xử lý rõ ràng, ít thao tác |
| Phù hợp công thức dài | Không phù hợp do thời gian tăng nhanh | Phù hợp, xử lý được 200.001 phần trong giới hạn yêu cầu |

Phiên bản Python, máy đo: Python `3.14.5`, Máy đo: CPU `12th Gen Intel(R) Core(TM) i5-12450H`, RAM `15.7 GB`, hệ điều hành Windows

| n | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---|---|---|
| 1.000 | 4.4 | 0.7 |
| 2.000 | 18.0 | 0.9 |
| 4.000 | 46.9 | 1.5 |

**Lựa chọn và lý do:**

Chọn giải pháp 2 vì có độ phức tạp chỉ có O(n), nên tốc độ xử lý tốt hơn, code nhìn gọn dễ hiểu hơn khi chỉ cần áp dụng append và pop, lại còn gần kiến thức bài trc, quá đã òi
