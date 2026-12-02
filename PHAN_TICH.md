# Phân tích và thiết kế: check-in Vietjet

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 (3 cách xem) | `sub_choice` (`str`: `"1"`, `"2"`, `"3"`); nếu chọn `"2"` hoặc `"3"` nhập thêm `k` (`str` số nguyên dương) | - Cách `1`: in toàn bộ danh sách kèm dòng `Tổng: <n> hành khách`<br>- Cách `2`: in `k` người đầu<br>- Cách `3`: in `k` người cuối giữ nguyên thứ tự (`k > n` thì in tất cả) | - `k` không nguyên dương (`0`, `-1`, `2.5`, chữ, rỗng): `Lỗi: Số hành khách phải là số nguyên dương`<br>- `sub_choice` sai: `Lựa chọn không hợp lệ.`<br>- Danh sách rỗng: `Danh sách hành khách đang trống.` |
| 2 (Check-in) | `code_text` (`str`), `name` (`str`), `kg_text` (`str` số nguyên `0..40`) | Chuẩn hóa mã in hoa, chèn đúng vị trí để danh sách vẫn tăng dần theo mã, in `Đã check-in <MÃ> ở vị trí <i>/<n>.` (nhỏ nhất chèn đầu vị trí `1`, lớn nhất chèn cuối vị trí `n`) | Danh sách giữ nguyên, in:<br>- `Lỗi: Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số` (`A1234`, `AB12`, rỗng...)<br>- `Lỗi: Mã đặt chỗ <MÃ> đã check-in`<br>- `Lỗi: Họ tên không được để trống`<br>- `Lỗi: Hành lý phải là số nguyên từ 0 đến 40 kg` (`-1`, `41`, `7.5`, chữ...) |
| 3 (2 cách tìm) | `sub_choice` (`str`: `"1"` tuần tự, `"2"` dừng sớm), `code_input` (`str`) | - Tìm thấy: `<Tên cách tìm>: <Mã> \| <Họ tên> \| <kg> kg (so sánh <k> mã).`<br>- Không có: `<Tên cách tìm>: không có <MÃ> (so sánh <k> mã).` | - `sub_choice` ngoài `"1"`, `"2"`: `Lựa chọn không hợp lệ.`<br>- Mã sai định dạng: `Lỗi: Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số` |
| 4 (Thống kê hành lý) | Không nhập thêm | `Tổng hành lý: <tổng> kg. Vượt 20 kg: <số người> hành khách.` (nếu danh sách rỗng ra `0 kg` và `0 hành khách`) | Không phát sinh lỗi nhập liệu; không tạo danh sách phụ |
| Menu chính, menu phụ | Menu chính `choice` (`str` `1..5`), menu phụ `sub_choice` (`str`) | Thực thi chức năng tương ứng; chọn `5` ở menu chính in `Đóng quầy check-in. Chúc chuyến bay tốt đẹp!` và dừng | Menu phụ sai: `Lựa chọn không hợp lệ.`<br>Menu chính sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

```plaintext
BƯỚC 1: Khởi tạo passengers = make_passengers() (6 hành khách mẫu đã xếp tăng dần theo mã).
BƯỚC 2: Vòng lặp chính (while True):
    2.1. Hiển thị menu chính 1..5 và đọc choice.
    2.2. Xử lý theo choice:
        - choice == "1" (Xem danh sách):
            + Hỏi cách xem sub_choice ("1", "2", "3").
            + Nếu "1": in toàn bộ và dòng "Tổng: <n> hành khách".
            + Nếu "2" hoặc "3": đọc k -> parse_count(k); nếu hợp lệ cắt first_k hoặc last_k rồi in.
            + Khác: in "Lựa chọn không hợp lệ."
        - choice == "2" (Check-in):
            + Đọc mã đặt chỗ, họ tên, số kg hành lý.
            + Gọi check_in(passengers, code, name, kg):
                * Kiểm tra định dạng mã (2 chữ cái + 3 chữ số), kiểm tra trùng mã,
                  kiểm tra họ tên khác rỗng, kiểm tra hành lý nguyên trong [0, 40].
                * Tìm vị trí đầu tiên có mã lớn hơn mã mới và chèn bằng list.insert().
                * In vị trí <i>/<n>; nếu có ValueError thì in "Lỗi: <thông báo>".
        - choice == "3" (Tra cứu mã đặt chỗ):
            + Hỏi cách tìm ("1": tuần tự, "2": dừng sớm). Nếu sai -> in "Lựa chọn không hợp lệ."
            + Đọc và chuẩn hóa mã đặt chỗ qua normalize_code.
            + Gọi find_linear hoặc find_early_stop, in kết quả kèm số lần so sánh mã.
        - choice == "4" (Thống kê hành lý):
            + Gọi baggage_stats(passengers) tính tổng kg và số khách > 20 kg trong một vòng lặp,
              in kết quả thống kê.
        - choice == "5" (Thoát):
            + In "Đóng quầy check-in. Chúc chuyến bay tốt đẹp!" và break.
        - Lựa chọn khác:
            + In "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
```

## 3. Số lần so sánh của hai cách tìm

Trên danh sách 6 hành khách mẫu đã xếp tăng dần `["AB123", "BK207", "CK310", "DN452", "HV518", "QT609"]`:

| Mã | Tìm tuần tự | Tìm có dừng sớm |
|---|---|---|
| `DN452` (có ở vị trí 4) | 4 lần | 4 lần |
| `CA000` (không có, nằm giữa `BK207` và `CK310`) | 6 lần | 3 lần (dừng ngay khi gặp `CK310 > CA000`) |
| `AA000` (không có, nhỏ hơn mã đầu `AB123`) | 6 lần | 1 lần (dừng ngay ở phần tử đầu `AB123 > AA000`) |
| `ZZ999` (không có, lớn hơn mọi mã trong danh sách) | 6 lần | 6 lần (đi hết danh sách vì mọi mã đều `< ZZ999`) |

**Nhận xét và Big-O:**
- **Khi nào dừng sớm có lợi?** Khi mã cần tìm **không có trong danh sách** và nhỏ hơn một số mã hiện có (đặc biệt nhỏ hơn các mã ở đầu/giữa như `AA000`, `CA000`), thuật toán dừng ngay tại phần tử đầu tiên lớn hơn nó thay vì phải quét hết phần còn lại. Trung bình với mã không tồn tại ngẫu nhiên, dừng sớm tiết kiệm khoảng một nửa số bước ($\approx n/2$).
- **Khi nào dừng sớm không lợi hơn tìm tuần tự?**
  1. Khi mã **có mặt** trong danh sách (ví dụ `DN452`): cả hai đều dừng ngay tại vị trí tìm thấy nên tốn cùng số phần tử xét.
  2. Khi mã **không có nhưng lớn hơn tất cả các mã hiện có** (ví dụ `ZZ999`): dừng sớm vẫn phải xét hết cả `n` phần tử.
- **Big-O xấu nhất của mỗi cách:** Cả **tìm tuần tự** (`find_linear`) và **tìm có dừng sớm** (`find_early_stop`) đều có độ phức tạp thời gian trường hợp xấu nhất là **$O(n)$** (khi mã nằm ở cuối danh sách hoặc lớn hơn mọi mã như `ZZ999`).

## 4. Chi phí check-in giữ thứ tự; bộ nhớ phụ của thống kê

- **Chi phí check-in giữ thứ tự theo `n`:**
  - **Bước tìm vị trí chèn (và kiểm tra trùng mã):** Duyệt từ đầu danh sách đến vị trí đầu tiên có mã lớn hơn mã mới tốn tối đa `n` bước trong trường hợp xấu nhất $\rightarrow O(n)$.
  - **Bước chèn vào `list` (`passengers.insert(i, ...)`):** Nếu chèn ở vị trí `i`, Python phải dịch sang phải `n - i` phần tử phía sau (xấu nhất chèn vào đầu `i = 0` như `AA001` phải dịch chuyển toàn bộ `n` phần tử $\rightarrow n$ bước; tốt nhất chèn vào cuối `i = n` như `ZZ999` dịch `0` phần tử, nhưng bước tìm vị trí trước đó đã đi qua `n` phần tử).
  - **Tổng cộng:** Mọi trường hợp check-in hợp lệ trên mảng động (`list`) luôn tốn xấp xỉ `n` bước (vừa dò vị trí $i$ bước + vừa dịch phần tử $n - i$ bước), nên độ phức tạp thời gian là **$O(n)$**.
- **Vì sao chức năng 4 (`baggage_stats`) chỉ cần bộ nhớ phụ $O(1)$?**
  - Hàm chỉ sử dụng đúng hai biến vô hướng nguyên (`total_kg` và `over_limit_count`) cùng biến lặp `passenger` để cộng dồn trực tiếp trên một lần duyệt qua `passengers`, tuyệt đối không tạo thêm `list` lọc phụ (như `[p for p in passengers if p[2] > 20]`). Số lượng biến tạm không đổi dù `n` tăng lên bao nhiêu hành khách, nên bộ nhớ phụ (auxiliary space) là **$O(1)$** (và thời gian chạy là $O(n)$).
