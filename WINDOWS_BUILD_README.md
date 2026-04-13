# Workflow per creare .exe Windows da Linux

## Passo 1: Prepara i file per Windows
Copia questi file su un PC Windows:
- breakfast_table_aggregator.py
- requirements.txt
- sample_input.csv

## Passo 2: Build su Windows
Apri cmd su Windows ed esegui:
```
pip install -r requirements.txt
pip install pyinstaller
pyinstaller --onefile --hidden-import=tkinter --hidden-import=tkinter.filedialog --hidden-import=tkinter.messagebox --hidden-import=tkinter.scrolledtext --hidden-import=fpdf --hidden-import=pandas --hidden-import=pdfplumber --hidden-import=openpyxl --hidden-import=xlrd --hidden-import=collections --hidden-import=re --hidden-import=csv --hidden-import=pathlib breakfast_table_aggregator.py
```

L'opzione `--onefile` crea un singolo file .exe che include tutto: l'interprete Python, le dipendenze e il codice. Non richiede installazioni aggiuntive su Windows - è completamente standalone e non scarica nulla.

## Passo 3: Copia .exe su Linux
Copia `dist\breakfast_table_aggregator.exe` dal PC Windows alla cartella `dist/` su Linux.

## Passo 4: Packaging su Linux
Su Linux, esegui:
```
./build_standalone.sh
```

Questo crea `dist/breakfast_table_aggregator_windows.zip` pronto per distribuzione su Windows.
