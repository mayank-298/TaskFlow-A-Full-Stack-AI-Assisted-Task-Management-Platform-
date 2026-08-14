from algorithms import (
    insertion_sort,
    binary_search,
    linear_search,
    insertion_sort_count,
    binary_search_count,
    linear_search_count
)

# Empty list
data = []
insertion_sort(data, "id")
print("PASS: Empty List" if data == [] else "FAIL: Empty List")

# Single element
data = [{"id": 1}]
insertion_sort(data, "id")
print("PASS: Single Element" if data == [{"id": 1}] else "FAIL: Single Element")

# Sample data
records = [
    {"id": 1},
    {"id": 2},
    {"id": 3},
    {"id": 4},
    {"id": 5},
]

# Binary Search
print("PASS: Binary First" if binary_search(records, 1, "id") == 0 else "FAIL: Binary First")
print("PASS: Binary Middle" if binary_search(records, 3, "id") == 2 else "FAIL: Binary Middle")
print("PASS: Binary Last" if binary_search(records, 5, "id") == 4 else "FAIL: Binary Last")
print("PASS: Binary Not Found" if binary_search(records, 10, "id") == -1 else "FAIL: Binary Not Found")

# Linear Search
print("PASS: Linear Found" if linear_search(records, 4, "id") == 3 else "FAIL: Linear Found")
print("PASS: Linear Not Found" if linear_search(records, 10, "id") == -1 else "FAIL: Linear Not Found")


# Count Function Tests

records = [
    {"id": 3},
    {"id": 1},
    {"id": 2}
]

count = insertion_sort_count(records, "id")

if records == [{"id": 1}, {"id": 2}, {"id": 3}] and type(count) == int and count > 0:
    print("PASS: Insertion Sort Count")
else:
    print("FAIL: Insertion Sort Count")

result = binary_search_count(records, 2, "id")

if result["index"] == 1 and type(result["comparison_count"]) == int and result["comparison_count"] > 0:
    print("PASS: Binary Search Count")
else:
    print("FAIL: Binary Search Count")

result = linear_search_count(records, 10, "id")

if result["index"] == -1 and result["comparison_count"] == len(records):
    print("PASS: Linear Search Count")
else:
    print("FAIL: Linear Search Count")