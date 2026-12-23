# PHÂN TÍCH VÀ THIẾT KẾ: BỘ LỌC SẮP XẾP TIKI

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem sản phẩm | Không có | Hiển thị danh sách sản phẩm theo thứ tự đăng bán | Không có |
| Đọc chuỗi tiêu chí | Chuỗi `str` | Trả về danh sách tiêu chí đã chuẩn hóa theo thứ tự ưu tiên | `Tiêu chí không hợp lệ`, `Tiêu chí bị lặp`, `Tiêu chí mâu thuẫn`, `Cần ít nhất một tiêu chí` |
| Sắp xếp sản phẩm | Danh sách sản phẩm và danh sách tiêu chí | Trả về danh sách mới đã sắp xếp, không thay đổi danh sách gốc | Không có |
| Đăng bán sản phẩm | Tên, giá, đánh giá, số đã bán | Thêm sản phẩm mới và trả về mã TK tiếp theo | Tên trống, giá không hợp lệ, đánh giá không hợp lệ, số đã bán không hợp lệ |
| Thoát | Lựa chọn 4 | Kết thúc chương trình | Không có |

### Quy tắc kiểm tra dữ liệu

- Tên sản phẩm: Không được để trống.
- Giá: Số nguyên từ 1 đến 100000 (nghìn đồng).
- Đánh giá: Có dạng X.Y, từ 1.0 đến 5.0.
- Số đã bán: Số nguyên không âm.
- Mã sản phẩm: Tự động tăng theo thứ tự TK01, TK02, TK03,...

### Các tiêu chí được hỗ trợ

| Tiêu chí | Cột dữ liệu | Thứ tự |
|---|---|---|
| giá tăng | Giá (index 2) | Tăng dần |
| giá giảm | Giá (index 2) | Giảm dần |
| đánh giá giảm | Đánh giá (index 3) | Giảm dần |
| đã bán giảm | Số đã bán (index 4) | Giảm dần |
| tên tăng | Tên (index 1) | Tăng dần |

## 2. Luồng chương trình

Chương trình được chia thành hai tệp chính:

- `bo_loc.py`: Chứa dữ liệu mẫu và các hàm xử lý nghiệp vụ.
- `main.py`: Hiển thị menu, nhận dữ liệu từ người dùng và gọi các hàm trong `bo_loc.py`.

### Luồng hoạt động

1. Khởi tạo danh sách sản phẩm bằng `make_products()`.
2. Hiển thị menu chính.
3. Người dùng chọn chức năng:
   - Chọn 1: Hiển thị danh sách sản phẩm.
   - Chọn 2: Nhập tiêu chí, gọi `parse_criteria()` để kiểm tra và chuẩn hóa, sau đó gọi `sort_products()` để sắp xếp.
   - Chọn 3: Nhập thông tin sản phẩm, gọi `add_product()` để kiểm tra và thêm sản phẩm.
   - Chọn 4: Thoát chương trình.
4. Nếu dữ liệu không hợp lệ, sử dụng `try/except` để bắt lỗi `ValueError` và hiển thị thông báo.
5. Nếu lựa chọn không hợp lệ, thông báo và tiếp tục hiển thị menu.

## 3. Xếp nhiều lượt và tính ổn định: Chạy tay

### Ý tưởng

Sử dụng hàm `sorted()` của Python để sắp xếp nhiều lượt.

- Tiêu chí phụ được sắp xếp trước.
- Tiêu chí chính được sắp xếp sau.
- Vì `sorted()` có tính ổn định (stable sort), những phần tử có giá trị bằng nhau ở tiêu chí đang xét sẽ giữ nguyên thứ tự tương đối trước đó.

Do đó, khi sắp xếp xong tiêu chí chính, thứ tự của các tiêu chí phụ vẫn được bảo toàn.

### Ví dụ chạy tay

Danh sách ban đầu:

| Mã | Tên | Giá | Đánh giá |
|---|---|---:|---:|
| TK01 | Tai nghe Sony | 890 | 4.8 |
| TK02 | Sạc dự phòng Anker | 590 | 4.8 |
| TK03 | Bình giữ nhiệt Lock&Lock | 350 | 4.6 |
| TK04 | Chuột Logitech | 590 | 4.7 |
| TK05 | Bàn phím Akko | 1290 | 4.8 |
| TK06 | Đèn bàn Xiaomi | 350 | 4.6 |

Yêu cầu sắp xếp: `giá tăng, đánh giá giảm`.

**Bước 1: Sắp xếp tiêu chí phụ – đánh giá giảm.**

Thứ tự mã sau khi sắp xếp:

`TK01 → TK02 → TK05 → TK04 → TK03 → TK06`

**Bước 2: Sắp xếp tiêu chí chính – giá tăng.**

Thứ tự mã sau khi sắp xếp:

`TK03 → TK06 → TK02 → TK04 → TK01 → TK05`

**Giải thích:**

- TK03 và TK06 cùng giá 350 nên giữ thứ tự TK03 trước TK06.
- TK02 và TK04 cùng giá 590 nên giữ thứ tự theo kết quả bước 1.
- TK01 và TK05 cùng đánh giá 4.8 nhưng giá khác nhau nên được xét theo giá tăng.

Kết quả cuối cùng đảm bảo tiêu chí chính là giá tăng và tiêu chí phụ là đánh giá giảm.

## 4. So với khóa tuple; Big-O

### So sánh hai phương pháp

| Nội dung | Sắp xếp nhiều lượt | Sắp xếp bằng khóa tuple |
|---|---|---|
| Cách làm | Gọi `sorted()` nhiều lần | Gọi `sorted()` một lần với tuple |
| Thứ tự ưu tiên | Đảo tiêu chí rồi sắp xếp | Đưa tiêu chí chính lên đầu tuple |
| Tính ổn định | Có, nhờ stable sort | Có, nhờ stable sort |
| Độ dễ hiểu | Dễ theo dõi từng tiêu chí | Cần xử lý chiều tăng/giảm trong tuple |
| Số lượt sắp xếp | Bằng số tiêu chí | Một lượt |

### Độ phức tạp

Gọi:
- n là số lượng sản phẩm.
- k là số lượng tiêu chí sắp xếp.

Với mỗi lần gọi `sorted()`, độ phức tạp trung bình và trường hợp xấu là O(n log n).

Vì thực hiện k lượt sắp xếp nên:

- Thời gian: O(k × n log n).
- Bộ nhớ phụ: O(n) cho danh sách kết quả của mỗi lượt.

Với khóa tuple:

- Thời gian: O(n log n × k) trong trường hợp so sánh tuple phải xét nhiều thành phần; thường gọi `sorted()` một lần.
- Bộ nhớ phụ: O(n).

### Kết luận

Bài tập sử dụng phương pháp sắp xếp nhiều lượt vì dễ hiểu, dễ mở rộng và thể hiện rõ tính ổn định của `sorted()`.

## 5. Lưu đồ đọc chuỗi tiêu chí

```mermaid
flowchart TD
    A([Bắt đầu]) --> B[Nhận chuỗi tiêu chí]
    B --> C[Tách chuỗi theo dấu phẩy]
    C --> D[Chuẩn hóa: strip, lower, split]
    D --> E{Phần tử rỗng?}
    E -- Có --> F{Còn phần tử?}
    E -- Không --> G{Có trong ALLOWED?}
    G -- Không --> H[ValueError: Tiêu chí không hợp lệ]
    G -- Có --> I{Đã xuất hiện trong criteria?}
    I -- Có --> J[ValueError: Tiêu chí bị lặp]
    I -- Không --> K{Cùng trường nhưng khác chiều?}
    K -- Có --> L[ValueError: Tiêu chí mâu thuẫn]
    K -- Không --> M[Thêm tiêu chí vào criteria]
    M --> F
    F -- Có --> D
    F -- Không --> N{criteria rỗng?}
    N -- Có --> O[ValueError: Cần ít nhất một tiêu chí]
    N -- Không --> P[Trả về criteria]
    P --> Q([Kết thúc])
```

### Kết luận chung

Chương trình sử dụng danh sách để quản lý sản phẩm, kết hợp `parse_criteria()` để kiểm tra tiêu chí và `sort_products()` để sắp xếp nhiều lượt bằng `sorted()`.

Cách làm đảm bảo:
- Kiểm tra dữ liệu đầu vào rõ ràng.
- Hỗ trợ sắp xếp nhiều tiêu chí theo đúng thứ tự ưu tiên.
- Giữ nguyên danh sách sản phẩm ban đầu.
- Bảo toàn thứ tự tương đối của các sản phẩm có giá trị bằng nhau nhờ tính ổn định của `sorted()`.