# AI v2 (BiznesRadar PIT + ESPI/PDF + Qwen3.5 9B Think) - EX_ANTE

*Data rejestracji specyfikacji: 2026-12-29 (po 4-kierunkowej ablacji PIT 2026, przed pierwsza egzekucja T+1 Close)*

## 1. Architektura (czysty podzial rol, ZERO `yfinance`)
1. **Warstwa liczbowa PIT:** pelne dane kwartalne **BiznesRadar PIT** + dzienne **Stooq** (w tym banki i WIG20, mediana obrotu 20d `>= 100 000 PLN`, kurs `>= 0.50 PLN`, raport nie starszy niz `210` dni). Spolki z aktywnym `rf_mech` (`<= 90d`) sa odrzucane mechanicznie.
2. **Wstepny przesiew (`QUALITY_MOM`):** TOP 15 spolek wg 50% momentum 6M + 50% jakosc PIT (`rev_yoy_q`, `ebit_margin_chg`, `fcf_to_assets`, `roe_ttm`, `-accruals_ratio`).
3. **Warstwa tekstowa i zdarzeniowa (PIT):** komunikaty ESPI z ostatnich `45` dni (`espi_archive.jsonl` + `espi_insiders_latest.json`), najnowsze streszczenie raportu okresowego PDF (`<= 120` dni z `radar_ledger.jsonl` / `audit/espi_pdf_backtest_4q/`) oraz rejestr krotkich pozycji KNF.
4. **Warstwa rozumujaca AI (`qwen3.5:9b`, `think=True`, bez kotwicy):** model NIE dostaje `quality_mom_score` ani rankingu quant; ocenia samodzielnie jakosc biznesu, gotowke, dynamike 4 ostatnich kwartalow oraz ryzyka z ESPI/PDF i KNF (`ai_score 0-100`, `verdict`, `red_flag_veto`).

## 2. Dwa niezalezne warianty portfelowe (przeglad miesieczny, T+1 Close)
- **`AI_V2_QM_ESPI_VETO_TOP5_BUF8`:** ranking `QUALITY_MOM` (bez `red_flag_veto`), **TOP 5** (rowne wagi), **bufor utrzymania TOP 8**; nowe wejscia wymagaja `ai_score > 70` (fallback bez progu tylko gdyby zabraklo do 5 spolek).
- **`AI_V2_THINK_ESPI_GT85_EW`:** wszystkie nie-zawetowane spolki z TOP 15 o **`ai_score > 85`** w rownych wagach (fallback TOP 3 nie-zawetowane gdy 0 spolek spelni prog).
- **Koszty:** realistyczny rebalans rowno-wazony z kosztem naliczanym wylacznie od faktycznej wartosci sprzedazy i kupna (`0.00%`, `0.15%`, `0.50%` one-way).

Weryfikacja lancucha: `python verify_ai_v2_espi_pit.py`
