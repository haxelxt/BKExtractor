#!/bin/bash
# Script per creare eseguibile Linux wrapper

echo "Creating Linux executable wrapper..."

mkdir -p dist

# Copia lo script Python
cp breakfast_table_aggregator.py dist/breakfast_table_aggregator

# Modifica il file per renderlo direttamente eseguibile
# Cambia il shebang se necessario
sed -i '1s|^.*$|#!/usr/bin/env python3|' dist/breakfast_table_aggregator

# Rendi il file eseguibile
chmod +x dist/breakfast_table_aggregator

# Copia anche i file di supporto
cp requirements.txt dist/
cp sample_input.csv dist/

echo "✓ Eseguibile creato: dist/breakfast_table_aggregator"
echo ""
echo "Utilizzo:"
echo "  ./dist/breakfast_table_aggregator sample_input.csv"
echo "  oppure modalità GUI:"
echo "  ./dist/breakfast_table_aggregator"
echo ""
echo "Nota: questo è uno script wrapper Python. Richiede Python 3 installato nel sistema."
echo "Per distribuire su altri PC Linux, assicurati che Python 3 sia installato."
