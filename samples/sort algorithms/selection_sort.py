def selection_sort(arr):
    """
    Selection Sort: trova l'elemento minimo e lo scambia con l'inizio dell'array.
    Complessità: O(n^2) in tutti i casi
    """
    n = len(arr)
    for i in range(n):
        min_idx = i
        for j in range(i+1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr

arr = [64, 25, 12, 22, 11]
sorted_arr = selection_sort(arr)
print(sorted_arr)