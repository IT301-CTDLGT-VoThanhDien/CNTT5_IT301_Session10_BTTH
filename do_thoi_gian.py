"""Đo thời gian chuyển hàng chờ bằng hàm hiện tại trong ai_phong_thi.py."""

from statistics import median
from timeit import repeat

from ai_phong_thi import move_all_to_backup
from phong_thi import ExamRoom


def main():
    print(f"{'n':>7} {'Median (ms)':>15} {'Ratio':>8}")
    previous_ms = None
    for n in (25_000, 50_000, 100_000):
        times = repeat(
            stmt="moved = move_all_to_backup(room)",
            setup="room = ExamRoom(capacity=2)\nroom.waiting.extend(codes)",
            globals={
                "ExamRoom": ExamRoom,
                "move_all_to_backup": move_all_to_backup,
                "codes": ["HV2001"] * n,
            },
            repeat=7,
            number=1,
        )
        elapsed_ms = median(times) * 1000
        ratio = "-" if previous_ms is None else f"{elapsed_ms / previous_ms:.2f}x"
        print(f"{n:>7} {elapsed_ms:>15.4f} {ratio:>8}")
        previous_ms = elapsed_ms


if __name__ == "__main__":
    main()
