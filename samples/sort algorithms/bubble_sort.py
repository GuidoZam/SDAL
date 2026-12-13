def bubble_sort(arr):
  n = len(arr)
  for i in range(n):
    for j in range(0, n-i-1):
      if arr[j] > arr[j + 1]:
        arr[j], arr[j+1] = arr[j+1], arr[j]
  return arr

array = [25, 2, 9, 1, 5, 6, 3, 56, 34, 12, 7]
sorted_array = bubble_sort(array)
print(sorted_array)