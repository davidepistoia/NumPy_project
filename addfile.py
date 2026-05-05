#!/usr/bin/env python3
import sys
import shutil
import argparse
from datetime import datetime
from pathlib import Path
import numpy as np 

# Definizione di un tipo (dtype) per i dati del log in NumPy
# Utile se si volesse leggere l'intero log in un array in seguito
LOG_DTYPE = np.dtype([
    ('timestamp', 'U20'),     # Data e ora come stringa di 20 caratteri
    ('filename', 'U100'),    # Nome file come stringa di 100 caratteri
    ('size_bytes', np.uint64) # Dimensione in byte come intero non segnato a 64 bit
])


def get_destination_folder(filename: str) -> str:
    """
    Determina il nome della sottocartella di destinazione in base all'estensione del file.
    Ritorna 'other' se non c'è estensione.
    """
    file_path = Path(filename)
    ext = file_path.suffix.lower().lstrip('.')
    return ext if ext else "other"


def main():
    parser = argparse.ArgumentParser(
        description="Sposta un file dalla cartella 'files' alla sottocartella di competenza (basata sull'estensione) e registra l'azione."
    )
    parser.add_argument(
        "filename", 
        type=str, 
        help="Nome del file da spostare (es: 'documento.pdf')"
    )
    args = parser.parse_args()
    
    # Definizione dei percorsi con Pathlib
    BASE_DIR = Path(__file__).resolve().parent
    FILES_DIR = BASE_DIR / "files"
    RECAP_FILE = BASE_DIR / "recap.txt"
    source_path = FILES_DIR / args.filename

    # Controlla l'esistenza del file
    if not source_path.is_file():
        print(f"Errore: il file '{args.filename}' non esiste o non è un file valido in '{FILES_DIR}'.")
        sys.exit(1)
        
    # Usa NumPy per catturare la dimensione del file in modo esplicito come np.uint64
    try:
        size_bytes = np.uint64(source_path.stat().st_size)
    except Exception as e:
        print(f"Attenzione: Impossibile ottenere la dimensione del file. Usando 0. Errore: {e}")
        size_bytes = np.uint64(0)

    # Determina la destinazione e crea la cartella
    folder_name = get_destination_folder(args.filename)
    target_dir = FILES_DIR / folder_name 
    target_dir.mkdir(parents=True, exist_ok=True)
    target_path = target_dir / args.filename

    # Sposta il file
    try:
        shutil.move(source_path, target_path)
    except OSError as e:
        print(f"Errore nello spostamento del file '{args.filename}': {e}")
        sys.exit(1)

    # Aggiorna il recap includendo i dati NumPy
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    # Crea un array NumPy per la singola riga di log
    log_entry_np = np.array([(now, args.filename, size_bytes)], dtype=LOG_DTYPE)
    
    # Formatta la riga di output per il file di testo
    recap_entry = f"{log_entry_np['timestamp'][0]} | Spostato '{log_entry_np['filename'][0]}' | Dimensione: {log_entry_np['size_bytes'][0]} B in '{folder_name}/'\n"
    
    try:
        with open(RECAP_FILE, "a", encoding="utf-8") as f:
            f.write(recap_entry)
    except IOError as e:
        print(f"Errore nella scrittura del file di recap '{RECAP_FILE}': {e}")

    print(f"File '{args.filename}' spostato correttamente nella cartella '{folder_name}/'.")
    print(f"Log aggiornato: {RECAP_FILE.name}")


if __name__ == "__main__":
    main()
