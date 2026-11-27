import random, time
import matplotlib.pyplot as plt

def char_func(S, base):
    return "".join("T" if d in S else "F" for d in base)

def to_bits(S, base):
    mask = 0
    for d in S:
        mask |= 1 << base.index(d)
    return mask

def belongs(x, S, base):
    return (x in list(S), char_func(S, base)[base.index(x)] == "T",
            bool((to_bits(S, base) >> base.index(x)) & 1))

atm_a = {2, 5, 9, 17, 28}
atm_b = {3, 5, 12, 17, 29}
DAYS = list(range(1, 32))

print("Первый банкомат:   ", char_func(atm_a, DAYS))
print("Второй банкомат:   ", char_func(atm_b, DAYS))
print("Объединение:       ", char_func(atm_a | atm_b, DAYS))
print("Пересечение:       ", char_func(atm_a & atm_b, DAYS))
print("Разность:          ", char_func(atm_a - atm_b, DAYS))
print("Принадлежность 5:  ", belongs(5, atm_a, DAYS))

random.seed(7)
results = {name: [] for name in ["list", "char", "mask", "set"]}
K = 100000
for m in [10, 100, 1000]:
    base = list(range(1, m + 1))
    S = set(random.sample(base, m // 2))
    seq = random.choices(base, k=K)
    for name in results:
        t = time.perf_counter()
        if name == "list":
            elems = list(S)
            for x in seq:
                x in elems
        elif name == "char":
            cf = [d in S for d in base]
            for x in seq:
                cf[x - 1]
        elif name == "mask":
            mask = to_bits(S, base)
            for x in seq:
                (mask >> (x - 1)) & 1
        else:
            for x in seq:
                x in S
        results[name].append((time.perf_counter() - t) * 1000)

print("\nm      список   хар.ф-ция   маска    set")
for i, m in enumerate([10, 100, 1000]):
    print(f"{m:5d}  {results['list'][i]:8.1f} {results['char'][i]:9.1f} "
          f"{results['mask'][i]:8.1f} {results['set'][i]:8.1f}")

for m in [31]:
    print(f"\nПамять при m=31: список ~{31*28} байт (31 объект int), "
          f"хар.функция ~31 байт, маска ~4 байта, set ~{31*4+216} байт")

plt.figure(figsize=(8, 5))
for name in results:
    plt.plot([10, 100, 1000], results[name], marker="o", label=name)
plt.xscale("log"); plt.yscale("log")
plt.xlabel("Кардинальное число m"); plt.ylabel("Время, мс (100000 проверок)")
plt.title("Принадлежность элемента: 4 способа")
plt.legend(); plt.grid(True)
plt.savefig("task2_plot.png"); plt.show()
