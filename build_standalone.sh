#!/bin/bash
# Script per creare l'eseguibile standalone

echo "Installazione dipendenze..."
pip install -r requirements.txt
pip install pyinstaller

echo "Creazione eseguibile..."
pyinstaller --onefile --hidden-import=tkinter --hidden-import=tkinter.filedialog --hidden-import=tkinter.messagebox --hidden-import=tkinter.scrolledtext --hidden-import=fpdf breakfast_table_aggregator.py

echo "Eseguibile creato in dist/breakfast_table_aggregator"
echo "Puoi copiarlo su altri PC compatibili (stessa architettura e OS)."
