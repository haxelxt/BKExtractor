#!/bin/bash
# Script per creare eseguibile Linux standalone

echo "Building Linux executable..."

# Verifica dipendenze
python3 -c "import fpdf, pandas, pdfplumber, openpyxl, xlrd; print('Tutte le dipendenze disponibili')" || {
    echo "Installazione dipendenze..."
    pip install -r requirements.txt
}

# Installa PyInstaller se non presente
pip install pyinstaller

# Crea directory dist se non esiste
mkdir -p dist

# Build eseguibile Linux
echo "Building with PyInstaller..."
pyinstaller --onedir \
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

if [ -d "dist/breakfast_table_aggregator" ]; then
    echo "✓ Applicazione creata: dist/breakfast_table_aggregator/"
    echo "Utilizzo:"
    echo "  ./dist/breakfast_table_aggregator/breakfast_table_aggregator sample_input.csv"
    echo "  oppure modalità GUI:"
    echo "  ./dist/breakfast_table_aggregator/breakfast_table_aggregator"
    
    # Crea script wrapper
    cat > dist/breakfast_table_aggregator.sh << 'EOF'
#!/bin/bash
DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
exec "$DIR/breakfast_table_aggregator/breakfast_table_aggregator" "$@"
EOF
    chmod +x dist/breakfast_table_aggregator.sh
    echo ""
    echo "✓ Script wrapper creato: ./dist/breakfast_table_aggregator.sh"
    echo "Puoi anche eseguire: ./dist/breakfast_table_aggregator.sh sample_input.csv"
else
    echo "✗ Errore nella creazione dell'applicazione"
    exit 1
fi
