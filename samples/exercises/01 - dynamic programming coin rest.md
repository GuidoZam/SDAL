# Problema del cambio delle monete

Implementa un algoritmo di programmazione dinamica per il problema del cambio delle monete, trovando il numero minimo di monete necessario per ottenere un certo importo.

La risposta dovrà coprire i seguenti punti:
1. Requisiti
2. Strutture dati
3. Motivazioni
4. Prestazioni
5. Aggiornamenti
6. Pseudocodice

## 1. Requisiti
- Input: un importo target (int positivo) e un insieme di valori (int positivi) delle monete disponibili
- Output: il numero minimo di monete necessario per ottenere l'importo target.

Nel caso in cui l'algoritmo non riesca a trovare una combinazione di monete che raggiunga l'importo target, dovrà restituire un valore indicativo (ad esempio -1).

## 2. Strutture dati
Una lista o array per memorizzare il numero minimo di monete necessario per ogni importo da 0 fino all'importo target.
La lista sarà inizializzata con valori impostati ad infinito (o un valore molto grande) per identificare le combinazioni non ancora vagliate e sarà impostato a 0 per l'importo 0, poiché non sono necessarie monete per ottenere un importo pari a zero.

## 3. Motivazioni
Utilizziamo una lista o un array per memorizzare i risultati dei sottoproblemi già risolti, evitando di dover ricalcolare più volte gli stessi risultati e migliorando così l'efficienza dell'algoritmo.

## 4. Prestazioni
La complessità temporale dell'algoritmo è O(n * m), dove n è l'importo target e m è il numero di monete disponibili.
La complessità spaziale è O(n) perché utilizziamo una lista di dimensione n+1 per memorizzare il numero minimo di monete necessario per ogni importo da 0 fino all'importo target.

## 5. Aggiornamenti
La lista dei risultati intermedi viene aggiornata iterativamente per ogni importo da 1 fino all'importo target, calcolando a ogni iterazione il numero minimo di monete necessario per ottenere quell'importo, basandosi sui risultati già calcolati in precedenza. 

## 6. Pseudocodice

```text
Input: importo_target (int), valori_monete (lista di int)
Output: numero minimo di monete necessario per ottenere l'importo target con la combinazione di monete utilizzate

Funzione cambio_minimo(importo_target, valori_monete):
  monete_usate = [float('inf')] * (importo_target + 1)
  monete_usate[0] = 0
  per ogni i in importo_target + 1
    per ogni moneta in valori_monete
      se i - moneta >= 0
        monete_usate[i] = min(monete_usate[i], monete_usate[i - moneta] + 1)
  se monete_usate[importo_target] == float('inf')
    ritorna -1
  altrimenti
    ritorna monete_usate[importo_target]
```

## 6.1 Esempio python

```python

def cambio_minimo(importo_target, valori_monete):
    monete_usate = [float('inf')] * (importo_target + 1)
    ultima_moneta = [None] * (importo_target + 1)

    monete_usate[0] = 0

    # Calcolo del numero minimo di monete
    for i in range(1, importo_target + 1):
        for moneta in valori_monete:
            if i - moneta >= 0:
                nuovo_minimo = monete_usate[i - moneta] + 1

                if nuovo_minimo < monete_usate[i]:
                    monete_usate[i] = nuovo_minimo
                    ultima_moneta[i] = moneta

    # Verifica se l'importo è raggiungibile
    if monete_usate[importo_target] == float('inf'):
        return -1, {}

    # Ricostruzione delle monete utilizzate
    monete_risultato = {}
    importo_corrente = importo_target

    while importo_corrente > 0:
        moneta = ultima_moneta[importo_corrente]
        monete_risultato[moneta] = monete_risultato.get(moneta, 0) + 1
        importo_corrente -= moneta

    return monete_usate[importo_target], monete_risultato

numero, dettaglio = cambio_minimo(18, [1, 2, 5])

print(numero)
print(dettaglio)
```