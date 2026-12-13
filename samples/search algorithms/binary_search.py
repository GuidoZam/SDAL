# array must be sorted for binary search to work correctly
def binary_search(arr, target):
  mid = len(arr) // 2
  if len(arr) == 0:
    return -1
  if arr[mid] == target:
    return mid
  elif arr[mid] < target:
    result = binary_search(arr[mid + 1:], target)
    return mid + 1 + result if result != -1 else -1
  else:
    return binary_search(arr[:mid], target)

array = [1, 2, 3, 4, 5, 10, 12, 45]
target = 5
result = binary_search(array, target)
print(result)
