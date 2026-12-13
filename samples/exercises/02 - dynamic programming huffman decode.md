# Esercizio decodifica di Huffman

Implementa la decodifica di un messaggio codificato in binario utilizzando l'algoritmo di Huffman.

La risposta dovrà coprire i seguenti punti:
1. Requisiti
2. Strutture dati
3. Motivazioni
4. Prestazioni
5. Aggiornamenti
6. Pseudocodice

## 1. Requisiti
- Input: un messagio codificato in binario (string di 0 e 1) utilizzando l'algoritmo di Huffman
- Output: il messaggio decodificato (stringa)
- Input aggiuntivo: l'albero di Huffman utilizzato per la codifica (radice dell'albero)

## 2. Strutture dati
Albero di Huffman: struttura ad albero binario in cui ogni foglia rappresenta il simbolo originale del messaggio e ogni nodo interno rappresenta la somma delle frequenze dei suoi figli.

## 3. Motivazioni
L'algoritmo utilizza un albero binario con il supporto alle frequenze dei caratteri per decodificare il messaggio. Per poterlo fare bisogna sapere qual è il set o l'alfabeto di riferimento con le sue frequenze associate.
Per decodificare il messaggio viene navigato l'albero andando a sinistra per ogni 0 trovato e a destra per ogni 1 trovato, fino a che non viene raggiunta una foglia, essa conterrà il simbolo/carattere originario da inserire nel messaggio decodificato, per il carattere successivo verrà eseguito nuovamente lo stesso procedimento a partire dalla radice dell'albero.

## 4. Prestazioni
La complessità temporale della decodifica è O(n), dove n è la lunghezza del messaggio codificato, poiché ogni bit viene processato una sola volta.
La complessità spaziale è O(m), dove m è il numero di nodi nell'albero di Huffman, necessario per memorizzare la struttura dell'albero.

## 5. Aggiornamenti
L'albero di Huffman non viene modificato durante la decodifica, quindi non ci sono aggiornamenti da effettuare sulla struttura dati.

## 6. Pseudocodice

```text
Input: messaggio_codificato (stringa di 0 e 1), radice_albero (nodo)
Output: messaggio_decodificato (stringa)

Funzione decodifica_huffman(messaggio_codificato, radice_albero):
    decodificato = ""
    nodo_corrente = radice_albero

    per ogni c in messaggio_codificato:
        se c == '0':
            nodo_corrente = nodo_corrente.sinistro
        altrimenti:
            nodo_corrente = nodo_corrente.destro

        se nodo_corrente è una foglia:
            decodificato += nodo_corrente.simbolo
            nodo_corrente = radice_albero

    ritorna decodificato
```
