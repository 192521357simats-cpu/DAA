"""
TASK 1 – Approach 2: Binary Search (Recursive)
Requires the list to be SORTED (preprocessing = sort).
"""

def binary_search_rec(records, target, low, high, comps=None):
    if comps is None:
        comps = [0]
    if low > high:
        return -1, comps[0]
    mid = (low + high) // 2
    comps[0] += 1
    if records[mid] == target:
        return mid, comps[0]
    elif records[mid] > target:
        return binary_search_rec(records, target, low, mid - 1, comps)
    else:
        return binary_search_rec(records, target, mid + 1, high, comps)


def binary_search(records, target):
    return binary_search_rec(records, target, 0, len(records) - 1)


if __name__ == "__main__":
    students = [2023001, 2023015, 2023042, 2023100, 2023155,
                2023200, 2023250, 2023301, 2023400, 2023500]  # sorted
    print("Sorted records:", students)

    for key in [2023155, 2023001, 9999999]:
        idx, comps = binary_search(students, key)
        status = f"index {idx}" if idx != -1 else "NOT FOUND"
        print(f"Key {key} -> {status} | comparisons = {comps}")
