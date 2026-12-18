# Konsensus >=2 Strategie (CAP 25%) - EX_ANTE Forward-Test

*Data rejestracji specyfikacji: 2026-12-18 (przed pierwsza egzekucja T+1 Close)*

## 1. Warianty strategii
1. **`CONS_2_OF_2_QM_CLEAN7_CAP25` (#23):** spolka musi znajdowac sie jednoczesnie w `QUALITY_MOM_TOP10 (>=100k)` ORAZ w `WF_CLEAN7_RIDGE_3M (>=100k)`.
2. **`CONS_2_OF_3_BOS8_QM_CLEAN7_CAP25` (#24):** spolka musi znajdowac sie w co najmniej **2 z 3** niezaleznych koszykow: `DM BOS TOP 8 (bufor 12)`, `QUALITY_MOM_TOP10 (>=100k)`, `WF_CLEAN7_RIDGE_3M (>=100k)`.

## 2. Alokacja, limit koncentracji i egzekucja
- **Wagi i limit ryzyka:** rowne wagi z twardym limitem **max 25% na jedna spolke** (`w = min(0.25, 1/N)`). Jesli w konsensusie sa mniej niz 4 spolki, nadwyzka zostaje w nieoprocentowanej gotowce (0%).
- **Harmonogram i egzekucja:** przeglad miesieczny na zamknieciu ostatniej sesji miesiaca GPW, realizacja po kursie zamkniecia kolejnej sesji (**T+1 Close**), koszt **0.50%** one-way (raportowane rowniez brutto).
- **Kotwica SHA-256:** niezmienny rejestr `ledger.jsonl` weryfikowany przez `python verify_consensus_2plus.py`.
