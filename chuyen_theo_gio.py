"""Be Peak Hours: hàm nghiệp vụ (không input(), không print())."""
import re


def make_trips():
    """Có sẵn: số chuyến của giờ 0 đến giờ 23."""
    return [40, 25, 15, 10, 20, 60, 180, 420, 510, 300, 220, 260,
            340, 280, 210, 230, 310, 480, 510, 420, 300, 210, 130, 70]


def check_window(text, n):
    """Có sẵn: True nếu text là số nguyên từ 1 đến n."""
    text = str(text).strip()
    return re.fullmatch(r"\d+", text) is not None and 1 <= int(text) <= n


def parse_window(text, n):
    """Đổi text thành k; sai thì ném ValueError."""
    if not check_window(text, n):
        raise ValueError(f"Số giờ phải là số nguyên từ 1 đến {n}")
    return int(str(text).strip())


def is_valid_k(trips, k):
    """k là số nguyên (không phải bool) và 1 <= k <= len(trips)."""
    return isinstance(k, int) and not isinstance(k, bool) and 1 <= k <= len(trips)


def window_sums(trips, k):
    """Tổng của mọi khung k giờ liên tiếp, từ trái sang. k không hợp lệ (hoặc k > n) thì []."""
    if not is_valid_k(trips, k):
        return []
    total = sum(trips[:k])                       # tổng khung đầu, tính một lần
    sums = [total]
    for i in range(k, len(trips)):
        total += trips[i] - trips[i - k]         # thêm giờ mới i, bỏ giờ vừa ra khỏi khung (i - k)
        sums.append(total)
    return sums


def busiest(trips, k):
    """(giờ bắt đầu, tổng) của khung đông nhất; bằng nhau lấy khung SỚM nhất. k sai thì None."""
    sums = window_sums(trips, k)
    if not sums:
        return None
    best = 0
    for start in range(1, len(sums)):
        if sums[start] > sums[best]:             # chỉ đổi khi LỚN HƠN hẳn, nên bằng nhau giữ khung sớm
            best = start
    return best, sums[best]


def quietest(trips, k):
    """(giờ bắt đầu, tổng) của khung vắng nhất; bằng nhau lấy khung sớm nhất. k sai thì None."""
    sums = window_sums(trips, k)
    if not sums:
        return None
    best = 0
    for start in range(1, len(sums)):
        if sums[start] < sums[best]:
            best = start
    return best, sums[best]


def moving_average(trips, k):
    """Trung bình mỗi khung k giờ. k sai thì []."""
    return [total / k for total in window_sums(trips, k)]


def format_window(start, k):
    """'17h-19h'."""
    return f"{start}h-{start + k - 1}h"
