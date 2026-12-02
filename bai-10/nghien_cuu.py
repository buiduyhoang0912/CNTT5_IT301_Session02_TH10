import random
import timeit

SIZE = 200000
rng = random.Random(42)

random_data = [rng.randint(0, SIZE) for _ in range(SIZE)]
sorted_data = list(range(SIZE))
reversed_data = list(range(SIZE, 0, -1))
nearly_sorted_data = list(range(SIZE))
for _ in range(SIZE // 100):
    i = rng.randrange(SIZE)
    j = rng.randrange(SIZE)
    nearly_sorted_data[i], nearly_sorted_data[j] = nearly_sorted_data[j], nearly_sorted_data[i]

cases = [
    ("Ngẫu nhiên", random_data),
    ("Đã xếp", sorted_data),
    ("Xếp ngược", reversed_data),
    ("Đã xếp, đảo 1%", nearly_sorted_data),
]

for label, data in cases:
    ms = timeit.timeit(lambda: sorted(data), number=1) * 1000
    print(f"{label}: {ms:.2f} ms")

sample = [["ShadowFox", 2350], ["Bông", 1980], ["KiraVN", 2350], ["Zed99", 1980]]
ranked = sorted(sample, key=lambda p: p[1], reverse=True)
print("Minh họa tính ổn định:", ranked)
