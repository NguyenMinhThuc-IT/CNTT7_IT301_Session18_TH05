"""Chương trình menu dòng lệnh bộ lọc sắp xếp Tiki. Chạy: python main.py"""
from Session20.solution05.bo_loc import ALLOWED, make_products, parse_criteria, sort_products, add_product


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


def main():
    """Vòng lặp menu: đọc lựa chọn 1-4; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    products = make_products()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()

        match choice:
            case "1":
                show_rows(products)

            case "2":
                print("Tiêu chí hỗ trợ:", ", ".join(ALLOWED))
                text = input("Nhập tiêu chí (cách nhau dấu phẩy): ")
                try:
                    criteria = parse_criteria(text)
                    ranked = sort_products(products, criteria)
                    print("Sắp xếp theo:", " > ".join(criteria))
                    show_rows(ranked)
                except ValueError as error:
                    print(f"Lỗi: {error}")

            case "3":
                name = input("Tên sản phẩm: ")
                price_text = input("Giá (nghìn đồng): ")
                rating_text = input("Đánh giá (X.Y): ")
                sold_text = input("Số đã bán: ")
                try:
                    code = add_product(products, name, price_text, rating_text, sold_text)
                    print(f"Đã đăng bán {code}")
                except ValueError as error:
                    print(f"Lỗi: {error}")

            case "4":
                print("Tạm biệt!")
                break

            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()