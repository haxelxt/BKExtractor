#!/bin/bash
# Script per creare pacchetti distribubili su Linux
# Per creare .exe Windows, copia il codice su Windows e usa PyInstaller lì

echo "Build per Linux - creazione binario standalone e pacchetto distribubile"
echo "Per .exe Windows: copia breakfast_table_aggregator.py su Windows, builda con PyInstaller, poi copia .exe qui"

echo "Build per Linux - creazione binario standalone e pacchetto distribubile"
echo "Per .exe Windows, usa PyInstaller su sistema Windows"

echo "Verifica dipendenze..."
python -c "import fpdf, pandas, pdfplumber, openpyxl, xlrd; print('Tutte le dipendenze disponibili')" || {
    echo "Installazione dipendenze..."
    pip install -r requirements.txt
}

echo "Creazione eseguibile..."
pyinstaller --onefile \
    --hidden-import=tkinter \
    --hidden-import=tkinter.filedialog \
    --hidden-import=tkinter.messagebox \
    --hidden-import=tkinter.scrolledtext \
    --hidden-import=fpdf \
    --hidden-import=pandas \
    --hidden-import=pdfplumber \
    --hidden-import=openpyxl \
    --hidden-import=xlrd \
    --hidden-import=collections \
    --hidden-import=re \
    --hidden-import=csv \
    --hidden-import=pathlib \
    breakfast_table_aggregator.py

echo "Impostazione permessi esecuzione..."
chmod +x dist/breakfast_table_aggregator

echo "Creazione pacchetto distribubile Linux..."
mkdir -p dist/package
cp dist/breakfast_table_aggregator dist/package/
cp README.md dist/package/
cp sample_input.csv dist/package/
cd dist
tar -czf breakfast_table_aggregator_linux.tar.gz package/
cd ..

echo "Pacchetto Linux creato: dist/breakfast_table_aggregator_linux.tar.gz"

# Se presente un .exe (copiato da Windows), crea anche pacchetto Windows
if [ -f "dist/breakfast_table_aggregator.exe" ]; then
    echo "Rilevato .exe Windows - creazione pacchetto Windows..."
    mkdir -p dist/package_win
    cp dist/breakfast_table_aggregator.exe dist/package_win/
    cp README.md dist/package_win/
    cp sample_input.csv dist/package_win/
    cd dist
    zip breakfast_table_aggregator_windows.zip -r package_win/
    cd ..
    echo "Pacchetto Windows creato: dist/breakfast_table_aggregator_windows.zip"
fi

echo "Contiene: eseguibile, README, sample CSV"
echo "Estrai e usa direttamente sui PC target."

echo "Test dell'eseguibile..."
./dist/breakfast_table_aggregator --help 2>/dev/null && echo "Eseguibile funzionante" || echo "Eseguibile creato (test limitato)"
