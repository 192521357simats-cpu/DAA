"""
TASK 1 – Approach 3: Hash-Table Search
Preprocessing: build a hash table (dict). Average search = O(1).
"""

def build_hash_table(records):
    table = {}
    for i, reg in enumerate(records):
        table[reg] = i
    return table


def hash_search(table, target):
    return table.get(target, -1)


if __name__ == "__main__":
    students = [2023001, 2023015, 2023042, 2023100, 2023155,
                2023200, 2023250, 2023301, 2023400, 2023500]
    print("Building hash table from:", students)
    table = build_hash_table(students)
    print("Table size:", len(table))

    for key in [2023155, 2023001, 9999999]:
        idx = hash_search(table, key)
        status = f"index {idx}" if idx != -1 else "NOT FOUND"
        print(f"Key {key} -> {status}")
