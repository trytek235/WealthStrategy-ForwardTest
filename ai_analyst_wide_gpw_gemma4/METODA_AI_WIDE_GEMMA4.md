# Analityk Fundamentalny AI (Gemma4 E4B) - Cale Plynne GPW (> SMA200) (EX_ANTE)

*Data rejestracji specyfikacji: 2026-12-17 (rownolegly pojedynek 1:1 z Qwen3.5 9B przed zebraniem pierwszej stopy zwrotu na zywo)*

## 1. Cel i Niezaleznosc
`AI_ANALYST_WIDE_GPW_GEMMA4_MONTHLY_BUF5` jest rownoleglym wariantem badawczym (*Shadow Forward-Test*), ktory w 100% powtarza lejek ilosciowy `AI_ANALYST_WIDE_GPW_MONTHLY_BUF5` na calym plynnym GPW, ale w warstwie LLM zastepuje `qwen3.5:9b` lokalnym modelem **`gemma4:e4b`** (CUDA). Dziala w **100% bez sentymentu zewnetrznego** i jest zapisywany wylacznie **EX_ANTE** w lancuchu SHA-256 (`ledger.jsonl`).

## 2. Lejek Selekcji na Calym GPW
1. **Filtr plynnosci:** wszystkie spolki GPW (`data/daily/pl/wse stocks/`) o medianie obrotu 20d `>= 100 000 PLN` (min. 10 aktywnych sesji) i kursie `>= 1.00 PLN`.
2. **Bezpiecznik trendu (`SMA200`):** kurs zamkniecia `>= SMA200` (dla krotszej historii `>= SMA60`).
3. **Etap 1 (Quant Screening):** deterministyczny `quant_fund_score` (0-100) ze sprawozdan kwartalnych (`yfinance` / Stooq), rejestru shortow KNF i przeplywow wolumenu.
4. **Etap 2 (Gemma4 E4B CUDA):** ta sama najlepsza **30-tka fundamentalna** przechodzi ocene jakosciowa przez lokalny model `gemma4:e4b` + `AI Red-Flag Veto`.

## 3. Zarzadzanie Portfelem
- `final_score = 0.50 * quant_fund_score + 0.50 * ai_score - 0.15 * knf_penalty`.
- Koszyk **TOP 3** (rowne wagi), **bufor utrzymania TOP 5**, przeglad miesieczny, wykonanie **T+1 Close**, koszty `0.15%` oraz `0.50%`.

Weryfikacja lancucha: `python verify_ai_wide_gemma4.py`
