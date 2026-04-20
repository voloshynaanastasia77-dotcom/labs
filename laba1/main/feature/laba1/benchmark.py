import random
import time
from sorts import merge_sort, quick_sort

arr = [random.randint(0, 100000) for _ in range(10000)]

# MergeSort
start = time.time()
merge_sort(arr)
end = time.time()
print("MergeSort time:", end - start)

# QuickSort
start = time.time()
quick_sort(arr)
end = time.time()
print("QuickSort time:", end - start)