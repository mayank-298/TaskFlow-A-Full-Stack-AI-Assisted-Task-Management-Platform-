from algorithms import (
    insertion_sort_count,
    binary_search_count,
    linear_search_count
)

sizes = [10, 500, 3000]

for size in sizes:

    records = []

    for i in range(size):
        records.append({"title": f"Task {i}"})

    sort_records = records.copy()

    insertion = insertion_sort_count(sort_records, "title")

    binary = binary_search_count(
        sort_records,
        f"Task {size//2}",
        "title"
    )

    linear = linear_search_count(
        records,
        f"Task {size//2}",
        "title"
    )

    print(f"\nData Size: {size}")
    print(f"Insertion Sort Comparisons: {insertion}")
    print(f"Binary Search: {binary}")
    print(f"Linear Search: {linear}")