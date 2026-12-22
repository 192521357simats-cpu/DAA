"""
TASK 1 – Approach 1: Linear Search (Iterative)
No preprocessing required. Works on unsorted data.
"""

def linear_search(records, target):
    """Return index of target, or -1 if not found."""
    for i in range(len(records)):
        if records[i] == target:      # basic operation
            return i
    return -1


def linear_search_count(records, target):
    """Also return number of comparisons performed."""
    comparisons = 0
    for i in range(len(records)):
        comparisons += 1
        if records[i] == target:
            return i, comparisons
    return -1, comparisons


if __name__ == "__main__":
    students = [2023001, 2023015, 2023042, 2023100, 2023155,
                2023200, 2023250, 2023301, 2023400, 2023500]
    print("Records:", students)

    for key in [2023155, 2023001, 9999999]:
        idx, comps = linear_search_count(students, key)
        status = f"index {idx}" if idx != -1 else "NOT FOUND"
        print(f"Key {key} -> {status} | comparisons = {comps}")
