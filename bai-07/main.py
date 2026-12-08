"""Chương trình menu dòng lệnh minigame Shopee. Chạy: python main.py"""
from lac_xu import make_turns, add_turn, unique_v1, unique_v2, count_turns, benchmark, MAX_ID

SIZES = (2000, 4000, 8000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== SHOPEE - MINIGAME LẮC XU =====")
    print("1. Ghi lượt tham gia")
    print("2. Danh sách người chơi")
    print("3. Số lượt của một người")
    print("4. Đo so sánh hai giải pháp")
    print("5. Thoát")


def format_user_id(uid):
    """Định dạng mã người dùng thành chuỗi đủ 6 chữ số (ví dụ: 3 -> 000003)."""
    return f"{uid:06d}"


def handle_feature_1(turns):
    try:
        raw_val = input("Mã người dùng: ")
        uid = add_turn(turns, raw_val)
        print(f"Đã ghi lượt của {format_user_id(uid)}. Tổng {len(turns)} lượt.")
    except ValueError as err:
        print(f"Lỗi: {err}")


def handle_feature_2(turns):
    sub_choice = input("1. Giải pháp 1  2. Giải pháp 2\nChọn giải pháp: ").strip()
    if sub_choice == "1":
        players = unique_v1(turns)
    elif sub_choice == "2":
        players = unique_v2(turns)
    else:
        print("Lựa chọn không hợp lệ.")
        return

    top_10 = players[:10]
    formatted_ids = [format_user_id(uid) for uid in top_10]
    print(f"{len(players)} người chơi: {', '.join(formatted_ids)}")


def handle_feature_3(turns):
    try:
        raw_val = input("Mã người dùng: ").strip()
        if not raw_val.isdigit():
            raise ValueError("Mã người dùng phải là số từ 0 đến 999999")
        uid = int(raw_val)
        if not (0 <= uid <= MAX_ID):
            raise ValueError("Mã người dùng phải là số từ 0 đến 999999")
            
        cnt = count_turns(turns, uid)
        print(f"{format_user_id(uid)} đã lắc {cnt} lượt.")
    except ValueError as err:
        print(f"Lỗi: {err}")


def handle_feature_4():
    rows = benchmark(SIZES)
    print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
    for n, ms1, ms2 in rows:
        print(f"{n} | {ms1:.1f} | {ms2:.1f}")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    turns = make_turns()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        
        if choice == "1":
            handle_feature_1(turns)
        elif choice == "2":
            handle_feature_2(turns)
        elif choice == "3":
            handle_feature_3(turns)
        elif choice == "4":
            handle_feature_4()
        elif choice == "5":
            print("Đã khóa minigame. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()