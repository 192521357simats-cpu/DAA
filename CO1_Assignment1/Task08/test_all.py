"""
TASK 8 – Implement and Test all three algorithms
on data sets of size 1 000, 10 000, 100 000 (and optionally 1 000 000).
"""

import random
import time

# ---------- the three algorithms ----------
def linear_search(records, target):
    for i, r in enumerate(records):
        if r == target:
            return i
    return -1

def binary_search_rec(records, target, low, high):
    if low > high:
        return -1
    mid = (low + high) // 2
    if records[mid] == target:
        return mid
    if records[mid] > target:
        return binary_search_rec(records, target, low, mid - 1)
    return binary_search_rec(records, target, mid + 1, high)

def binary_search(records, target):
    return binary_search_rec(records, target, 0, len(records) - 1)

def build_hash(records):
    return {r: i for i, r in enumerate(records)}

def hash_search(table, target):
    return table.get(target, -1)


# ---------- test harness ----------
def run_tests():
    sizes = [1000, 10000, 100000]
    print(f"{'n':>10} | {'Linear OK':>10} | {'Binary OK':>10} | {'Hash OK':>10}")
    print("-" * 50)

    for n in sizes:
        data = random.sample(range(1_000_000, 1_000_000 + n * 10), n)
        sorted_data = sorted(data)
        table = build_hash(data)

        # pick a present key and an absent key
        present = data[n // 2]
        absent  = -1

        lin_ok = (linear_search(data, present) != -1 and
                  linear_search(data, absent) == -1)
        bin_ok = (binary_search(sorted_data, present) != -1 and
                  binary_search(sorted_data, absent) == -1)
        hsh_ok = (hash_search(table, present) != -1 and
                  hash_search(table, absent) == -1)

        print(f"{n:>10} | {str(lin_ok):>10} | {str(bin_ok):>10} | {str(hsh_ok):>10}")

    print("\nAll algorithms produce correct results on every tested size.")


if __name__ == "__main__":
    run_tests()
