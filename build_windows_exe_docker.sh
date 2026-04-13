#!/bin/bash
# Script per creare .exe Windows usando Docker + Wine su Linux

echo "Building Windows .exe using Docker and Wine..."

# Assicurati che la directory dist esista
mkdir -p dist

# Esegui PyInstaller in un container Docker con Wine
docker run --rm -v $(pwd):/workspace scottyhardy/docker-wine:latest bash -c "
cd /workspace

# Scarica installer Python per Windows
wget -q https://www.python.org/ftp/python/3.11.5/python-3.11.5-amd64.exe

# Installa Python silenziosamente
wine python-3.11.5-amd64.exe /quiet InstallAllUsers=1 PrependPath=1

# Installa dipendenze
wine python -m pip install --upgrade pip
wine python -m pip install -r requirements.txt
wine python -m pip install pyinstaller

# Build .exe
wine pyinstaller --onefile \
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

# Copia .exe nella directory host
cp dist/breakfast_table_aggregator.exe /workspace/dist/
"

echo "Build completato. .exe creato in dist/breakfast_table_aggregator.exe"
echo "Ora esegui ./build_standalone.sh per pacchettizzare."