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

L'output può essere visualizzato nella GUI o esportato in PDF.

### Installazione dipendenze

```bash
pip install -r requirements.txt
```

### Creazione eseguibile standalone

Per creare un eseguibile che non richiede Python installato sui PC target:

1. Installa PyInstaller:
   ```bash
   pip install pyinstaller
   ```

2. Crea l'eseguibile:
   ```bash
   pyinstaller --onefile --hidden-import=tkinter --hidden-import=tkinter.filedialog --hidden-import=tkinter.messagebox --hidden-import=tkinter.scrolledtext breakfast_table_aggregator.py
   ```

   - `--onefile`: crea un singolo file eseguibile
   - `--hidden-import`: include moduli tkinter necessari

   L'eseguibile sarà nella cartella `dist/`.

3. Alternativamente, usa lo script di build:
   ```bash
   ./build_standalone.sh
   ```

**Nota**: L'eseguibile è specifico per l'OS e architettura dove è creato (es. Linux x64). Per altri OS, builda su quel sistema. Una volta creato, può essere copiato e eseguito su PC simili senza installare Python o dipendenze.

### Esempio di esecuzione

Esegui il programma in modalità GUI:

```bash
python breakfast_table_aggregator.py
```

Oppure usa ancora la modalità terminale con un file di input:

```bash
python breakfast_table_aggregator.py sample_input.csv
```

Per esportare direttamente in PDF dalla CLI:

```bash
python breakfast_table_aggregator.py sample_input.csv --output-pdf output.pdf
```

### File principali

- `breakfast_table_aggregator.py`: script di aggregazione con interfaccia grafica Tkinter
- `sample_input.csv`: esempio di dati in ingresso
- `requirements.txt`: dipendenze per leggere Excel e PDF
- `build_standalone.sh`: script per creare l'eseguibile standalone
