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

    def insert_substring(self, k, sub):
        for ch in reversed(sub):
            new = self.X[2]
            self.X[new], self.X[new + 1] = self.X[k], ch
            self.X[k] = new
            self.X[2] = new + 2

    def delete_all(self, ch_del):
        prev = 0
        k = self.X[1]
        while k:
            nxt = self.X[k]
            if self.X[k + 1] == ch_del:
                if prev == 0:
                    self.X[1] = nxt
                else:
                    self.X[prev] = nxt
            else:
                prev = k
            k = nxt

ls = LinkedString(64)
for ch in "ATAKA":
    ls.append(ch)
print("Было: ", str(ls))
ls.delete_all("A")
print("Стало:", str(ls))

ls2 = LinkedString(64)
for ch in "ТОЧКА":
    ls2.append(ch)
ls2.insert_substring(ls2.X[1], "ЖБЕ")
print("После вставки:", str(ls2))

print("\nГраничные случаи:")
e = LinkedString(16)
e.insert_substring(e.X[1], "АБВ")
print("Пустая строка + вставка:", repr(str(e)))
g = LinkedString(16)
for ch in "ААА":
    g.append(ch)
g.delete_all("А")
print("Строка целиком из 'А':", repr(str(g)))
g2 = LinkedString(16)
for ch in "АТБ":
    g2.append(ch)
g2.delete_all("А")
print("Удаляемый символ первый:", repr(str(g2)))

def seq_delete_one(s, ch):
    i = s.find(ch)
    if i >= 0:
        return s[:i] + s[i + 1:]
    return s

rnd = random.Random(7)
print("\nn      уплотнение, мс   связно, мс (100 одиночных удалений 'А')")
for n in [1000, 5000, 20000]:
    s = "".join(rnd.choice("АТГЦТАГЦААТГ" if rnd.random() < 0.8 else "АААТТГГЦЦ")
                for _ in range(n))
    linked = LinkedString(n + 250)
    for ch in s:
        linked.append(ch)
    cur = s
    t = time.perf_counter()
    for _ in range(100):
        cur = seq_delete_one(cur, "А")
    t1 = (time.perf_counter() - t) * 1000
    t = time.perf_counter()
    for _ in range(100):
        linked.delete_all("А")
    t2 = (time.perf_counter() - t) * 1000
    print(f"{n:6d} {t1:14.3f} {t2:14.3f}")
