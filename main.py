"""Be Peak Hours CLI."""
from chuyen_theo_gio import (make_trips, parse_window, busiest, quietest,
                             moving_average, format_window)


def read_line(prompt):
    try:
        return input(prompt).strip()
    except EOFError:
        return None


def show_menu():
    print("===== BE - KHUNG GIỜ ĐÔNG CHUYẾN =====")
    print("1. Xem số chuyến từng giờ")
    print("2. Khung giờ đông nhất")
    print("3. Khung giờ vắng nhất")
    print("4. Trung bình trượt")
    print("5. Thoát")


def ask_window(trips):
    """Hỏi k; trả k hoặc None (đã in lỗi)."""
    text = read_line("Số giờ của khung: ")
    try:
        return parse_window(text or "", len(trips))
    except ValueError as error:
        print(f"Lỗi: {error}")
        return None


def view_hours(trips):
    for hour, count in enumerate(trips):
        print(f"{hour}h: {count} chuyến")
    print(f"Có {len(trips)} giờ")


def show_extreme(trips, label, finder):
    k = ask_window(trips)
    if k is None:
        return
    start, total = finder(trips, k)
    print(f"{label}: {format_window(start, k)}, {total} chuyến")


def show_average(trips):
    k = ask_window(trips)
    if k is None:
        return
    values = moving_average(trips, k)
    print(f"Trung bình trượt {k} giờ ({len(values)} khung): " + " ".join(f"{v:.1f}" for v in values))


def main():
    trips = make_trips()
    while True:
        show_menu()
        choice = read_line("Chọn chức năng (1-5): ")
        match choice:
            case "1":
                view_hours(trips)
            case "2":
                show_extreme(trips, "Đông nhất", busiest)
            case "3":
                show_extreme(trips, "Vắng nhất", quietest)
            case "4":
                show_average(trips)
            case "5" | None:
                print("Tạm biệt!")
                break
            case _:
                print("Lỗi: Chức năng phải từ 1 đến 5")
        print()


if __name__ == "__main__":
    main()
