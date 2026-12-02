# Phân tích và thiết kế: bảng xếp hạng Liên Quân

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Menu chính | choice (str: 1 đến 5) | Chạy chức năng 1-4 hoặc thoát | Bẫy 5: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. |
| 1. Xem top k | k_text (str, số nguyên dương) | In k dòng: <hạng>. <tên> - <điểm> điểm | Bẫy 1: bằng điểm thì người đăng ký trước xếp trước.<br>Bẫy 2: k > n hoặc rỗng vẫn chạy bình thường.<br>Bẫy 5: Lỗi: Số người phải là số nguyên dương |
| 2. Cập nhật điểm | name (str), delta_text (str: -100..100) | <tên> có <điểm> điểm, hạng <h>/<n>. | Bẫy 4: trừ quá điểm hiện có thì điểm về 0.<br>Bẫy 5: Lỗi: Không có người chơi <tên> / Lỗi: Điểm trận phải là số nguyên từ -100 đến 100 |
| 3. Tra cứu hạng | name (str, không phân biệt hoa thường) | Hạng của <tên>: <h>/<n> (<điểm> điểm). | Bẫy 5: Không có người chơi <tên> |
| 4. Đo so sánh | Không có | Bảng n \| bản cũ (ms) \| bản mới (ms) cho n = 500, 1000, 2000 | Không có |
| 5. Thoát | Chọn 5 | Đã khóa bảng xếp hạng. GG! | Không có |

Luồng chương trình: Khởi tạo players = make_players() -> lặp vô hạn gọi show_menu(), đọc lựa chọn 1-5 -> gọi chức năng tương ứng (bắt ValueError ở chức năng 2 để không dừng chương trình) -> thoát khi chọn 5.

## 2. Phân tích bản cũ

| Hàm | Việc làm | Số bước theo n | Big-O |
|---|---|---|---|
| top_slow | Sao chép danh sách, lặp tối đa k lần; mỗi lần quét phần còn lại tìm max rồi pop | Với k = n: tổng bước quét n + (n-1) + ... + 1 = n(n+1)/2 | O(n * k), với k = n là O(n^2) |
| rank_slow | Gọi top_slow(players, n) dựng lại toàn bộ bảng xếp hạng rồi duyệt tìm tên | n(n+1)/2 + n | O(n^2) |

Vì sao tra hạng một người lại tốn như dựng cả bảng: rank_slow gọi top_slow(players, len(players)) để sắp xếp lại toàn bộ n người chơi rồi mới tìm vị trí của 1 người, trong khi chỉ cần biết điểm và vị trí gốc của người đó là đếm được hạng ngay.

## 3. Thiết kế bản mới; bằng điểm

- top_fast(players, k): Trả về [] nếu k <= 0; ngược lại dùng sorted(players, key=lambda p: p[1], reverse=True)[:k]. Do thuật toán sorted (Timsort) của Python có tính ổn định, những người bằng điểm nhau vẫn giữ nguyên thứ tự đăng ký ban đầu trong players, khớp hoàn toàn với top_slow và không làm đổi danh sách gốc.
- rank_fast(players, name):
  1. Duyệt players một lượt để tìm vị trí target_idx và điểm target_score của name (không thấy thì trả về None).
  2. Duyệt players thêm một lượt với rank = 1; gặp người chơi i có điểm > target_score hoặc (bằng target_score và i < target_idx) thì tăng rank lên 1.
  Cách này không gọi bản cũ, không sắp xếp, xử lý đúng khi bằng điểm và chỉ duyệt tuyến tính.

## 4. Big-O và số đo

- top_fast: O(n log n) (so với O(n^2) của top_slow khi k lớn).
- rank_fast: O(n) thời gian, O(1) bộ nhớ phụ (so với O(n^2) của rank_slow).

Phiên bản Python, máy đo: Python 3.15.2, Windows (Intel64).

| n | Bản cũ (ms) | Bản mới (ms) |
|---|---|---|
| 500 | 4.3 | 0.03 |
| 1.000 | 15.6 (x3.7) | 0.06 (x1.7) |
| 2.000 | 57.8 (x3.7) | 0.14 (x2.5) |

## Nghiên cứu mở rộng

| Dữ liệu 200.000 số | Thời gian sorted (ms) |
|---|---|
| Ngẫu nhiên | 29.96 |
| Đã xếp | 1.87 |
| Xếp ngược | 1.82 |
| Đã xếp, đảo 1% | 6.48 |

Tính ổn định và Timsort:
- Tính ổn định là tính chất giữ nguyên thứ tự trước-sau ban đầu của các phần tử có khóa bằng nhau sau khi sắp xếp. top_fast cần tính ổn định vì khi hai người chơi bằng điểm, người đăng ký trước phải xếp hạng trên. Ví dụ chạy từ nghien_cuu.py với [["ShadowFox", 2350], ["Bông", 1980], ["KiraVN", 2350], ["Zed99", 1980]]: kết quả sorted theo điểm giảm dần vẫn giữ ShadowFox trước KiraVN và Bông trước Zed99.
- Timsort rất nhanh trên dữ liệu gần như đã xếp vì thuật toán kết hợp Merge Sort và Insertion Sort, quét phát hiện sẵn các đoạn đã tăng/giảm liên tiếp gọi là run. Trên dữ liệu đã xếp hoặc xếp ngược, toàn bộ mảng chỉ có 1 run nên gần như chỉ duyệt 1 lượt O(n) (~1.8 ms). Trên dữ liệu đảo 1% vị trí, mảng gồm ít run dài nên chỉ cần chèn và trộn vài đoạn nhỏ (~6.48 ms), nhanh hơn nhiều so với dữ liệu ngẫu nhiên hoàn toàn (~29.96 ms).

Nguồn đã đọc:

1. Python Software Foundation - Sorting Techniques (https://docs.python.org/3/howto/sorting.html)
2. Tim Peters - CPython listsort.txt (https://github.com/python/cpython/blob/main/Objects/listsort.txt)
