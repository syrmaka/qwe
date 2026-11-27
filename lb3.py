import time, random

class LinkedString:
    def __init__(self, capacity):
        self.X = [0] * (2 * capacity + 4)
        self.X[1], self.X[2], self.last = 0, 3, 0

    def append(self, ch):
        if self.X[1] == 0:
            self.X[3], self.X[4] = 0, ch
            self.X[1], self.X[2], self.last = 3, 5, 3
        else:
            new = self.X[2]
            self.X[new], self.X[new + 1] = 0, ch
            self.X[self.last] = new
            self.X[2], self.last = new + 2, new

    def links(self):
        k = self.X[1]
        while k:
            yield k, self.X[k + 1]
            k = self.X[k]

    def __str__(self):
        return "".join(ch for _, ch in self.links())

w = "АТОМ"
codes = [ord(c) for c in w]
print("Последовательное: X[0] =", len(w), " X[1..4] =", codes)

ls = LinkedString(64)
for ch in w:
    ls.append(ch)
print("Связное: X[1..10] =", ls.X[1:11])

print("\n№ элемента | Значение | Назначение")
print("1  |", ls.X[1], "| Ссылка на 1-е звено")
print("2  |", ls.X[2], "| Ссылка на первый свободный элемент")
k = 3
num = 1
while k and ls.X[k]:
    print(k, " |", ls.X[k], "| Ссылка на", num + 1, "-е звено")
    print(k + 1, "|", repr(ls.X[k + 1]), "|", num, "-й символ")
    k = ls.X[k]
    num += 1
if k:
    print(k, " | 0 | Конец строки")
    print(k + 1, "|", repr(ls.X[k + 1]), "|", num, "-й символ")

def seq_pass(s):
    cnt = 0
    for ch in s:
        cnt += 1
    return cnt

def linked_pass(ls):
    cnt = 0
    for _ in ls.links():
        cnt += 1
    return cnt

rnd = random.Random(7)
print("\nn      последов., мкс   по звеньям, мкс   ячеек: посл./связн.")
for n in [1000, 5000, 20000]:
    s = "".join(rnd.choice("АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ") for _ in range(n))
    ls2 = LinkedString(n + 10)
    for ch in s:
        ls2.append(ch)
    t = time.perf_counter()
    seq_pass(s)
    t1 = (time.perf_counter() - t) * 1e6
    t = time.perf_counter()
    linked_pass(ls2)
    t2 = (time.perf_counter() - t) * 1e6
    print(f"{n:6d} {t1:14.1f} {t2:16.1f}   {n} / {2*n}")
