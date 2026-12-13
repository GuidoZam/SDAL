def heap_sort(arr):
  def heapify(arr, n, i):
    largest = i
    left = 2 * i + 1
    right = 2 * i + 2
    if left < n and arr[left] > arr[largest]:
      largest = left
    if right < n and arr[right] > arr[largest]:
      largest = right
    if largest != i:
      arr[i], arr[largest] = arr[largest], arr[i]
      heapify(arr, n, largest)
    
  n = len(arr)
  # Costruzione dell'heap
  # Per i da n/2 fino a 1 con passo -1
  for i in range(n // 2 - 1, -1, -1):
    heapify(arr, n, i)
  
  # Estrazione degli elementi dall'heap uno alla volta
  # Per i da n fino a 2 con passo -1
  for i in range(n - 1, 0, -1):
    # Sposta la radice alla fine
    arr[0], arr[i] = arr[i], arr[0]
    # Chiama heapify sull'heap ridotto
    heapify(arr, i, 0)

array = [10, 4, 12, 3, 5, 1, 45, 2]
heap_sort(array)
print(array)