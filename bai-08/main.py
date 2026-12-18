"""Chương trình menu dòng lệnh công thức khuyến mãi Haravan. Chạy: python main.py"""
from cong_thuc import Shop, money, eval_v1, eval_v2, set_formula, promo_prices, benchmark

SIZES = (1000, 2000, 4000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== HARAVAN - CÔNG THỨC KHUYẾN MÃI =====")
    print("1. Xem giá khuyến mãi")
    print("2. Đổi công thức")
    print("3. Thử công thức với một giá")
    print("4. Đo so sánh hai giải pháp")
    print("5. Thoát")


# Khởi tạo cửa hàng
shop = Shop()

def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ")
        if not choice.isdigit():
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
            continue
        choice = int(choice)
        match choice:
            # Chức năng 1: Xem giá khuyến mãi
            case 1:
                print("Công thức:", shop.formula)
                try:
                    # Lấy danh sách giá khuyến mãi
                    prices = promo_prices(shop)

                    # In thông tin từng sản phẩm
                    for code, name, original, promo in prices:
                        print(f"{code} | {name} | {money(original)} -> {money(promo)}")

                except ValueError as error:
                    print("Lỗi:", error)

            # Chức năng 2: Đổi công thức
            case 2:
                text = input("Công thức: ")

                try:
                    # Kiểm tra và lưu công thức mới
                    formula = set_formula(shop, text)
                    print("Đã áp dụng:", formula)

                except ValueError as error:
                    print("Lỗi:", error)

            # Chức năng 3: Thử công thức với một giá
            case 3:
                print("1. Giải pháp 1")
                print("2. Giải pháp 2")

                # Nhận lựa chọn giải pháp
                method = input("Chọn giải pháp (1-2): ")

                # Chỉ chấp nhận 1 hoặc 2
                if method not in ("1", "2"):
                    print("Lựa chọn không hợp lệ.")
                    continue

                # Nhận công thức cần thử
                text = input("Công thức: ")

                # Nhận giá gốc
                price_text = input("Giá gốc: ")

                # Kiểm tra giá gốc phải là số nguyên không âm
                if not price_text.isdigit():
                    print("Lỗi: Giá gốc phải là số nguyên không âm.")
                    continue

                # Chuyển giá gốc sang số nguyên
                price = int(price_text)

                # Chọn hàm tính toán tương ứng
                match method:
                    case "1":
                        evaluator = eval_v1
                    case "2":
                        evaluator = eval_v2

                try:
                    # Tính và in kết quả
                    result = evaluator(text, price)
                    print("Kết quả:", money(result))

                except ValueError as error:
                    print("Lỗi:", error)

            # Chức năng 4: So sánh thời gian hai giải pháp
            case 4:
                sizes = (1000, 2000, 4000)   # Các kích thước dùng để đo
                results = benchmark(sizes)

                print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
                for n, time_v1, time_v2 in results:
                    print(f"{n} | {time_v1:.1f} | {time_v2:.1f}")

            case 5:
                print("Đã lưu công thức. Tạm biệt!")
                break
            case _:
                print("Lựa chọn không hợp lệ.")


if __name__ == "__main__":
    main()