# Phân tích và thiết kế: bộ lọc sắp xếp Tiki

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| **1. Xem sản phẩm** | Chọn `"1"` (`str`). | In danh sách theo thứ tự đăng bán qua `show_rows(products)`. | — |
| **2. Sắp xếp theo tiêu chí** | Chọn `"2"`, nhập chuỗi tiêu chí cách nhau dấu phẩy (`str`). | In `Sắp xếp theo: <c1> > <c2>` rồi danh sách đã xếp (không sửa list gốc). | `Lỗi: Tiêu chí không hợp lệ: <t>`, `Lỗi: Tiêu chí bị lặp: <t>`, `Lỗi: Tiêu chí mâu thuẫn: <t>`, `Lỗi: Cần ít nhất một tiêu chí`. |
| **3. Đăng bán sản phẩm** | Chọn `"3"`, nhập tên, giá, đánh giá, số đã bán (`str`). | `Đã đăng bán <MÃ>` (mã kế tiếp `TK07`, `TK08`, ...). | `Lỗi: Tên sản phẩm không được để trống`, `Lỗi: Giá phải là số nguyên từ 1 đến 100000 (nghìn đồng)`, `Lỗi: Đánh giá phải có dạng X.Y từ 1.0 đến 5.0`, `Lỗi: Số đã bán phải là số nguyên không âm`. |
| **4. Thoát & Menu sai** | Chọn `"4"` hoặc chuỗi ngoài `1..4`. | `Tạm biệt!` và thoát vòng lặp. | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.`. |

## 2. Luồng chương trình

1. Khởi tạo `products = make_products()` (6 sản phẩm mẫu `TK01..TK06`).
2. Vòng lặp `while True`: in menu, đọc `choice`, rẽ nhánh bằng `match choice:`:
   - `case "1":` gọi `show_rows(products)`.
   - `case "2":` in danh sách `ALLOWED`, đọc chuỗi tiêu chí, gọi `parse_criteria` rồi `sort_products` trong `try...except ValueError`.
   - `case "3":` đọc tên, giá, đánh giá, số đã bán; gọi `add_product` trong `try...except ValueError`.
   - `case "4":` in `Tạm biệt!` rồi `break`.
   - `case _:` in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.`.

## 3. Xếp nhiều lượt và tính ổn định: chạy tay

Xếp `6` sản phẩm mẫu theo `["giá tăng", "đánh giá giảm"]`:
- **Thứ tự ban đầu:** `TK01(890, 4.8)`, `TK02(590, 4.8)`, `TK03(350, 4.6)`, `TK04(590, 4.7)`, `TK05(1290, 4.8)`, `TK06(350, 4.6)`.
- **Lượt 1 (tiêu chí phụ — `đánh giá giảm`):**
  `TK01(4.8)`, `TK02(4.8)`, `TK05(4.8)`, `TK04(4.7)`, `TK03(4.6)`, `TK06(4.6)`.
  *(Các sản phẩm bằng điểm `4.8` giữ thứ tự đăng bán `TK01, TK02, TK05` nhờ tính ổn định).*
- **Lượt 2 (tiêu chí chính — `giá tăng`):**
  `TK03(350, 4.6)`, `TK06(350, 4.6)`, `TK02(590, 4.8)`, `TK04(590, 4.7)`, `TK01(890, 4.8)`, `TK05(1290, 4.8)`.
  *(Cùng giá `590`, `TK02` đứng trước `TK04` nhờ lượt 1 đã xếp `4.8` trước `4.7`; cùng giá `350` và điểm `4.6`, `TK03` đứng trước `TK06` nhờ thứ tự đăng bán).*

## 4. So với khóa tuple; Big-O

- **Xếp nhiều lượt (`sorted` ổn định):** với $k$ tiêu chí và $n$ sản phẩm, thời gian **$O(k \cdot n \log n)$**, bộ nhớ phụ **$O(n)$**. Dễ hỗ trợ trộn lẫn chiều `tăng`/`giảm` trên cả kiểu chuỗi (`tên tăng`) lẫn kiểu số mà không cần đổi dấu.
- **Khóa tuple 1 lượt:** thời gian **$O(n \log n)$**, nhanh hơn khi $k$ lớn, nhưng khó xử lý `reverse` hỗn hợp nếu có trường chuỗi giảm dần.

## 5. Lưu đồ đọc chuỗi tiêu chí

```text
[Chuỗi text] -> [Tách theo ","] -> [Gom khoảng trắng & .lower()]
                                              |
                                     <Rỗng?> -Đúng-> [Bỏ qua]
                                              | Sai
                               <Trong ALLOWED?> -Sai-> [Lỗi: không hợp lệ]
                                              | Đúng
                             <Trong seen_criteria?> -Đúng-> [Lỗi: bị lặp]
                                              | Sai
                             <field trong seen_fields?> -Đúng-> [Lỗi: mâu thuẫn]
                                              | Sai
                           [Thêm vào result, seen_criteria, seen_fields]
                                              |
                                  <result rỗng?> -Đúng-> [Lỗi: cần ít nhất 1]
                                              | Sai
                                      [Trả về result]
```