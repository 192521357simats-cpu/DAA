"""
TASK 9 – Record Experimental Performance
Measures wall-clock time and (for linear/binary) comparison counts.
"""

import random
import time

def linear_search_count(records, target):
    comps = 0
    for r in records:
        comps += 1
        if r == target:
            return comps
    return comps

def binary_search_count(records, target):
    low, high, comps = 0, len(records) - 1, 0
    while low <= high:
        mid = (low + high) // 2
        comps += 1
        if records[mid] == target:
            return comps
        if records[mid] > target:
            high = mid - 1
        else:
            low = mid + 1
    return comps

def build_hash(records):
    return {r: i for i, r in enumerate(records)}

def timed(fn, *args, repeats=5):
    start = time.perf_counter()
    for _ in range(repeats):
        fn(*args)
    return (time.perf_counter() - start) / repeats


if __name__ == "__main__":
    sizes = [1000, 10000, 100000]
    print(f"{'n':>8} | {'Lin comps':>10} | {'Bin comps':>10} | "
          f"{'Lin ms':>8} | {'Bin ms':>8} | {'Hash ms':>8}")
    print("-" * 70)

    for n in sizes:
        data = random.sample(range(10**7), n)
        sorted_data = sorted(data)
        table = build_hash(data)
        key = data[n // 3]          # guaranteed present

        lc = linear_search_count(data, key)
        bc = binary_search_count(sorted_data, key)

        lt = timed(linear_search_count, data, key) * 1000
        bt = timed(binary_search_count, sorted_data, key) * 1000
        ht = timed(lambda: table.get(key), ) * 1000

        print(f"{n:>8} | {lc:>10} | {bc:>10} | {lt:>8.3f} | {bt:>8.3f} | {ht:>8.4f}")
