"""Chương trình menu dòng lệnh quầy check-in Vietjet. Chạy: python main.py"""
from check_in import (make_passengers, format_passenger, normalize_code, parse_count, first_k, last_k,
                      find_linear, find_early_stop, check_in, baggage_stats, BAGGAGE_LIMIT)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VIETJET VJ123 - QUẦY CHECK-IN =====")
    print("1. Xem danh sách hành khách")
    print("2. Check-in hành khách")
    print("3. Tra cứu mã đặt chỗ")
    print("4. Thống kê hành lý")
    print("5. Thoát")


def print_list(passengers):
    """In mỗi hành khách một dòng "<số thứ tự>. <thông tin>"."""
    for index, passenger in enumerate(passengers, start=1):
        print(f"{index}. {format_passenger(passenger)}")


def view_menu(passengers):
    """Chức năng 1, menu phụ: 1 toàn bộ, 2 k người đầu, 3 k người cuối (hỏi k)."""
    print("1. Toàn bộ  2. k người đầu  3. k người cuối")
    sub_choice = input("Chọn cách xem: ").strip()

    if sub_choice == "1":
        if not passengers:
            print("Danh sách hành khách đang trống.")
            return
        print_list(passengers)
        print(f"Tổng: {len(passengers)} hành khách")
    elif sub_choice in ("2", "3"):
        k_input = input("Số hành khách: ")
        try:
            k_value = parse_count(k_input)
        except ValueError as error:
            print(f"Lỗi: {error}")
            return

        if not passengers:
            print("Danh sách hành khách đang trống.")
            return

        subset = first_k(passengers, k_value) if sub_choice == "2" else last_k(passengers, k_value)
        print_list(subset)
    else:
        print("Lựa chọn không hợp lệ.")


def checkin_menu(passengers):
    """Chức năng 2: hỏi mã, họ tên, hành lý; in vị trí trong danh sách hoặc "Lỗi: <thông báo>"."""
    code_input = input("Mã đặt chỗ: ")
    name_input = input("Họ tên: ")
    kg_input = input("Hành lý ký gửi (kg): ")

    try:
        position = check_in(passengers, code_input, name_input, kg_input)
        checked_code = passengers[position - 1][0]
        print(f"Đã check-in {checked_code} ở vị trí {position}/{len(passengers)}.")
    except ValueError as error:
        print(f"Lỗi: {error}")


def find_menu(passengers):
    """Chức năng 3, menu phụ: 1 tìm tuần tự, 2 tìm có dừng sớm; in kết quả kèm số lần so sánh."""
    print("1. Tìm tuần tự  2. Tìm có dừng sớm")
    sub_choice = input("Chọn cách tìm: ").strip()

    if sub_choice not in ("1", "2"):
        print("Lựa chọn không hợp lệ.")
        return

    code_input = input("Mã đặt chỗ: ")
    try:
        clean_code = normalize_code(code_input)
    except ValueError as error:
        print(f"Lỗi: {error}")
        return

    if sub_choice == "1":
        method_label = "Tìm tuần tự"
        found_passenger, comparison_count = find_linear(passengers, clean_code)
    else:
        method_label = "Tìm có dừng sớm"
        found_passenger, comparison_count = find_early_stop(passengers, clean_code)

    if found_passenger is not None:
        print(f"{method_label}: {format_passenger(found_passenger)} (so sánh {comparison_count} mã).")
    else:
        print(f"{method_label}: không có {clean_code} (so sánh {comparison_count} mã).")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lựa chọn sai in thông báo và hỏi lại."""
    passengers = make_passengers()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            view_menu(passengers)
        elif choice == "2":
            checkin_menu(passengers)
        elif choice == "3":
            find_menu(passengers)
        elif choice == "4":
            total_kg, over_limit_count = baggage_stats(passengers)
            print(f"Tổng hành lý: {total_kg} kg. Vượt {BAGGAGE_LIMIT} kg: {over_limit_count} hành khách.")
        elif choice == "5":
            print("Đóng quầy check-in. Chúc chuyến bay tốt đẹp!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
