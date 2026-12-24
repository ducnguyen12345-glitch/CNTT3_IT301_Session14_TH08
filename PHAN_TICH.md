# PHÂN TÍCH VÀ THIẾT KẾ: TỒN KHO COOLMATE

## 1. Input / Output

| Chức năng | Input | Output | Trường hợp lỗi |
|---|---|---|---|
| Tra tồn | SKU (`str`) | Số lượng tồn | `Không có mã <SKU>` |
| Nhập kho | Dòng `SKU xSỐ` | Số lượng tồn mới | `Dòng hàng sai dạng: <dòng>` |
| Xuất kho | Dòng `SKU xSỐ` | Số lượng tồn còn lại | Sai định dạng, không có mã hoặc không đủ hàng |
| Chọn giải pháp | 1 hoặc 2 | Chuyển StockV1/StockV2, giữ nguyên dữ liệu | `Lựa chọn không hợp lệ.` |
| Đo hiệu năng | n = 2000, 4000, 8000 | Bảng thời gian hai giải pháp | Không có |
| Thoát | Lựa chọn 6 | Kết thúc chương trình | Không có |

**Quy tắc dữ liệu:**
- SKU dài 3–15 ký tự, chỉ gồm chữ, số và dấu `-`.
- Không phân biệt chữ hoa, chữ thường.
- Số lượng từ 1 đến 10.000.
- SKU có tồn bằng 0 vẫn được lưu và tra cứu.

## 2. Luồng chương trình

1. Tạo kho mẫu bằng `make_store()`, mặc định dùng StockV1.
2. Hiển thị menu và nhận lựa chọn.
3. Thực hiện tra tồn, nhập kho, xuất kho, đổi giải pháp hoặc đo hiệu năng.
4. Nếu có lỗi, in thông báo và quay lại menu.
5. Chọn 6 thì in số mã đang có và thoát.

## 3. Số đo trên máy của bạn

| n | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---:|---:|---:|
| 2000 | 123,05| 7,54 |
| 4000 | 458,51 | 14,00 |
| 8000 | 1.998,85 | 29,29 |
StockV1 có thời gian chạy tăng nhanh khi số lượng SKU tăng do phải duyệt danh sách để tìm mã hàng.
StockV2 có thời gian chạy thấp hơn nhờ sử dụng Hash Table. Với 8.000 SKU, StockV2 chỉ mất 29,29 ms, trong khi StockV1 mất 1.998,85 ms.
StockV2 phù hợp hơn khi quản lý số lượng mã hàng lớn.

## 4. Giải pháp 1 – StockV1 (List)

**Ý tưởng:** Dùng list lưu các cặp `[SKU, số lượng]`. Mỗi thao tác tìm SKU bằng cách duyệt danh sách.

**Dữ liệu kho mẫu:**

```text
[
    ["AT-BASIC-M", 120],
    ["AT-BASIC-L", 80],
    ["QJ-SHORT-M", 45],
    ["TAT-COTTON", 300],
    ["AK-GIO-XL", 12],
    ["QL-JOG-L", 0]
]
```

**Mã giả:**

```text
Tìm SKU bằng cách duyệt list:
    Nếu tìm thấy:
        Nhập: cộng số lượng
        Xuất: kiểm tra đủ hàng rồi trừ
        Tra: trả về số lượng
    Nếu không tìm thấy:
        Nhập: thêm cặp mới
        Xuất hoặc tra: báo lỗi
```

- Số cặp phải duyệt: tối đa n cặp mỗi thao tác.
- Thời gian tra, nhập, xuất: O(n).
- Bộ nhớ: O(n).

## 5. Giải pháp 2 – StockV2 (Hash Table Chaining)

**Ý tưởng:** Tự cài bảng băm gồm 8 bucket. Dùng hàm băm để xác định vị trí lưu SKU. Các SKU trùng chỉ số được lưu chung trong một bucket (Chaining).

**Hàm băm:**

```text
total = 0
Với mỗi ký tự:
    total = total * 31 + ord(ký tự)
index = total % capacity
```

**Dữ liệu kho mẫu với capacity = 8:**

```text
Bucket 0: [QJ-SHORT-M, 45]
Bucket 1: [TAT-COTTON, 300]
Bucket 2: []
Bucket 3: [AT-BASIC-L, 80]
Bucket 4: [AT-BASIC-M, 120]
Bucket 5: []
Bucket 6: []
Bucket 7: [AK-GIO-XL, 12] -> [QL-JOG-L, 0]
```

**Mã giả:**

```text
Tính bucket từ SKU
Duyệt các cặp trong bucket:
    Nếu tìm thấy:
        Nhập: cộng số lượng
        Xuất: kiểm tra đủ hàng rồi trừ
        Tra: trả về số lượng

Nếu chưa tìm thấy:
    Nhập: thêm cặp mới
    Xuất hoặc tra: báo lỗi

Nếu hệ số tải > 0,75:
    Gấp đôi capacity
    Phân bố lại các SKU
```

- Số cặp phải duyệt: trung bình khoảng n/capacity cặp trong mỗi bucket nếu phân bố đều.
- Thời gian trung bình: O(1) cho tra, nhập, xuất; xấu nhất O(n).
- Bộ nhớ: O(n).

## 6. So sánh 5 tiêu chí và lựa chọn

| Tiêu chí | StockV1 | StockV2 |
|---|---|---|
| Thời gian tra cứu | O(n) | O(1) trung bình |
| Thời gian nhập, xuất | O(n) | O(1) trung bình |
| Bộ nhớ | O(n) | O(n) |
| Độ phức tạp cài đặt | Đơn giản | Phức tạp hơn do xử lý va chạm và mở rộng |
| Khả năng mở rộng | Chậm khi nhiều SKU | Tốt khi nhiều SKU |

**Giải pháp lựa chọn:** Chọn StockV2 vì kho có nhiều mã SKU và thường xuyên tra cứu, nhập, xuất. Bảng băm giúp giảm thời gian tìm kiếm và tự mở rộng khi hệ số tải vượt 0,75.

**Nếu được dùng dict:** Tôi chọn `dict` vì có sẵn cơ chế bảng băm, tra cứu và cập nhật trung bình O(1). Tuy nhiên, bài yêu cầu tự cài đặt Chaining nên không sử dụng `dict` và `set`.