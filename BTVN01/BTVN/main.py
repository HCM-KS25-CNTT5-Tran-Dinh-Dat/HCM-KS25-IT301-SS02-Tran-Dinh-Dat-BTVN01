"""Chuong trinh menu dong lenh nhat ky quet the Viettel Tower."""
from quet_the import (
    make_logs, to_text, latest, add_swipe, count_card,
    busiest_hour, benchmark
)

SIZES = (20000, 40000, 80000)


def show_menu():
    """In menu chinh."""
    print()
    print("===== VIETTEL TOWER - NHẬT KÝ QUẸT THẺ =====")
    print("1. Xem các lượt quẹt gần nhất")
    print("2. Ghi lượt quẹt mới")
    print("3. Tra cứu")
    print("4. Đo hiệu năng")
    print("5. Thoát")


def latest_menu(logs):
    """Hoi k va in cac luot moi nhat."""
    try:
        k = int(input("Số lượt cần xem: "))
        if k <= 0:
            raise ValueError
    except ValueError:
        print("Lỗi: Số lượt phải là số nguyên dương")
        return

    ds_luot = latest(logs, k)
    for i, log in enumerate(ds_luot, start=1):
        print(f"{i}. {to_text(log[1])} | {log[0]}")


def add_menu(logs):
    """Nhap ma the, gio va ghi mot luot moi."""
    card = input("Mã thẻ: ")
    time_text = input("Giờ quẹt (HH:MM): ")

    try:
        new_log = add_swipe(logs, card, time_text)
        print(f"Đã ghi lượt {new_log[0]} lúc {to_text(new_log[1])}. Tổng {len(logs)} lượt.")
    except ValueError as error:
        print(f"Lỗi: {error}")


def search_menu(logs):
    """Menu phu tra cuu theo ma the hoac theo gio."""
    print("1. Số lượt của một thẻ  2. Giờ đông nhất")
    choice = input("Chọn tra cứu: ").strip()

    if choice == "1":
        card = input("Mã thẻ: ").strip()
        print(f"Thẻ {card.upper()} quẹt {count_card(logs, card)} lượt.")
    elif choice == "2":
        gio, so_luot = busiest_hour(logs)
        if gio is None:
            print("Nhật ký chưa có lượt quẹt.")
        else:
            print(f"Giờ đông nhất: {gio:02d}:00-{gio:02d}:59 với {so_luot} lượt.")
    else:
        print("Lựa chọn không hợp lệ.")


def benchmark_menu():
    """In bang thoi gian benchmark va ti le so voi dong truoc."""
    rows = benchmark(SIZES)
    print("n | đếm lượt một thẻ (ms) | giờ đông nhất (ms)")

    thoi_gian_truoc_dem = None
    thoi_gian_truoc_gio = None

    for n, ms_dem, ms_gio in rows:
        dong_dem = f"{ms_dem:.2f}"
        dong_gio = f"{ms_gio:.2f}"

        if thoi_gian_truoc_dem is not None:
            ti_le_dem = ms_dem / thoi_gian_truoc_dem
            ti_le_gio = ms_gio / thoi_gian_truoc_gio
            dong_dem += f" (x{ti_le_dem:.1f})"
            dong_gio += f" (x{ti_le_gio:.1f})"

        print(f"{n} | {dong_dem} | {dong_gio}")
        thoi_gian_truoc_dem = ms_dem
        thoi_gian_truoc_gio = ms_gio


def main():
    """Vong lap menu chinh."""
    logs = make_logs()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            latest_menu(logs)
        elif choice == "2":
            add_menu(logs)
        elif choice == "3":
            search_menu(logs)
        elif choice == "4":
            benchmark_menu()
        elif choice == "5":
            print("Đã lưu nhật ký. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
