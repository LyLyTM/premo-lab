"""In các bảng census cho README; chạy: python3 benchmark.py"""
import math
from fractions import Fraction

from premo_lab import (
    smallest_denominator, smallest_equal_task_denominator, wilson,
    gain_readings, time_ratio, speedup, successes_per_time,
    per_arm_n_for_gain, diff_halfwidth_pp, worst_task_floor_mean,
    worst_task_equal_trials,
)

print("Bảng 1 — mẫu số của 93,3% robot thật (4 task)")
k, n = smallest_denominator(933)
print(f"  nhỏ nhất bất kỳ: {k}/{n}")
k4, n4 = smallest_equal_task_denominator(933, 4)
print(f"  nhỏ nhất chia đều 4 task: {k4}/{n4} ({n4 // 4} trial/task)")
for kk, nn in ((14, 15), (28, 30), (56, 60), (112, 120)):
    lo, hi = wilson(kk, nn)
    print(f"  Wilson 95% nếu {kk}/{nn}: [{lo*100:.1f}%; {hi*100:.1f}%]")
print(f"  task tệ nhất có thể (trung bình 4 task, 3 task 100%): "
      f"{float(worst_task_floor_mean()):.1f}%")
print(f"  phân bố lệch nhất 56/60 (15/task): task tệ nhất "
      f"{float(worst_task_equal_trials(56, 15))*100:.1f}% (11/15)")

print("Bảng 2 — +8,8 điểm đọc theo mức nền giả định (abstract không in nền)")
for base in (30, 50, 70, 80, 85, 90):
    r = gain_readings(base)
    print(f"  nền {base}% -> {float(r['new']):.1f}%: gain tương đối "
          f"{float(r['relative_gain_pct']):.2f}%, cắt "
          f"{float(r['failure_cut_pct']):.2f}% thất bại")

print("Bảng 3 — thời gian tới thành công -54%")
print(f"  còn lại {float(time_ratio()):.2f}x, nhanh hơn tương đương "
      f"{float(speedup()):.3f}x nếu cùng lượng việc")
for base in (50, 80):
    r = successes_per_time(base)
    print(f"  minh họa nền {base}%: thành công/đơn vị thời gian gấp "
          f"{float(r['ratio']):.3f}x (bỏ qua thời gian episode thất bại)")

print("Bảng 4 — cỡ mẫu cần để thấy chênh 8,8 điểm (không ghép cặp, "
      "power 80%, alpha 5%)")
for base in (0.3, 0.5, 0.7, 0.8, 0.85, 0.9):
    print(f"  nền {base*100:.0f}%: {math.ceil(per_arm_n_for_gain(base))} "
          f"episode/nhánh")

print("Bảng 5 — nửa độ rộng khoảng 95% của chênh lệch, nền 80%")
for n in (50, 100, 200, 500, 1000):
    print(f"  n={n}/nhánh: ±{diff_halfwidth_pp(0.8, n):.2f} điểm")

print("Bảng 6 — điều abstract không in")
for item in (
    "thành công tuyệt đối LIBERO của PreMo và agent text (chỉ chênh 8,8)",
    "số episode/task LIBERO, số task/suite, CI, seed",
    "tên/kích thước VLM đóng băng, kích thước policy nhẹ, dữ liệu huấn luyện",
    "số trial/task robot thật và thành công từng task trong 4 task",
    "định nghĩa thời gian tới thành công (mean/median, chỉ episode thành "
    "công hay mọi episode, gồm suy luận hay chỉ chuyển động)",
    "con số zero-shot task/môi trường chưa thấy ngoài robot thật 93,3%",
    "điểm probing quỹ đạo thô so với text ('comparable' không số)",
):
    print(f"  - {item}")
