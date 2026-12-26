# -*- coding: utf-8 -*-
import json
import hashlib
import sys
from pathlib import Path

ledger_path = Path(__file__).resolve().parent / "ledger.jsonl"
if not ledger_path.exists():
    sys.exit("BLAD: brak ledger.jsonl")
prev = "GENESIS"
n = 0
for line in open(ledger_path, encoding="utf-8"):
    if not line.strip():
        continue
    e = json.loads(line)
    h = e.pop("entry_hash")
    if e.get("prev_hash") != prev:
        sys.exit(f"BLAD: zly prev_hash przy {e.get('as_of')} ({e.get('event_type')})")
    calc = hashlib.sha256(json.dumps(e, sort_keys=True, ensure_ascii=False).encode("utf-8")).hexdigest()
    if calc != h:
        sys.exit(f"BLAD: zly entry_hash przy {e.get('as_of')} ({e.get('event_type')})")
    prev = h
    n += 1
print(f"OK: {n} wpisow, lancuch spojny, ostatni hash {prev[:16]}")
