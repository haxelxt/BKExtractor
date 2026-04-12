#!/usr/bin/env python3
import argparse
import csv
import re
import sys
import tkinter as tk
from collections import Counter, defaultdict
from pathlib import Path
from tkinter import filedialog, messagebox, scrolledtext

try:
    import pdfplumber
except ImportError:
    pdfplumber = None

try:
    import pandas as pd
except ImportError:
    pd = None

TIME_SLOTS = [
    "7:00-8:00",
    "8:00-9:00",
    "9:00-10:00",
    "10:00-11:00",
    "unknown",
]

TIME_RANGE_PATTERNS = [
    re.compile(r"(\d{1,2}[:h]?\d{0,2})\s*[-–]\s*(\d{1,2}[:h]?\d{0,2})"),
    re.compile(r"(\d{1,2}[:h]\d{2})"),
]

SLOT_MAP = {
    "7": "7:00-8:00",
    "07": "7:00-8:00",
    "8": "8:00-9:00",
    "08": "8:00-9:00",
    "9": "9:00-10:00",
    "09": "9:00-10:00",
    "10": "10:00-11:00",
}

ROOM_NUMBER_RE = re.compile(r"\b(\d{2,4})\b")


def clean_time_token(token: str) -> str:
    token = token.replace("h", ":").replace("H", ":")
    token = token.strip()
    if ":" not in token and token.isdigit():
        return f"{int(token):02}:00"
    if ":" in token:
        parts = token.split(":")
        hour = int(parts[0])
        minute = int(parts[1]) if len(parts) > 1 and parts[1].isdigit() else 0
        return f"{hour:02}:{minute:02}"
    return token


def parse_time_slot(text: str) -> str:
    if not text:
        return "unknown"
    text = text.lower()
    for m in TIME_RANGE_PATTERNS:
        match = m.search(text)
        if match:
            start = clean_time_token(match.group(1))
            end = clean_time_token(match.group(2)) if match.lastindex > 1 and match.group(2) else None
            if end:
                if start.startswith("07") or start.startswith("7:"):
                    return "7:00-8:00"
                if start.startswith("08") or start.startswith("8:"):
                    return "8:00-9:00"
                if start.startswith("09") or start.startswith("9:"):
                    return "9:00-10:00"
                if start.startswith("10"):
                    return "10:00-11:00"
                return "unknown"
            if start:
                hour = start.split(":")[0]
                return SLOT_MAP.get(hour, "unknown")
    for hour, slot in SLOT_MAP.items():
        if hour in text:
            return slot
    return "unknown"


def parse_rooms(text: str) -> list[str]:
    if not text:
        return []
    numbers = ROOM_NUMBER_RE.findall(text)
    return list(dict.fromkeys(numbers))


def format_slot_summary(slot: str, sizes: Counter[int]) -> str:
    parts = []
    for size, count in sorted(sizes.items(), reverse=True):
        parts.append(f"{count}x{size}" if count > 1 else f"1 tavolo da {size}")
    return f"{slot}: {', '.join(parts)}" if parts else f"{slot}: nessun tavolo"


def load_rows(path: Path) -> list[dict[str, str]]:
    ext = path.suffix.lower()
    if ext == ".csv":
        return load_csv(path)
    if ext in {".xlsx", ".xls"}:
        return load_excel(path)
    if ext == ".pdf":
        return load_pdf(path)
    raise ValueError(f"Tipo di file non supportato: {ext}")


def load_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        return [row for row in reader]


def dataframe_to_rows(df) -> list[dict[str, str]]:
    col_map = {}
    for col in df.columns:
        low = str(col).strip().lower()
        if "sist" in low or "room" in low or "camera" in low or "stanza" in low:
            col_map[col] = "Sist"
        elif "pax" in low:
            col_map[col] = "pax"
        elif "note" in low or "cucina" in low or "colazione" in low:
            col_map[col] = "note cucina"

    if "Sist" not in col_map.values() or "pax" not in col_map.values() or "note cucina" not in col_map.values():
        raise ValueError("Colonne richieste non trovate. Assicurati che il file contenga Sist, pax e note cucina.")

    df = df.rename(columns=col_map)
    rows = []
    for _, row in df.iterrows():
        rows.append({
            "Sist": str(row.get("Sist", "")).strip(),
            "pax": str(row.get("pax", "")).strip(),
            "note cucina": str(row.get("note cucina", "")).strip(),
        })
    return rows


def load_excel(path: Path) -> list[dict[str, str]]:
    if pd is None:
        raise ImportError("Per leggere file Excel serve pandas. Installa le dipendenze con 'pip install -r requirements.txt'.")
    df = pd.read_excel(path, engine="openpyxl" if path.suffix.lower() == ".xlsx" else None)
    return dataframe_to_rows(df)


def parse_pdf_line(line: str) -> dict[str, str] | None:
    line = line.strip()
    if not line:
        return None
    if re.search(r"\bSist\b", line, re.I) and re.search(r"\bpax\b", line, re.I):
        return None

    parts = re.split(r"\s{2,}|\t|;|,", line)
    parts = [p.strip() for p in parts if p.strip()]
    if len(parts) >= 3 and parts[1].isdigit():
        return {
            "Sist": parts[0],
            "pax": parts[1],
            "note cucina": " ".join(parts[2:]),
        }

    pax_match = re.search(r"(\d{1,2})\s*pax", line, re.I)
    if pax_match:
        pax = pax_match.group(1)
        prefix = line[: pax_match.start()].strip()
        rooms = parse_rooms(prefix)
        note = prefix
        if rooms:
            room_pattern = r"\b(?:" + "|".join(re.escape(room) for room in rooms) + r")\b"
            note = re.sub(room_pattern, "", prefix).strip()
        return {
            "Sist": " ".join(rooms) if rooms else prefix,
            "pax": pax,
            "note cucina": note,
        }

    numbers = re.findall(r"\b\d+\b", line)
    if len(numbers) >= 2 and int(numbers[-1]) <= 5:
        rooms = numbers[:-1]
        note = re.sub(r"\b" + re.escape(numbers[-1]) + r"\b", "", line, count=1).strip()
        return {
            "Sist": " ".join(rooms),
            "pax": numbers[-1],
            "note cucina": note,
        }

    return {
        "Sist": line,
        "pax": "0",
        "note cucina": "",
    }


def load_pdf(path: Path) -> list[dict[str, str]]:
    if pdfplumber is None:
        raise ImportError("Per leggere file PDF serve pdfplumber. Installa le dipendenze con 'pip install -r requirements.txt'.")
    with pdfplumber.open(path) as pdf:
        text = "\n".join(page.extract_text() or "" for page in pdf.pages)
    rows = []
    for line in text.splitlines():
        parsed = parse_pdf_line(line)
        if parsed:
            rows.append(parsed)
    return rows


def aggregate(rows: list[dict[str, str]]) -> dict[str, list[dict[str, str]]]:


def summarize(grouped: dict[str, list[dict[str, str]]]) -> str:
    lines = []
    for slot in TIME_SLOTS:
        entries = grouped.get(slot, [])
        if not entries:
            lines.append(f"{slot}: nessun tavolo")
            continue
        sizes = Counter(entry["pax"] for entry in entries)
        lines.append(format_slot_summary(slot, sizes))
        for entry in entries:
            rooms = ", ".join(entry["rooms"]) if entry["rooms"] else "(nessuna camera riconosciuta)"
            lines.append(f"  - camere: {rooms} | pax: {entry['pax']} | note: {entry['note']}")
        lines.append("")
    return "\n".join(lines)


def load_and_display(path: Path, output_widget: scrolledtext.ScrolledText, status_label: tk.Label) -> None:
    try:
        rows = load_rows(path)
    except Exception as exc:
        messagebox.showerror("Errore", f"Impossibile leggere il file: {exc}")
        return

    if not rows:
        messagebox.showwarning("Vuoto", "Il file selezionato non contiene righe.")
        return

    grouped = aggregate(rows)
    result = summarize(grouped)
    output_widget.config(state="normal")
    output_widget.delete("1.0", tk.END)
    output_widget.insert(tk.END, f"File: {path}\n\n")
    output_widget.insert(tk.END, result)
    output_widget.config(state="disabled")
    status_label.config(text=f"Caricato: {path.name}")


def open_file(output_widget: scrolledtext.ScrolledText, status_label: tk.Label) -> None:
    file_path = filedialog.askopenfilename(
        title="Seleziona file",
        filetypes=[("CSV files", "*.csv"), ("Excel files", "*.xlsx *.xls"), ("PDF files", "*.pdf"), ("All files", "*")],
    )
    if not file_path:
        return
    load_and_display(Path(file_path), output_widget, status_label)


def create_gui() -> None:
    root = tk.Tk()
    root.title("Breakfast Table Aggregator")
    root.geometry("800x600")

    frame = tk.Frame(root, padx=10, pady=10)
    frame.pack(fill=tk.BOTH, expand=True)

    header = tk.Label(frame, text="Aggregatore tavoli colazione", font=("Segoe UI", 16, "bold"))
    header.pack(anchor=tk.W)

    button_frame = tk.Frame(frame)
    button_frame.pack(fill=tk.X, pady=(10, 5))

    open_button = tk.Button(button_frame, text="Apri file", command=lambda: open_file(output_text, status_label))
    open_button.pack(side=tk.LEFT)

    status_label = tk.Label(button_frame, text="Nessun file caricato", anchor=tk.W)
    status_label.pack(side=tk.LEFT, padx=10)

    output_text = scrolledtext.ScrolledText(frame, wrap=tk.WORD, state="disabled", font=("Courier", 11))
    output_text.pack(fill=tk.BOTH, expand=True)

    info_label = tk.Label(frame, text="Supportato: CSV, Excel (.xlsx/.xls) e PDF. Le colonne riconosciute sono Sist, pax e note cucina.")
    info_label.pack(anchor=tk.W, pady=(5, 0))

    root.mainloop()


def main() -> None:
    if len(sys.argv) == 1:
        create_gui()
        return

    parser = argparse.ArgumentParser(description="Aggrega tavoli colazione per fasce orarie da un file CSV/Excel/PDF con Sist, pax e note cucina.")
    parser.add_argument("file", type=Path, help="Percorso al file di input (.csv/.xlsx/.xls/.pdf)")
    args = parser.parse_args()

    rows = load_rows(args.file)
    grouped = aggregate(rows)
    print(summarize(grouped))


if __name__ == "__main__":
    main()
