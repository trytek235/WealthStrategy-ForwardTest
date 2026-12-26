# USA Polroczna NYSE (PURE vs ANALYST) - EX_ANTE Forward-Test

*Wersja specyfikacji: usa_semiannual_v1.0 (utworzono 2026-12-26 przed sygnalem H1 2027 z dnia 2026-12-31)*

## 1. Dwa rownolegle warianty strategii
1. **`USA_SEMI_PURE_TOP3`:**
   - Zrodlo: TOP 1500 najplynniejszych spolek NYSE z `nyse_all.parquet` (czyste NYSE, zgodne z `NyseV100_Optimized.py`).
   - Uniwersum biezace: **TOP 450** wg sredniego dziennego obrotu dolarowego `mean(Close) * mean(Volume)` w ostatnim kwartale (od 1 pazdziernika dla H1, od 1 kwietnia dla H2; min. 30 sesji).
   - Ranking: **6-miesieczna stopa zwrotu** (`auto_adjust=True` Close od pierwszej sesji >= 6 mies. wczesniej do `signal_date`), limit `< +500%`, wylacznie akcje (`quoteType == "EQUITY"`).
   - Koszyk: **TOP 3** o rownych wagach (1/3 kazda).

2. **`USA_SEMI_ANALYST_TOP3`:**
   - Identyczne uniwersum TOP 450 i identyczny ranking momentum 6M (`< +500%`, `EQUITY`).
   - Dodatkowy filtr konsensusu Wall Street (Yahoo Finance `Ticker.info`):
     - `recommendationMean <= 1.60` (silne Buy / Strong Buy),
     - `numberOfAnalystOpinions >= 10`,
     - `revenueGrowth > 0` (lub brak pola `None`).
   - Sprawdzanych jest kolejno top 30 kandydatow (jesli mniej niz 3 spelni warunek, rozszerzenie do top 60; jesli nadal < 3, zlagodzenie progu do `recommendationMean <= 2.20` z zapisem flagi `relaxed_filter=true`).
   - Koszyk: **TOP 3** o rownych wagach (1/3 kazda).

## 2. Harmonogram, egzekucja i koszty
- **Sygnal:** zamkniecie ostatniej sesji polrocza NYSE (czerwiec / grudzien; pierwszy sygnal EX_ANTE: `2026-12-31` dla cyklu `2027-H1`).
- **Egzekucja:** zamkniecie kolejnej sesji NYSE (**T+1 Close**, dla `2027-H1`: `2027-01-04`).
- **Koszty transakcyjne:** `0.10%` one-way (netto), rownolegle sledzony portfel brutto (`0%`).
- **Benchmarki:** `^GSPC` (S&P 500) i `^IXIC` (Nasdaq Composite).

## 3. Weryfikacja kryptograficzna
Niezmienny lancuch SHA-256 w `ledger.jsonl` mozna sprawdzic komenda:
```bash
python verify_usa_semiannual.py
```
