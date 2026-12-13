def rod_cutting(prices, n):
    """
    Problema del taglio delle aste risolto con programmazione dinamica.
    prices: lista dei prezzi per ogni lunghezza
    n: lunghezza dell'asta
    Restituisce il valore massimo ottenibile.
    """
    dp = [0] * (n + 1)
    for i in range(1, n + 1):
        max_val = float('-inf')
        for j in range(i):
            max_val = max(max_val, prices[j] + dp[i - j - 1])
        dp[i] = max_val
    return dp[n]

# Esempio di utilizzo
prices = [1, 5, 8, 9, 10, 17, 17, 20]
n = 8
max_value = rod_cutting(prices, n)
print(max_value)