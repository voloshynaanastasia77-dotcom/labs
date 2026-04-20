import random
import time
from sorts import merge_sort, quick_sort

# Генеруємо 10 000 випадкових чисел
arr = [random.randint(0, 100000) for _ in range(10000)]

# ВАЖЛИВО: копіюємо масив, щоб обидва алгоритми працювали з однаковими даними
arr_for_merge = arr.copy()
arr_for_quick = arr.copy()

print("Кількість елементів:", len(arr))
print("-" * 40)

# 🔹 MergeSort
start = time.time()
merge_sort(arr_for_merge)
end = time.time()

print("MergeSort time:", round(end - start, 6), "seconds")

# 🔹 QuickSort
start = time.time()
quick_sort(arr_for_quick)
end = time.time()

print("QuickSort time:", round(end - start, 6), "seconds")