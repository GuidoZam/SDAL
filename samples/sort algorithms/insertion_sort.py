def insertion_sort(arr):
  for i in range(1, len(arr)):
    key = arr[i]
    j = i - 1
    while j >= 0 and arr[j] > key:
      arr[j + 1] = arr[j]
      j = j-1
    arr[j + 1] = key
  return arr

array = [25, 2, 9, 1, 5, 6, 3, 56, 34, 12, 7]
sorted_array = insertion_sort(array)
print(sorted_array)