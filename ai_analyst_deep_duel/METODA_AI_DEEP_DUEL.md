# Pojedynek Glebokiej Analizy AI - Gemma4 12B vs Qwen3.5 9B (think=True) (EX_ANTE)

*Data rejestracji specyfikacji: 2026-12-28 (rownolegly pojedynek 1:1 na calym plynnym GPW > SMA200)*

## 1. Cel i Niezaleznosc
Zestaw badawczy *AI Deep Duel* uruchamia dwa niezalezne portfele Shadow Forward-Test na identycznym lejku fundamentalno-ilosciowym co `AI_ANALYST_WIDE_GPW_MONTHLY_BUF5` (`qwen3.5:9b`, `think=False`) oraz `AI_ANALYST_WIDE_GPW_GEMMA4_MONTHLY_BUF5` (`gemma4:e4b`):
1. **`AI_DEEP_GEMMA4_12B_MONTHLY_BUF5`** - wiekszy model **`gemma4:12b`** (`think=False`), przetestowanie przewagi wiekszej liczby parametrow na lokalnym GPU.
2. **`AI_DEEP_QWEN35_9B_THINK_MONTHLY_BUF5`** - model **`qwen3.5:9b`** z wlaczonym pelnym rozumowaniem **`think=True`** (chain-of-thought), przetestowanie przewagi glebszego rozumowania (test-time compute).

Obie strategie dzialaja w **100% bez sentymentu spolecznosciowego** i sa zapisywane wylacznie **EX_ANTE** w niezaleznym lancuchu SHA-256 (`ledger.jsonl`).

## 2. Lejek Selekcji na Calym GPW
1. **Filtr plynnosci:** wszystkie spolki GPW (`data/daily/pl/wse stocks/`) o medianie obrotu 20d `>= 100 000 PLN` (min. 10 aktywnych sesji) i kursie `>= 1.00 PLN`.
2. **Bezpiecznik trendu (`SMA200`):** kurs zamkniecia `>= SMA200` (dla krotszej historii `>= SMA60`).
3. **Etap 1 (Quant Screening):** deterministyczny `quant_fund_score` (0-100) ze sprawozdan kwartalnych (`yfinance` / Stooq), rejestru shortow KNF i przeplywow wolumenu.
4. **Etap 2 (Deep LLM):** ta sama najlepsza **30-tka fundamentalna** oceniana niezaleznie przez `gemma4:12b` oraz `qwen3.5:9b (think=True)` na tym samym prompcie buy-side + `AI Red-Flag Veto`.

## 3. Zarzadzanie Portfelem
- `final_score = 0.50 * quant_fund_score + 0.50 * ai_score - 0.15 * knf_penalty`.
- Koszyk **TOP 3** (rowne wagi), **bufor utrzymania TOP 5**, przeglad miesieczny, wykonanie **T+1 Close**, koszty `0.15%` oraz `0.50%`.
- Kazdy model ma calkowicie odizolowany rejestr `rf_verdicts` oraz wlasny cache wyrokow (7 dni / zmiana danych).

Weryfikacja lancucha: `python verify_ai_deep_duel.py`
