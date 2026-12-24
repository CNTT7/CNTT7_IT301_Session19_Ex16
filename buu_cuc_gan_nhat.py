"""Gán đơn cho bưu cục gần nhất dọc quốc lộ (GHN): vị trí chèn rồi so hai bưu cục hai bên."""
from bisect import bisect_left, bisect_right
import sys


def nearest(posts, km):
    """(tên, khoảng cách km) của bưu cục gần km nhất; cách đều thì chọn bưu cục km nhỏ hơn; list rỗng trả None."""
    if not posts:
        return None

    kms = [post[0] for post in posts]
    index = bisect_left(kms, km)
    candidates = []
    if index > 0:
        candidates.append(posts[index - 1])
    if index < len(posts):
        candidates.append(posts[index])

    # Chỉ so hai bưu cục kề vị trí chèn; khi cách đều, ứng viên km nhỏ hơn đứng trước.
    best_post = candidates[0]
    best_distance = abs(best_post[0] - km)
    for post in candidates[1:]:
        distance = abs(post[0] - km)
        if distance < best_distance:
            best_post = post
            best_distance = distance
    return best_post[1], best_distance


def within(posts, km, radius):
    """List tên bưu cục trong đoạn [km - radius, km + radius], theo km tăng dần; bán kính âm trả thông báo."""
    if radius < 0:
        return "Bán kính không hợp lệ: {}".format(radius)

    kms = [post[0] for post in posts]
    start = bisect_left(kms, km - radius)
    end = bisect_right(kms, km + radius)
    return [post[1] for post in posts[start:end]]


def assign(posts, orders):
    """Dòng gán cho từng đơn (mã, km): "<mã> -> <bưu cục> (<d> km)"; dữ liệu sai in lý do."""
    lines = []
    for order_id, km in orders:
        if km < 0:
            lines.append("{} -> km không hợp lệ: {}".format(order_id, km))
            continue

        result = nearest(posts, km)
        if result is None:
            lines.append("{} -> Chưa có bưu cục".format(order_id))
            continue

        name, distance = result
        lines.append("{} -> {} ({} km)".format(order_id, name, format(distance, "g")))
    return lines


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    posts = [(12.0, "Thủ Đức"), (27.5, "Dĩ An"), (31.5, "Biên Hòa"), (60.0, "Trảng Bom"), (95.0, "Dầu Giây")]
    orders = [("GH301", 5.0), ("GH302", 29.5), ("GH303", 31.5), ("GH304", 70.0), ("GH305", 140.0), ("GH306", -3.0)]
    for line in assign(posts, orders):
        print(line)
    print(within(posts, 30.0, 4.0))
    print(within(posts, 30.0, 1.5))
    print(within(posts, 30.0, -1))
    print(assign([], [("GH307", 10.0)]))
