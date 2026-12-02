"""Nghiep vu nhat ky quet the ra vao toa nha Viettel Tower."""
import timeit
import re

SAMPLE_LOGS = [
    ["VT1024", 470], ["VT2048", 475], ["VT1024", 485], ["VT3001", 490],
    ["VT2048", 520], ["VT1024", 720], ["VT3001", 725], ["VT4096", 810],
]


def make_logs():
    """Co san. Tra ve ban sao nhat ky mau."""
    return [log[:] for log in SAMPLE_LOGS]


def make_big_logs(n):
    """Co san. Nhat ky gia lap n luot (xep theo thoi gian) dung de do hieu nang."""
    return [[f"VT{1000 + k % 500}", k * 1440 // n] for k in range(n)]


def to_text(minute):
    """Co san. 485 -> '08:05'."""
    return f"{minute // 60:02d}:{minute % 60:02d}"


def parse_time(text):
    """Doi HH:MM thanh so phut; sai dinh dang thi bao ValueError."""
    text = text.strip()

    if not re.fullmatch(r"\d{2}:\d{2}", text):
        raise ValueError("Giờ quẹt phải có dạng HH:MM từ 00:00 đến 23:59")

    gio = int(text[:2])
    phut = int(text[3:])

    if gio < 0 or gio > 23 or phut < 0 or phut > 59:
        raise ValueError("Giờ quẹt phải có dạng HH:MM từ 00:00 đến 23:59")

    return gio * 60 + phut


def latest(logs, k):
    """Tra ve toi da k luot gan nhat, moi nhat truoc."""
    if k <= 0:
        return []
    return [log[:] for log in logs[-k:][::-1]]


def add_swipe(logs, card, time_text):
    """Kiem tra va them mot luot quet vao cuoi nhat ky."""
    card = card.strip().upper()

    if not re.fullmatch(r"VT\d{4}", card):
        raise ValueError("Mã thẻ phải gồm VT và 4 chữ số")

    minute = parse_time(time_text)

    if logs and minute < logs[-1][1]:
        raise ValueError(
            f"Giờ quẹt không được sớm hơn lượt trước ({to_text(logs[-1][1])})"
        )

    new_log = [card, minute]
    logs.append(new_log)
    return new_log


def count_card(logs, card):
    """Dem so luot cua mot ma the, khong phan biet chu hoa chu thuong."""
    card = card.strip().upper()
    dem = 0

    for log in logs:
        if log[0].upper() == card:
            dem += 1

    return dem


def busiest_hour(logs):
    """Tim gio co nhieu luot nhat bang 24 bo dem co dinh."""
    dem_gio = [0] * 24

    for log in logs:
        gio = log[1] // 60
        dem_gio[gio] += 1

    if not logs:
        return None, 0

    gio_max = 0
    for gio in range(1, 24):
        if dem_gio[gio] > dem_gio[gio_max]:
            gio_max = gio

    return gio_max, dem_gio[gio_max]


def benchmark(sizes, number=10):
    """Do thoi gian trung binh mot lan goi hai thao tac, don vi mili giay."""
    ket_qua = []

    for n in sizes:
        logs = make_big_logs(n)

        thoi_gian_dem = timeit.timeit(
            lambda: count_card(logs, "VT1000"), number=number
        ) / number * 1000

        thoi_gian_gio = timeit.timeit(
            lambda: busiest_hour(logs), number=number
        ) / number * 1000

        ket_qua.append((n, thoi_gian_dem, thoi_gian_gio))

    return ket_qua
