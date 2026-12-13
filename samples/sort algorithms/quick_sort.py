def quick_sort(arr):
    """
    Quick Sort: divide et impera, sceglie un pivot e partiziona l'array.
    Complessità media: O(n log n), peggiore: O(n^2)
    """
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quick_sort(left) + middle + quick_sort(right)

result = quick_sort([3, 6, 8, 10, 1, 2, 1])
print(result)