
import timeit
import random

def insertion_sort(arr):
    n = len(arr)
    for i in range(1, n):
        key = arr[i]
        j = i - 1
        while j >= 0 and key < arr[j]:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr

def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    merged = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged

def timsort_wrapper(arr):
    arr.sort()
    return arr

def generate_data(n):
    random_data = [random.randint(0, n) for _ in range(n)]
    sorted_data = sorted(random_data)
    reversed_data = sorted_data[::-1]
    return {
        "Random": random_data,
        "Sorted": sorted_data,
        "Reversed": reversed_data,
    }

def run_tests(n, num_runs=3):
    algorithms = {
        "Insertion Sort": insertion_sort,
        "Merge Sort": merge_sort,
        "Timsort (Python sort)": timsort_wrapper,
    }
    data_sets = generate_data(n)
    print(f"\nТестування на {n} елементах (середній час, сек)")
    print(f"{'Алгоритм':<22} | {'Random':<10} | {'Sorted':<10} | {'Reversed':<10}")
    print("-" * 60)
    for algo_name, algorithm in algorithms.items():
        times = []
        for data_name in ["Random", "Sorted", "Reversed"]:
            data = data_sets[data_name]
            stmt = lambda: algorithm(list(data))
            t = timeit.timeit(stmt, number=num_runs) / num_runs
            times.append(f"{t:.6f}")
        print(f"{algo_name:<22} | {times[0]:<10} | {times[1]:<10} | {times[2]:<10}")

if __name__ == "__main__":
    N = 5000  # Можна збільшити для потужного ПК
    run_tests(N)
    print("\nTimsort (вбудований у Python) значно швидший за ручні реалізації, особливо на відсортованих і майже відсортованих даних. Для практики завжди використовуйте sorted() або .sort().")
    
    