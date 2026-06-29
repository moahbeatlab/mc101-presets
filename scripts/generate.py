#!/usr/bin/env python3
"""Generate index.html from data files."""

import csv, json
from pathlib import Path

ROOT      = Path(__file__).parent.parent
CSV_FILE  = ROOT / "data/mc101_tones.csv"
JSON_FILE = ROOT / "data/mc101_curated.json"
OUT_FILE  = ROOT / "index.html"

CAT_CSV = {
    "synth_lead":  ["Synth Lead"],
    "synth_chord": ["Synth PolyKey", "Synth Brass"],
    "synth_seq":   ["Synth Seq/Pop", "Pulsating"],
    "pluck":       ["Plucked/Stroke", "Ac.Guitar", "E.Guitar"],
    "bass":        ["Synth Bass", "Ac.Bass", "E.Bass"],
    "pad":         ["Synth Pad/Str", "Synth Bellpad"],
    "keys":        ["E.Piano1", "E.Piano2", "Ac.Piano", "E.Grand Piano", "Clav", "Pop Piano"],
    "organs":      ["E.Organ", "Pipe Organ", "Reed Organ"],
    "vox":         ["Vox/Choir", "Scat"],
    "strings":     ["Ensemble Strings", "Solo Strings"],
    "hits":        ["Hit", "Synth Brass"],
    "sax":         ["Sax", "Flute", "Wind"],
}
CAT_LABELS = {
    "synth_lead":"Lead","synth_chord":"Chord","synth_seq":"Seq","pluck":"Pluck",
    "bass":"Bass","pad":"Pad","keys":"Keys","organs":"Organ","vox":"Vox",
    "strings":"Strings","hits":"Hits","sax":"Sax",
}
GENRE_LABELS = {"house":"House","90s":"90s","tech":"Tech","deep":"Deep"}

csv_to_cat = {c: ck for ck, cats in CAT_CSV.items() for c in cats}
tones_by_cat = {k: [] for k in CAT_CSV}
with open(CSV_FILE, newline="", encoding="utf-8") as f:
    for row in csv.reader(f):
        if len(row) < 4: continue
        bank = row[0].strip().replace("Bank ", "")
        ck   = csv_to_cat.get(row[3].strip())
        if ck:
            tones_by_cat[ck].append({"ref": f"{bank}-{row[1].strip()}", "name": row[2].strip()})

with open(JSON_FILE, encoding="utf-8") as f:
    curated = json.load(f)

payload = json.dumps({
    "genres":      list(GENRE_LABELS.keys()),
    "genreLabels": GENRE_LABELS,
    "cats":        list(CAT_CSV.keys()),
    "catLabels":   CAT_LABELS,
    "tones":       tones_by_cat,
    "curated":     curated,
}, ensure_ascii=False, separators=(',', ':'))

TEMPLATE = (Path(__file__).parent / "template.html").read_text(encoding="utf-8")
OUT_FILE.write_text(TEMPLATE.replace("__DATA__", payload), encoding="utf-8")
print(f"Generated {OUT_FILE} ({OUT_FILE.stat().st_size:,} bytes)")
