# Workflow per creare .exe Windows da Linux usando Docker + Wine

Poiché sei su Linux senza accesso a Wine, usa Docker per simulare un ambiente Windows.

## Prerequisiti
- Docker installato e funzionante su Linux.

## Passo 1: Rendi eseguibile lo script
```
chmod +x build_windows_exe_docker.sh
```

## Passo 2: Esegui la build
```
./build_windows_exe_docker.sh
```
Questo scarica un'immagine Docker con Wine, installa Python e le dipendenze, e costruisce il .exe. Potrebbe richiedere alcuni minuti.

## Passo 3: Verifica
Il .exe sarà in `dist/breakfast_table_aggregator.exe`.

## Passo 4: Packaging
```
./build_standalone.sh
```
Crea `dist/breakfast_table_aggregator_windows.zip` pronto per distribuzione.

L'opzione `--onefile` crea un singolo file .exe che include tutto: l'interprete Python, le dipendenze e il codice. Non richiede installazioni aggiuntive su Windows - è completamente standalone e non scarica nulla.
