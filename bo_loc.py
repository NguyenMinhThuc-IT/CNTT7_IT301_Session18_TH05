"""Bộ lọc "Sắp xếp theo" nhiều tiêu chí trên trang tìm kiếm của Tiki: xếp nhiều lượt nhờ tính ổn định của sorted."""

FIELDS = {"giá": 2, "đánh giá": 3, "đã bán": 4, "tên": 1}
ALLOWED = ("giá tăng", "giá giảm", "đánh giá giảm", "đã bán giảm", "tên tăng")


def make_products():
    """Có sẵn. Dữ liệu mẫu: list [mã, tên, giá (nghìn đồng), đánh giá, đã bán] theo thứ tự đăng bán."""
    return [["TK01", "Tai nghe Sony", 890, 4.8, 1200], ["TK02", "Sạc dự phòng Anker", 590, 4.8, 3500],
            ["TK03", "Bình giữ nhiệt Lock&Lock", 350, 4.6, 3500], ["TK04", "Chuột Logitech", 590, 4.7, 2100],
            ["TK05", "Bàn phím Akko", 1290, 4.8, 900], ["TK06", "Đèn bàn Xiaomi", 350, 4.6, 1500]]


def parse_criteria(text):
    """Tách chuỗi tiêu chí cách nhau bằng dấu phẩy (bỏ khoảng trắng, không phân biệt hoa thường, bỏ phần rỗng).

    Trả list tiêu chí theo thứ tự ưu tiên (đầu list là tiêu chí chính). Kiểm tra theo thứ tự xuất hiện:
    tiêu chí ngoài ALLOWED, tiêu chí lặp, hai chiều của cùng một trường (mâu thuẫn); cuối cùng list rỗng.
    """
    result = []
    seen_criteria = set()
    seen_fields = set()

    for part in text.split(","):
        # Gom các khoảng trắng thừa ở giữa và hai đầu, đổi về chữ thường
        norm = " ".join(part.split()).lower()
        if not norm:
            continue

        if norm not in ALLOWED:
            raise ValueError(f"Tiêu chí không hợp lệ: {norm}")
        if norm in seen_criteria:
            raise ValueError(f"Tiêu chí bị lặp: {norm}")

        # Tách phần tên trường (bỏ từ cuối là "tăng" hoặc "giảm")
        field = norm.rsplit(" ", 1)[0]
        if field in seen_fields:
            raise ValueError(f"Tiêu chí mâu thuẫn: {norm}")

        seen_criteria.add(norm)
        seen_fields.add(field)
        result.append(norm)

    if not result:
        raise ValueError("Cần ít nhất một tiêu chí")

    return result


def sort_products(products, criteria):
    """List MỚI xếp theo criteria (list đã kiểm tra); bằng nhau ở mọi tiêu chí thì giữ thứ tự đăng bán.

    Xếp nhiều lượt bằng sorted, mỗi lượt một trường, từ tiêu chí phụ nhất tới tiêu chí chính; không sửa products.
    """
    result = list(products)
    # Duyệt ngược từ tiêu chí phụ nhất về tiêu chí chính để tận dụng tính ổn định (Timsort) của sorted()
    for crit in reversed(criteria):
        field, direction = crit.rsplit(" ", 1)
        col = FIELDS[field]
        is_desc = (direction == "giảm")
        result = sorted(result, key=lambda p: p[col], reverse=is_desc)
    return result


def add_product(products, name, price_text, rating_text, sold_text):
    """Thêm sản phẩm vào cuối với mã kế tiếp (TK07, TK08, ...); trả mã."""
    clean_name = name.strip()
    if not clean_name:
        raise ValueError("Tên sản phẩm không được để trống")

    raw_price = price_text.strip()
    if not raw_price.isdigit():
        raise ValueError("Giá phải là số nguyên từ 1 đến 100000 (nghìn đồng)")
    price = int(raw_price)
    if not (1 <= price <= 100000):
        raise ValueError("Giá phải là số nguyên từ 1 đến 100000 (nghìn đồng)")

    raw_rating = rating_text.strip()
    parts = raw_rating.split(".")
    if (
        len(parts) != 2
        or not parts[0].isdigit()
        or not parts[1].isdigit()
        or len(parts[1]) != 1
        or len(parts[0]) != 1
    ):
        raise ValueError("Đánh giá phải có dạng X.Y từ 1.0 đến 5.0")
    rating = float(raw_rating)
    if not (1.0 <= rating <= 5.0):
        raise ValueError("Đánh giá phải có dạng X.Y từ 1.0 đến 5.0")

    raw_sold = sold_text.strip()
    if not raw_sold.isdigit():
        raise ValueError("Số đã bán phải là số nguyên không âm")
    sold = int(raw_sold)

    next_num = len(products) + 1
    code = f"TK{next_num:02d}"
    products.append([code, clean_name, price, rating, sold])
    return code