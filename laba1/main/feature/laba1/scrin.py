import random
from sorts import merge_sort

arr = [random.randint(0, 100) for _ in range(20)]

print("Before:", arr)
print("After:", merge_sort(arr))