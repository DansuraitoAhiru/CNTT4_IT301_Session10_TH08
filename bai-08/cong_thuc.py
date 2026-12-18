"""Nghiệp vụ công thức giá khuyến mãi dạng hậu tố trên Haravan.

Công thức viết dạng hậu tố (toán tử đứng sau hai toán hạng, không cần ngoặc), các phần cách nhau bằng khoảng trắng:
số nguyên không âm, biến gia (giá gốc), toán tử + - * / (/ là chia lấy phần nguyên //).
Ví dụ "gia 90 * 100 /" là giảm 10%; "gia 20000 -" là giảm 20.000đ.
"""
import timeit

OPS = ("+", "-", "*", "/")   # các dấu này đc gọi là toán tử
INVALID = "Biểu thức không hợp lệ"
DIV_ZERO = "Không chia được cho 0"


def to_tokens(text, price):
    """Có sẵn. Tách công thức thành list: số (int) hoặc toán tử (str); gia thay bằng price. Phần lạ hoặc công thức trống báo
    ValueError(INVALID)."""
    parts = text.split()
    if not parts:
        raise ValueError(INVALID)
    tokens = []
    for part in parts:
        if part == "gia":
            tokens.append(price)
        elif part.isdigit():
            tokens.append(int(part))
        elif part in OPS:
            tokens.append(part)
        else:
            raise ValueError(INVALID)
    return tokens
# print(to_tokens("gia 36 -", 169))


def apply(op, a, b):
    """Có sẵn. a op b; chia cho 0 báo ValueError(DIV_ZERO)."""
    if op == "+":
        return a + b
    if op == "-":
        return a - b
    if op == "*":
        return a * b
    if b == 0:
        raise ValueError(DIV_ZERO)
    return a // b
# print(apply("-", 169, 36))


def eval_v1(text, price):
    """Giải pháp 1. Giá trị công thức với gia = price. Lỗi: ValueError(INVALID) khi phần lạ, thiếu toán hạng, thừa toán hạng;
    ValueError(DIV_ZERO) khi chia cho 0 (xét theo thứ tự tính từ trái sang phải). Không làm đổi gì ngoài biến cục bộ."""
    tokens = to_tokens(text, price)  # chuyển công thức thành ds số và toán tử
    while True:   # tiếp tục lặp lại để tính cho đến khi nào ko còn toán tử, dùng while vì số lượng toán tử sẽ ko cố định, mỗi lần tính toán xong ds lại thay đổi
        index = -1   # đánh dấu ko phải toán tử
        for i in range(len(tokens)):  # xét hết các phần tử nếu chưa tìm thấy toán tử
            if tokens[i] in OPS:    # phần tử hiện tại là 1 toán tử
                index = i     # lưu lại ngay vị trí
                break   # dừng ngay vòng for để bắt đầu xử lý toán tử này
        if index == -1:    # vì ko phải lúc nào cũng là toán tử, nên cần xác nhận không tìm thấy toán tử và kết thúc quá trình tính
            break
        if index < 2:
            raise ValueError(INVALID)

        a = tokens[index - 2]   # lấy toán hạng (giá trị) đầu tiên vì toán tử luôn phải nằm sau 2 pt
        b = tokens[index - 1]   # vd: 2, + là ko đc; 2, 3, + là hợp lệ thì a=2, b=3
        op = tokens[index]      # biến lưu toán tử, như vd trên thì là +
        result = apply(op, a, b)   # tính toán
        tokens[index - 2: index+1] = [result]   # thay cả 2, 3, + bằng luôn kết quả 5 rồi xét tiếp 5, 4, - chẳng hạn           
    if len(tokens) != 1:    # tính xong thì chỉ cần 1 kết quả cuối cùng
        raise ValueError(INVALID)
    return tokens[0]
# print(eval_v1("gia 36 -", 169))


def eval_v2(text, price):
    """Giải pháp 2: cùng kết quả, cùng lỗi, cách làm khác, nhanh hơn rõ rệt; công thức 200.001 phần trong 1 giây."""
    tokens = to_tokens(text, price)
    stack = []
    for token in tokens:
        if token not in OPS:   # nếu pt là số
            stack.append(token) # nhét vào cuối stack
        else:  # nếu là toán tử
            if len(stack) < 2:  # chưa đủ 2 phần tử
                raise ValueError(INVALID)
            b = stack.pop()  # lấy pt trên đỉnk ra trc
            a = stack.pop()

            result = apply(token, a, b)
            stack.append(result)  # lại thêm vào stack thôi, vd stack = [2, 3] đến + thì lấy 2 và 3 rồi result = 5 thêm thành [5] rồi lại tính lại thêm
    if len(stack) != 1:  # chỉ cần 1 kết quả cuối cùng thôi mà
        raise ValueError(INVALID)
    return stack[0]
# print(eval_v2("gia 36 -", 169))


class Shop:
    """Có sẵn. Sản phẩm (mã, tên, giá gốc) và công thức đang áp dụng."""

    def __init__(self):
        self.products = [("SP01", "Áo thun", 250000), ("SP02", "Quần jean", 480000), ("SP03", "Mũ lưỡi trai", 120000)]
        self.formula = "gia"


def money(value):
    """Có sẵn. 225000 -> "225.000đ"."""
    return ("-" if value < 0 else "") + f"{abs(value):,}".replace(",", ".") + "đ"


def set_formula(shop, text):  # shop là cửa hàng ứng với ds sản phẩm và công thức hiện tại, text là ct mới
    """Đổi công thức (bỏ khoảng trắng thừa): phải tính được (eval_v2) cho mọi sản phẩm và không ra giá âm, không thì báo lỗi của
    eval_v2 hoặc ValueError("Giá sau khuyến mãi của <mã> bị âm") (sản phẩm đầu tiên bị âm) và giữ công thức cũ. Trả về công thức."""
    formula = " ".join(text.split())   # vd text = "  gia 100    -" thì split xóa khoảng trắng và lưu lại thành ["gia", "100", "-"] nma vẫn cần hợp lại thành 1 chuỗi cách nhau
    for code, name, price in shop.products:  # vì phải áp dụng cho toàn bộ sp
        result = eval_v2(formula, price)   # tính thử với công thức mới
        if result < 0:  # nếu khuyên mãi âm thì từ chối công thức mới
            raise ValueError(f"Giá sau khuyến mãi của {code} bị âm")
    shop.formula = formula # ổn thì mới gán lại ct mới
    return formula
shop = Shop()
# print(set_formula(shop, "gia 100000 -"))


def promo_prices(shop):
    """List (mã, tên, giá gốc, giá khuyến mãi) theo công thức hiện tại."""
    result = []   
    for code, name, price in shop.products:
        promo_price = eval_v2(shop.formula, price)
        result.append((code, name, price, promo_price))
    return result
# print(promo_prices(shop))


def benchmark(sizes):
    """Với từng n: công thức "gia" + n lần " 1 +"; đo (ms) eval_v1 và eval_v2 với giá 100. Trả về list bộ (n, ms 1, ms 2)."""
    result = []
    for n in sizes: # phải duyệt qua số lượng toán tử ta truyền vào
        formula = "gia" + " 1 +" * n  # ct cho sẵn, vd sizes [1, 2, 3, 4] = 4 => n = 3 thì 4 số chỉ có thể có tối đa 3 phép tính thôi
        time_v1 = timeit.timeit(lambda: eval_v1(formula, 100), number=1) * 1000  # * 1000 để đổi từ giây sang ms cho dễ quan sát
        time_v2 = timeit.timeit(lambda: eval_v2(formula, 100), number=1) *1000
        result.append((n, time_v1, time_v2))
    return result
# print(benchmark([1,2,3,4]))