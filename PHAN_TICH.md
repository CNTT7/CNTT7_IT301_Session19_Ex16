# Phân tích và thiết kế: gán đơn cho bưu cục gần nhất

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `nearest(posts, km)` | `posts`: list tuple `(float, str)` tăng dần theo km; `km`: số | `(tên: str, khoảng cách: số)` | List rỗng trả `None`; ở ngoài hai đầu chỉ dùng ứng viên duy nhất; km đúng bưu cục cho khoảng cách 0; cách đều chọn km nhỏ hơn. |
| `within(posts, km, radius)` | Như trên, thêm `radius`: số | List tên trong đoạn đóng `[km-radius, km+radius]` | Bán kính âm trả chuỗi `Bán kính không hợp lệ: <radius>`; bán kính 0 chỉ lấy km trùng; list rỗng trả `[]`. |
| `assign(posts, orders)` | `orders`: list `(mã: str, km: số)` | List chuỗi, mỗi đơn một dòng | km âm in `km không hợp lệ: <km>`; danh sách bưu cục rỗng in `Chưa có bưu cục`; không thay đổi `posts`. |

## 2. Vì sao chỉ cần hai ứng viên

Gọi `i = bisect_left(kms, km)`. Với mọi bưu cục nằm bên trái `i`, bưu cục gần `km` nhất trong nhóm đó là phần tử sát nhất `posts[i-1]`; các bưu cục xa hơn bên trái không thể thắng nó. Tương tự, trong nhóm bên phải, chỉ `posts[i]` có thể gần nhất. Vì vậy chỉ cần so tối đa hai phần tử, không duyệt toàn bộ mạng lưới.

| Đơn (km) | Vị trí chèn i | posts[i − 1] | posts[i] | Kết quả |
|---|---|---|---|---|
| GH301, 5 | 0 | — | Thủ Đức (12) | Thủ Đức, 7 km |
| GH302, 29.5 | 2 | Dĩ An (27.5) | Biên Hòa (31.5) | Dĩ An, 2 km (cách đều chọn km nhỏ hơn) |
| GH303, 31.5 | 2 | Dĩ An (27.5) | Biên Hòa (31.5) | Biên Hòa, 0 km |
| GH304, 70 | 4 | Trảng Bom (60) | Dầu Giây (95) | Trảng Bom, 10 km |
| GH305, 140 | 5 | Dầu Giây (95) | — | Dầu Giây, 45 km |
| GH306, -3 | 0* | — | Thủ Đức (12) | Không tra; `assign` báo km không hợp lệ |

`*` Nếu gọi `nearest` trực tiếp thì vị trí chèn là 0; `assign` chủ động từ chối km âm trước khi gọi.

## 3. Giải thuật nearest và lưu đồ

1. Nếu `posts` rỗng, trả `None`.
2. Tạo `kms` theo đúng thứ tự của `posts` và tìm `i = bisect_left(kms, km)`.
3. Chỉ thêm `posts[i-1]` khi `i > 0`, và chỉ thêm `posts[i]` khi `i < len(posts)`. Hai điều kiện này chặn truy cập sai chỉ số; đặc biệt không đọc `posts[-1]` khi `i == 0`.
4. Khởi tạo ứng viên tốt nhất bằng ứng viên đầu tiên rồi tính khoảng cách cho ứng viên còn lại (nếu có). Chỉ thay ứng viên khi khoảng cách mới **nhỏ hơn nghiêm ngặt** (`if distance < best_distance`); do ứng viên trái đứng trước, điều kiện này giữ bưu cục có km nhỏ hơn khi cách đều.
5. Trả `(tên, khoảng cách)`.

Lưu đồ dạng chữ: `Bắt đầu → posts rỗng? —có→ None; —không→ tạo kms, bisect_left → thêm ứng viên trái/phải theo biên → so khoảng cách (hòa thì giữ trái) → trả kết quả → Kết thúc`.

## 4. Hai biên của within

Đặt `low = km-radius`, `high = km+radius`. Dùng `bisect_left(kms, low)` để bắt đầu ở phần tử đầu tiên có km **>= low**; dùng `bisect_right(kms, high)` để dừng sau phần tử cuối có km **<= high**. Cặp quy ước này bao gồm cả hai biên. Cắt lát `posts[start:end]` giữ nguyên thứ tự km.

## 5. Bộ dữ liệu thử

| Đầu vào | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| `nearest(POSTS, 5)` (trước bưu cục đầu) | `('Thủ Đức', 7.0)` | `('Thủ Đức', 7.0)` |
| `nearest(POSTS, 29.5)` (cách đều) | `('Dĩ An', 2.0)` | `('Dĩ An', 2.0)` |
| `within(POSTS, 30, 2.5)` (cả hai biên) | `['Dĩ An', 'Biên Hòa']` | `['Dĩ An', 'Biên Hòa']` |
| `within(POSTS, 30, -1)` | `'Bán kính không hợp lệ: -1'` | `'Bán kính không hợp lệ: -1'` |
| `assign(POSTS, [('X', -3.0)])` | `['X -> km không hợp lệ: -3.0']` | `['X -> km không hợp lệ: -3.0']` |
| `assign([], [('X', 10.0)])` | `['X -> Chưa có bưu cục']` | `['X -> Chưa có bưu cục']` |
| 20.000 bưu cục, 300 lần nearest | Mỗi lần tìm bằng bisect, hoàn tất dưới 2 giây | Xác nhận bằng `pytest -q` |

## 6. Độ phức tạp

Với `n` bưu cục, mỗi `nearest` dựng list km trong `O(n)`, bisect trong `O(log n)` và so tối đa hai ứng viên trong `O(1)`; tổng thời gian mỗi lần gọi là `O(n)` và bộ nhớ phụ `O(n)` do bước dựng list. Vì thế `m` lần `assign` hiện tại tốn `O(mn)` thời gian và mỗi lần tạo một list km tạm `O(n)`. `within` cũng tốn `O(n + log n + k)` (k là số điểm kết quả) do dựng `kms`; bất kể số phần tử được trả, riêng việc lấy km đã là tuyến tính. Để gán hàng trăm nghìn đơn, nên tạo cấu trúc bất biến chứa `posts` cùng list `kms` một lần, rồi tái sử dụng trong mọi truy vấn: tiền xử lý `O(n)`, mỗi nearest `O(log n)`, tổng `O(n + m log n)`.
