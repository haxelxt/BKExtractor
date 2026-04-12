# BKExtractor

## Prototipo aggregazione colazione

Questo prototipo legge un file con le colonne `Sist`, `pax` e `note cucina` e genera un PDF con il numero di tavoli per fascia oraria (es. "7:00-8:00: 1x6, 1x3").

Supporta i seguenti formati:

- `CSV`
- `Excel` (`.xlsx`, `.xls`)
- `PDF`

L'output è sempre un file PDF.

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

### Test dell'output

Per verificare che l'output sia corretto, usa il sample fornito:

```bash
python breakfast_table_aggregator.py sample_input.csv
```

Questo genererà automaticamente un file `sample_input.pdf` con i risultati aggregati (solo numeri finali per fascia oraria, es. "7:00-8:00: 1x6, 1x3").

Se il PDF non viene creato, assicurati che le dipendenze siano installate e che non ci siano errori (il programma stamperà eventuali errori in console).

Per specificare un nome PDF diverso:

```bash
python breakfast_table_aggregator.py sample_input.csv --output-pdf risultati.pdf
```

Il PDF conterrà l'aggregazione dei tavoli per fascia oraria.

### File principali

- `breakfast_table_aggregator.py`: script di aggregazione con interfaccia grafica Tkinter
- `sample_input.csv`: esempio di dati in ingresso
- `requirements.txt`: dipendenze per leggere Excel e PDF
- `build_standalone.sh`: script per creare l'eseguibile standalone
