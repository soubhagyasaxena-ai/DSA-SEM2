

import random
import time



# Task 1: Sorting Algorithms
  

def insertion_sort(arr):
    """
    Insertion Sort
    Stable: Yes
    In-place: Yes
    Time Complexity:
        Best: O(n)
        Average: O(n^2)
        Worst: O(n^2)
    """
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1

        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1

        arr[j + 1] = key

    return arr


def merge(left, right):
    """
    Helper function for Merge Sort
    """
    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    while i < len(left):
        result.append(left[i])
        i += 1

    while j < len(right):
        result.append(right[j])
        j += 1

    return result


def merge_sort(arr):
    """
    Merge Sort
    Stable: Yes
    In-place: No
    Time Complexity:
        Best: O(n log n)
        Average: O(n log n)
        Worst: O(n log n)
    """
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2

    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    return merge(left, right)


def partition(arr, low, high):
    """
    Partition function for Quick Sort
    Lomuto Partition Scheme
    Pivot = Last Element
    """
    pivot = arr[high]
    i = low - 1

    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]

    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1


def quick_sort(arr, low, high):
    """
    Quick Sort
    Stable: No
    In-place: Usually Yes
    Time Complexity:
        Best: O(n log n)
        Average: O(n log n)
        Worst: O(n^2)
    """
    if low < high:
        pi = partition(arr, low, high)

        quick_sort(arr, low, pi - 1)
        quick_sort(arr, pi + 1, high)

    return arr



# Task 2(A): Timing Utility


def measure_time(sort_func, arr):
    """
    Measures execution time of sorting function
    Makes a copy to ensure fair comparison
    Returns time in milliseconds
    """
    copied_arr = arr.copy()

    start_time = time.perf_counter()

    if sort_func.__name__ == "quick_sort":
        sort_func(copied_arr, 0, len(copied_arr) - 1)
    else:
        sort_func(copied_arr)

    end_time = time.perf_counter()

    return (end_time - start_time) * 1000



# Task 2(B): Dataset Generator

def generate_datasets():
    """
    Generates:
    - Random lists
    - Sorted lists
    - Reverse sorted lists

    Sizes:
    1000, 5000, 10000
    """
    random.seed(42)

    sizes = [1000, 5000, 10000]
    datasets = {}

    for size in sizes:
        random_list = [random.randint(1, 100000) for _ in range(size)]

        datasets[f"Random_{size}"] = random_list
        datasets[f"Sorted_{size}"] = sorted(random_list)
        datasets[f"Reverse_{size}"] = sorted(random_list, reverse=True)

    return datasets



# Correctness Check


def correctness_check():
    test_list = [5, 2, 9, 1, 5, 6]
    expected = [1, 2, 5, 5, 6, 9]

    print("CORRECTNESS CHECK")
    print("-" * 50)

    # Insertion Sort
    result1 = insertion_sort(test_list.copy())
    print("Insertion Sort:", result1)

    # Merge Sort
    result2 = merge_sort(test_list.copy())
    print("Merge Sort    :", result2)

    # Quick Sort
    temp = test_list.copy()
    quick_sort(temp, 0, len(temp) - 1)
    print("Quick Sort    :", temp)

    print("Expected      :", expected)

    if result1 == expected and result2 == expected and temp == expected:
        print("Status        : All algorithms are correct ✅")
    else:
        print("Status        : Error in implementation ❌")

    print("\n")



# Task 2(C): Run Experiments


def run_experiments():
    datasets = generate_datasets()

    print("SORTING PERFORMANCE ANALYZER (SPA)")
    print("=" * 80)
    print(
        f"{'Dataset':<20} {'Insertion(ms)':<18} "
        f"{'Merge(ms)':<15} {'Quick(ms)':<15}"
    )
    print("=" * 80)

    for name, data in datasets.items():
        insertion_time = measure_time(insertion_sort, data)
        merge_time = measure_time(merge_sort, data)
        quick_time = measure_time(quick_sort, data)

        print(
            f"{name:<20} "
            f"{insertion_time:<18.3f} "
            f"{merge_time:<15.3f} "
            f"{quick_time:<15.3f}"
        )



# Main Function


def main():
    correctness_check()
    run_experiments()


if __name__ == "__main__":
    main()