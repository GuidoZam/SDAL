def lcs(X, Y):
    """
    Problema della sottosequenza comune più lunga risolto con programmazione dinamica.
    X: prima stringa
    Y: seconda stringa
    Restituisce la lunghezza della sottosequenza comune più lunga.
    """
    m = len(X)
    n = len(Y)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(m + 1):
        for j in range(n + 1):
            if i == 0 or j == 0:
                dp[i][j] = 0
            elif X[i - 1] == Y[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
    return dp[m][n]

# Esempio di utilizzo
X = "AGGTAB"
Y = "GXTXAYB"
print(lcs(X, Y))