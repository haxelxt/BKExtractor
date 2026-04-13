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

Per creare eseguibili standalone, installa anche PyInstaller:
```bash
pip install pyinstaller
```

### Creazione eseguibile standalone

**Importante**: Poiché il progetto è su Linux, per creare un .exe funzionante su Windows, il build deve avvenire su un sistema Windows. Ecco il workflow:

#### Workflow: Build su Windows da Linux

1. **Copia i file su Windows**:
   - Copia `breakfast_table_aggregator.py`, `requirements.txt`, `sample_input.csv` su un PC Windows
   - Assicurati che Python sia installato su Windows

2. **Build su Windows**:
   ```cmd
   pip install -r requirements.txt
   pip install pyinstaller
   pyinstaller --onefile --hidden-import=tkinter --hidden-import=tkinter.filedialog --hidden-import=tkinter.messagebox --hidden-import=tkinter.scrolledtext --hidden-import=fpdf --hidden-import=pandas --hidden-import=pdfplumber --hidden-import=openpyxl --hidden-import=xlrd --hidden-import=collections --hidden-import=re --hidden-import=csv --hidden-import=pathlib breakfast_table_aggregator.py
   ```

3. **Copia .exe su Linux**:
   - Copia `dist\breakfast_table_aggregator.exe` dal PC Windows al sistema Linux

4. **Packaging su Linux**:
   ```bash
   ./build_standalone.sh
   ```
   Questo creerà `dist/breakfast_table_aggregator_windows.zip` contenente il .exe, README e sample.

#### Build su Linux (per sistemi Linux/Mac)
Se vuoi distribuire su Linux/Mac, usa:
```bash
./build_standalone.sh
```
Crea `dist/breakfast_table_aggregator_linux.tar.gz` con binario Linux.

#### Note importanti
- **Cross-platform**: Il codice Python funziona su Windows/Linux/Mac
- **Eseguibili specifici**: Ogni OS richiede build sul sistema target
- **Distribuzione**: Copia l'eseguibile (.exe su Windows, binario su Linux/Mac) sui PC target
- **Packaging su Linux**: Anche se buildi su Windows, puoi impacchettare il .exe su Linux in un installer o archivio

#### Packaging su Linux del .exe Windows
Workflow completo:

1. **Su Windows**: builda il .exe come sopra
2. **Copia su Linux**: sposta `breakfast_table_aggregator.exe` in `dist/`
3. **Su Linux**: esegui `./build_standalone.sh` per creare il ZIP

Il file `dist/breakfast_table_aggregator_windows.zip` può essere distribuito ed estratto su PC Windows.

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
- `build_standalone.sh`: script per creare pacchetti distribubili su Linux
- `WINDOWS_BUILD_README.md`: istruzioni per buildare .exe su Windows
