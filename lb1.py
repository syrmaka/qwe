import time, random
from dataclasses import dataclass

@dataclass
class Book:
    inv: int
    author: str
    year: int
    price: float

def insertion_sort_by_key(records, attr="inv"):
    a = list(records)
    for i in range(1, len(a)):
        cur = a[i]
        j = i - 1
        while j >= 0 and getattr(a[j], attr) > getattr(cur, attr):
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = cur
    return a

def make_books(n, order):
    books = [Book(i, "Автор" + str(random.randint(1, 50)), random.randint(1950, 2025),
                  round(random.uniform(100, 5000), 2)) for i in range(1, n + 1)]
    if order == "sorted":
        books.sort(key=lambda b: b.inv)
    elif order == "reverse":
        books.sort(key=lambda b: -b.inv)
    elif order == "almost":
        books.sort(key=lambda b: b.inv)
        for _ in range(5):
            k = random.randint(0, n - 2)
            books[k], books[k + 1] = books[k + 1], books[k]
    return books

random.seed(7)
for n in [2000, 4000, 8000]:
    for order in ["random", "sorted", "almost", "reverse"]:
        data = make_books(n, order)
        t = time.perf_counter()
        insertion_sort_by_key(data)
        ms = (time.perf_counter() - t) * 1000
        print(f"n={n:6d}  {order:8s}  {ms:10.2f} мс")

for n in [2000, 4000, 8000]:
    data = make_books(n, "random")
    t = time.perf_counter()
    insertion_sort_by_key(data, attr="author")
    ms = (time.perf_counter() - t) * 1000
    print(f"n={n:6d}  по author  {ms:10.2f} мс")
