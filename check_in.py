"""Nghiệp vụ danh sách hành khách check-in chuyến VJ123 của Vietjet Air.

Mỗi hành khách là một list: [mã đặt chỗ, họ tên, hành lý ký gửi (kg)].
Danh sách luôn được xếp tăng dần theo mã đặt chỗ.
"""

SAMPLE_PASSENGERS = [
    ["AB123", "Nguyễn Minh An", 15],
    ["BK207", "Trần Thu Bình", 23],
    ["CK310", "Lê Hoàng Cường", 7],
    ["DN452", "Phạm Ngọc Dung", 20],
    ["HV518", "Võ Thanh Hà", 32],
    ["QT609", "Đỗ Quang Tùng", 0],
]
BAGGAGE_LIMIT = 20


def make_passengers():
    """Có sẵn. Trả về bản sao danh sách mẫu (đã xếp tăng dần theo mã)."""
    return [p[:] for p in SAMPLE_PASSENGERS]


def format_passenger(p):
    """Có sẵn. "AB123 | Nguyễn Minh An | 15 kg"."""
    return f"{p[0]} | {p[1]} | {p[2]} kg"


def normalize_code(text):
    """Đổi mã về chữ in hoa, bỏ khoảng trắng hai đầu; mã hợp lệ gồm đúng 2 chữ cái rồi 3 chữ số.
    Sai báo ValueError("Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số")."""
    clean_code = text.strip().upper()
    if (
        len(clean_code) != 5
        or not clean_code.isascii()
        or not clean_code[:2].isalpha()
        or not clean_code[2:].isdigit()
    ):
        raise ValueError("Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số")
    return clean_code


def parse_count(text):
    """Đổi chuỗi thành số nguyên dương; sai báo ValueError("Số hành khách phải là số nguyên dương")."""
    if isinstance(text, bool):
        raise ValueError("Số hành khách phải là số nguyên dương")
    raw_text = str(text).strip()
    if not raw_text or not raw_text.isascii() or not raw_text.isdigit() or int(raw_text) == 0:
        raise ValueError("Số hành khách phải là số nguyên dương")
    return int(raw_text)


def first_k(passengers, k):
    """List k hành khách đầu (ít hơn k thì trả tất cả); không làm đổi passengers."""
    if k <= 0:
        return []
    return passengers[:k]


def last_k(passengers, k):
    """List k hành khách cuối, giữ thứ tự (ít hơn k thì trả tất cả); không làm đổi passengers."""
    if k <= 0:
        return []
    return passengers[-k:]


def find_linear(passengers, code):
    """Tìm tuần tự từ đầu tới cuối. Trả về (hành khách hoặc None, số lần so sánh mã)."""
    target_code = code.strip().upper()
    comparison_count = 0

    for passenger in passengers:
        comparison_count += 1
        if passenger[0] == target_code:
            return passenger, comparison_count

    return None, comparison_count


def find_early_stop(passengers, code):
    """Tìm từ đầu, dựa vào danh sách đã xếp: gặp mã lớn hơn code thì dừng ngay vì phía sau không thể có.
    Trả về (hành khách hoặc None, số lần so sánh mã; mỗi phần tử xét là một lần)."""
    target_code = code.strip().upper()
    comparison_count = 0

    for passenger in passengers:
        comparison_count += 1
        if passenger[0] == target_code:
            return passenger, comparison_count
        if passenger[0] > target_code:
            return None, comparison_count

    return None, comparison_count


def check_in(passengers, code_text, name, kg_text):
    """Thêm hành khách vào đúng vị trí để danh sách vẫn tăng dần theo mã; trả về vị trí (đếm từ 1).
    Lỗi (danh sách giữ nguyên): thông báo của normalize_code, "Mã đặt chỗ <MÃ> đã check-in",
    "Họ tên không được để trống", "Hành lý phải là số nguyên từ 0 đến 40 kg"."""
    clean_code = normalize_code(code_text)

    existing_passenger, _ = find_early_stop(passengers, clean_code)
    if existing_passenger is not None:
        raise ValueError(f"Mã đặt chỗ {clean_code} đã check-in")

    clean_name = name.strip()
    if not clean_name:
        raise ValueError("Họ tên không được để trống")

    if isinstance(kg_text, bool):
        raise ValueError("Hành lý phải là số nguyên từ 0 đến 40 kg")
    kg_str = str(kg_text).strip()
    if not kg_str or not kg_str.isascii() or not kg_str.isdigit():
        raise ValueError("Hành lý phải là số nguyên từ 0 đến 40 kg")
    baggage_kg = int(kg_str)
    if baggage_kg < 0 or baggage_kg > 40:
        raise ValueError("Hành lý phải là số nguyên từ 0 đến 40 kg")

    # Tìm vị trí đầu tiên có mã lớn hơn clean_code để chèn giữ thứ tự tăng dần
    insert_index = 0
    while insert_index < len(passengers) and passengers[insert_index][0] < clean_code:
        insert_index += 1

    passengers.insert(insert_index, [clean_code, clean_name, baggage_kg])
    return insert_index + 1


def baggage_stats(passengers):
    """Trả về (tổng kg hành lý, số hành khách có hành lý vượt BAGGAGE_LIMIT kg). Bộ nhớ phụ O(1): không tạo list phụ."""
    total_kg = 0
    over_limit_count = 0

    for passenger in passengers:
        total_kg += passenger[2]
        if passenger[2] > BAGGAGE_LIMIT:
            over_limit_count += 1

    return total_kg, over_limit_count
