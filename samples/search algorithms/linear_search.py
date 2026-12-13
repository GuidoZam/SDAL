def linear_search(arr, target):
  for i in range(len(arr)):
    if arr[i] == target:
      return i
  return -1

array = [10, 4, 12, 3, 5, 1, 45, 2]
target = 5
result = linear_search(array, target)
print(result)