# BKExtractor

## Prototipo aggregazione colazione

Questo prototipo legge un file con le colonne `Sist`, `pax` e `note cucina` e restituisce il numero di tavoli per fascia oraria:

- `7:00-8:00`
- `8:00-9:00`
- `9:00-10:00`
- `10:00-11:00`

Supporta i seguenti formati:

- `CSV`
- `Excel` (`.xlsx`, `.xls`)
- `PDF`

### Installazione dipendenze

```bash
pip install -r requirements.txt
```

### Esempio di esecuzione

Esegui il programma in modalità GUI:

```bash
python breakfast_table_aggregator.py
```

Oppure usa ancora la modalità terminale con un file di input:

```bash
python breakfast_table_aggregator.py sample_input.csv
```

### File principali

- `breakfast_table_aggregator.py`: script di aggregazione con interfaccia grafica Tkinter
- `sample_input.csv`: esempio di dati in ingresso
- `requirements.txt`: dipendenze per leggere Excel e PDF
