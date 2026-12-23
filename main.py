"""Chương trình menu dòng lệnh bộ lọc sắp xếp Tiki. Chạy: python main.py"""
from bo_loc import ALLOWED, make_products, parse_criteria, sort_products, add_product


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== TIKI - SẮP XẾP KẾT QUẢ TÌM KIẾM =====")
    print("1. Xem sản phẩm (thứ tự đăng bán)")
    print("2. Sắp xếp theo tiêu chí")
    print("3. Đăng bán sản phẩm")
    print("4. Thoát")


def show_rows(rows):
    """Có sẵn. In từng dòng "1. TK03 | Bình giữ nhiệt Lock&Lock | 350k | 4.6 sao | 3500 đã bán"."""
    for k, (code, name, price, rating, sold) in enumerate(rows, 1):
        print("%d. %s | %s | %dk | %.1f sao | %d đã bán" % (k, code, name, price, rating, sold))


def sorted_product(product):
    print(f"Tiêu chí: {", ".join(ALLOWED)}")
    text = input("Nhập tiêu chí, cách nhau bằng dấu phẩy: ").strip()

    try:
        criteria = parse_criteria(text)
        sorted = sort_products(product, criteria)

        print(f"Sắp xếp theo: {" > ".join(criteria)}")
        show_rows(sorted)

    except ValueError as e:
        print(f"Lỗi: {e}")

def add_product_main(product):
    name = input("Nhập tên sản phẩm: ")
    price = input("Nhập giá (nghìn đồng): ")
    rating = input("Nhập đánh giá (X.Y): ")
    sold = input("Nhập số đã bán: ")

    try:
        code = add_product(product, name, price, rating, sold)

        print(f"Đã đăng bán {code}")
    except ValueError as e:
        print(f"Lỗi: {e}")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-4; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    product = make_products()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()

        match choice:
            case "1":
                show_rows(product)
            case "2":
                sorted_product(product)
            case "3":
                add_product_main(product)
            case "4":
                print("Cảm ơn đã dùng chương trình!!!")
                break
            case _:
                print("Lỗi: Lựa chọn không hợp lệ")


if __name__ == "__main__":
    main()
