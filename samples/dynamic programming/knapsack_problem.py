def knapsack(weights, values, capacity):
    """
    Problema dello zaino (0/1 Knapsack) risolto con programmazione dinamica.
    weights: lista dei pesi degli oggetti
    values: lista dei valori degli oggetti
    capacity: capacità massima dello zaino
    Restituisce il valore massimo ottenibile.
    """
    n = len(weights)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
      for w in range(1, capacity + 1):
          if weights[i - 1] <= w:
            dp[i][w] = max(dp[i-1][w], dp[i-1][w - weights[i-1]] + values[i-1])
          else:
            dp[i][w] = dp[i-1][w]
    return dp[n][capacity]

weights = [10, 20, 30]
values = [60, 100, 120]
capacity = 50
max_value = knapsack(weights, values, capacity)
print(max_value)