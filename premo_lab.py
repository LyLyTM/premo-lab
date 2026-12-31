"""Census số học cho abstract PreMo (arXiv:2612.47921).

Chỉ kiểm chứng các con số in trong abstract chính thức; không chạy mô
hình/robot gốc. Tỉ lệ chính xác dùng Fraction, thư viện chuẩn thuần.
"""
import math
from fractions import Fraction

GAIN_PP = Fraction(88, 10)          # +8,8 điểm phần trăm trên LIBERO
TIME_CUT = Fraction(54, 100)        # thời gian tới thành công -54%
REAL_RATE = Fraction(933, 1000)     # 93,3% robot thật, 4 task
REAL_TASKS = 4


def rounded_rate_matches(k, n, printed_tenths):
    """k/n có làm tròn thành printed_tenths phần mười phần trăm không?

    printed_tenths: 933 nghĩa là 93,3%. Khoảng làm tròn nửa mở
    [93,25%; 93,35%).
    """
    rate = Fraction(k, n)
    lo = Fraction(2 * printed_tenths - 1, 2000)
    hi = Fraction(2 * printed_tenths + 1, 2000)
    return lo <= rate < hi


def smallest_denominator(printed_tenths, limit=100000):
    """(k, n) nhỏ nhất khớp tỉ lệ in ra (một chữ số thập phân)."""
    for n in range(1, limit + 1):
        k = round(printed_tenths * n / 1000)
        for cand in (k - 1, k, k + 1):
            if 0 <= cand <= n and rounded_rate_matches(cand, n, printed_tenths):
                return cand, n
    raise ValueError("không tìm thấy trong giới hạn")


def smallest_equal_task_denominator(printed_tenths, tasks=REAL_TASKS,
                                    limit=100000):
    """(k, n) nhỏ nhất với n chia đều cho `tasks` task (số trial bằng nhau)."""
    for per_task in range(1, limit + 1):
        n = per_task * tasks
        k = round(printed_tenths * n / 1000)
        for cand in (k - 1, k, k + 1):
            if 0 <= cand <= n and rounded_rate_matches(cand, n, printed_tenths):
                return cand, n
    raise ValueError("không tìm thấy trong giới hạn")


def wilson(k, n, z=1.959964):
    """Khoảng Wilson 95% cho tỉ lệ k/n (trả về cặp float 0..1)."""
    p = k / n
    denom = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / denom
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / denom
    return centre - half, centre + half


def gain_readings(base_percent):
    """Đọc +8,8 điểm ở một mức nền giả định (phần trăm).

    Trả về dict: mức mới, gain tương đối %, phần thất bại bị cắt %.
    """
    base = Fraction(base_percent).limit_denominator(1000)
    new = base + GAIN_PP
    if new > 100:
        raise ValueError("mức nền + 8,8 vượt 100%")
    return {
        "new": new,
        "relative_gain_pct": GAIN_PP / base * 100,
        "failure_cut_pct": GAIN_PP / (100 - base) * 100,
    }


def max_base_percent():
    """Mức nền tối đa còn cộng được 8,8 điểm: 91,2%."""
    return Fraction(100) - GAIN_PP


def time_ratio():
    """Thời gian tới thành công còn lại sau khi giảm 54%: 0,46."""
    return 1 - TIME_CUT


def speedup():
    """Hệ số nhanh hơn tương đương nếu cùng lượng việc: 1/0,46."""
    return 1 / time_ratio()


def successes_per_time(base_percent):
    """Minh họa: thành công trên đơn vị thời gian tới thành công.

    Chuẩn hóa agent text = base/1,0; PreMo = (base+8,8)/0,46. Chỉ đúng
    nếu thời gian đo trên cùng tập episode và bỏ qua thời gian episode
    thất bại — abstract không nói rõ nên đây là minh họa, không phải số đo.
    """
    base = Fraction(base_percent).limit_denominator(1000)
    text = base / 100
    premo = (base + GAIN_PP) / 100 / time_ratio()
    return {"text": text, "premo": premo, "ratio": premo / text}


def per_arm_n_for_gain(base, gain=0.088, alpha_z=1.959964, power_z=0.841621):
    """Số episode mỗi nhánh (xấp xỉ chuẩn, không ghép cặp) để phát hiện
    chênh `gain` với power 80%, alpha hai phía 5%."""
    p1, p2 = base, base + gain
    var = p1 * (1 - p1) + p2 * (1 - p2)
    return (alpha_z + power_z) ** 2 * var / gain ** 2


def diff_halfwidth_pp(base, n_per_arm, gain=0.088, z=1.959964):
    """Nửa độ rộng khoảng 95% của chênh lệch (điểm phần trăm), không ghép cặp."""
    p1, p2 = base, base + gain
    se = math.sqrt(p1 * (1 - p1) / n_per_arm + p2 * (1 - p2) / n_per_arm)
    return z * se * 100


def worst_task_floor_mean(mean_percent=Fraction(933, 10), tasks=REAL_TASKS):
    """Task tệ nhất có thể thấp tới đâu nếu 93,3% là trung bình 4 task
    và 3 task còn lại đạt 100%: 4*93,3 - 300 = 73,2%."""
    return tasks * mean_percent - (tasks - 1) * 100


def worst_task_equal_trials(total_successes, per_task):
    """Phân bố lệch nhất với trial bằng nhau: dồn thất bại vào một task."""
    failures = per_task * REAL_TASKS - total_successes
    return Fraction(per_task - failures, per_task)
