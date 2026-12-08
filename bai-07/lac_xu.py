"""Nghiệp vụ lọc người chơi minigame "Lắc xu" của Shopee.

Mỗi lượt tham gia ghi mã người dùng là số nguyên từ 0 đến MAX_ID (người dùng có thể lắc nhiều lần).
Danh sách lượt tham gia là list số nguyên theo thứ tự thời gian. Không dùng dict, set.
"""
import timeit

MAX_ID = 999999
SAMPLE = [100245, 532001, 100245, 777777, 532001, 100245, 3, 888120]


def make_turns():
    """Có sẵn. Trả về bản sao các lượt mẫu."""
    return SAMPLE[:]


def make_big_turns(n):
    """Có sẵn. n lượt giả lập, khoảng một nửa là người chơi lặp lại."""
    return [(k * 7919) % (n // 2 + 1) * 37 % (MAX_ID + 1) for k in range(n)]


def add_turn(turns, text):
    """Ghi một lượt; mã là số nguyên 0..MAX_ID (gõ đủ 6 chữ số hoặc ít hơn),
    sai báo ValueError("Mã người dùng phải là số từ 0 đến 999999").
    """
    raw_text = text.strip() if isinstance(text, str) else str(text)
    
    if not raw_text.isdigit():
        raise ValueError("Mã người dùng phải là số từ 0 đến 999999")
        
    user_id = int(raw_text)
    if not (0 <= user_id <= MAX_ID):
        raise ValueError("Mã người dùng phải là số từ 0 đến 999999")
        
    turns.append(user_id)
    return user_id


def unique_v1(turns):
    """Giải pháp 1: Duyệt tuyến tính, kiểm tra phần tử đã có trong kết quả chưa.
    Không dùng dict, set; không làm đổi turns.
    """
    result = []
    for user_id in turns:
        if user_id not in result:
            result.append(user_id)
    return result


def unique_v2(turns):
    """Giải pháp 2: Sử dụng mảng Đánh dấu (Direct Addressing / Boolean array / Direct Indexing).
    Do mã người dùng 0..999999, dùng mảng bool kích thước (MAX_ID + 1) để đánh dấu xuất hiện O(1).
    Xử lý 300.000 lượt trong < 1s, đạt O(N). Không dùng dict, set.
    """
    seen = [False] * (MAX_ID + 1)
    result = []
    for user_id in turns:
        if not seen[user_id]:
            seen[user_id] = True
            result.append(user_id)
    return result


def count_turns(turns, user):
    """Số lượt của một mã."""
    count = 0
    for uid in turns:
        if uid == user:
            count += 1
    return count


def benchmark(sizes, number=1):
    """Với từng n trong sizes, trên make_big_turns(n): đo bằng timeit một lần mỗi giải pháp (ms).
    Trả về list bộ (n, ms 1, ms 2).
    """
    results = []
    for n in sizes:
        big_turns = make_big_turns(n)
        
        t1 = timeit.timeit(lambda: unique_v1(big_turns), number=number) * 1000 / number
        t2 = timeit.timeit(lambda: unique_v2(big_turns), number=number) * 1000 / number
        
        results.append((n, t1, t2))
    return results