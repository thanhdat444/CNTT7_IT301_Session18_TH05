"""Bộ lọc "Sắp xếp theo" nhiều tiêu chí trên trang tìm kiếm của Tiki: xếp nhiều lượt nhờ tính ổn định của sorted."""

FIELDS = {"giá": 2, "đánh giá": 3, "đã bán": 4, "tên": 1}
ALLOWED = ("giá tăng", "giá giảm", "đánh giá giảm", "đã bán giảm", "tên tăng")


def make_products():
    """Có sẵn. Dữ liệu mẫu: list [mã, tên, giá (nghìn đồng), đánh giá, đã bán] theo thứ tự đăng bán."""
    return [["TK01", "Tai nghe Sony", 890, 4.8, 1200], ["TK02", "Sạc dự phòng Anker", 590, 4.8, 3500],
            ["TK03", "Bình giữ nhiệt Lock&Lock", 350, 4.6, 3500], ["TK04", "Chuột Logitech", 590, 4.7, 2100],
            ["TK05", "Bàn phím Akko", 1290, 4.8, 900], ["TK06", "Đèn bàn Xiaomi", 350, 4.6, 1500]]


def parse_criteria(text: str):
    """Tách chuỗi tiêu chí cách nhau bằng dấu phẩy (bỏ khoảng trắng, không phân biệt hoa thường, bỏ phần rỗng).

    Trả list tiêu chí theo thứ tự ưu tiên (đầu list là tiêu chí chính). Kiểm tra theo thứ tự xuất hiện:
    tiêu chí ngoài ALLOWED, tiêu chí lặp, hai chiều của cùng một trường (mâu thuẫn); cuối cùng list rỗng.
    """
    criteria = []

    parts = text.split(",")

    for part in parts:
        item = " ".join(part.strip().lower().split())

        if (item == ""):
            continue

        if (item not in ALLOWED):
            raise ValueError(f"Tiêu chí không hợp lệ: {item}")

        if (item in criteria):
            raise ValueError(f"Tiêu chí bị lặp: {item}")

        field = item.rsplit(" ", 1)[0]

        for old in criteria:
            old_field = old.rsplit(" ", 1)[0]

            if (old_field == field) and (item != old):
                raise ValueError(f"Tiêu chí mâu thuẫn: {item}")

        criteria.append(item)

    if not criteria:
        raise ValueError("Cần ít nhất một tiêu chí")

    return criteria


def sort_products(products, criteria):
    """List MỚI xếp theo criteria (list đã kiểm tra); bằng nhau ở mọi tiêu chí thì giữ thứ tự đăng bán.

    Xếp nhiều lượt bằng sorted, mỗi lượt một trường, từ tiêu chí phụ nhất tới tiêu chí chính; không sửa products.
    """
    result = products[:]

    for criterion in reversed(criteria):
        filed, direction = criterion.rsplit(" ", 1)
        column = FIELDS[filed]

        result = sorted(
            result,
            key=lambda product: product[column],
            reverse=(direction == "giảm")
        )

    return result

def add_product(products: list, name: str, price_text, rating_text, sold_text):
    """Thêm sản phẩm vào cuối với mã kế tiếp (TK07, TK08, ...); trả mã."""
    name = name.strip()

    if (not name):
        raise ValueError("Tên sản phẩm không được để trống")

    if (not price_text.isdigit()):
        raise ValueError("Giá phải là số nguyên từ 1 đến 100000 (nghìn đồng)")

    price_text = int(price_text)

    if not (1<= price_text <= 100000):
        raise ValueError("Giá phải là số nguyên từ 1 đến 100000 (nghìn đồng)")

    if (len(rating_text) != 3 or rating_text[1] != "." or not rating_text[0].isdigit() or not rating_text[2].isdigit()):
        raise ValueError("Đánh giá phải có dạng X.Y từ 1.0 đến 5.0")

    rating_text = float(rating_text)

    if not (1.0 <= rating_text <= 5.0):
        raise ValueError("Đánh giá phải có dạng X.Y từ 1.0 đến 5.0")

    if (not sold_text.isdigit()):
        raise ValueError("Số đã bán phải là số nguyên không âm")

    sold_text = int(sold_text)

    if (sold_text <= 0):
        raise ValueError("Số đã bán phải là số nguyên không âm")

    code = f"TK{len(products) + 1:02d}"

    products.append([
        code,
        name,
        price_text,
        rating_text,
        sold_text
    ])

    return code
