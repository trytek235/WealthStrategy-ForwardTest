# Analityk Fundamentalny AI — Cale Plynne GPW (> SMA200) (EX_ANTE)

*Data rejestracji specyfikacji: 2026-12-04 (przed zebraniem pierwszej stopy zwrotu na zywo)*

## 1. Cel i Niezaleznosc
`AI_ANALYST_WIDE_GPW_MONTHLY_BUF5` jest rownoleglym wariantem badawczym (*Shadow Forward-Test*), ktory w przeciwienstwie do wariantu na waskim TOP 30 Momentum przeszukuje **cale plynne GPW**. Dziala w **100% bez sentymentu zewnetrznego** i jest zapisywany wylacznie **EX_ANTE** w lancuchu SHA-256 (`ledger.jsonl`).

## 2. Lejek Selekcji na Calym GPW
1. **Filtr plynnosci:** wszystkie spolki GPW (`data/daily/pl/wse stocks/`) o medianie obrotu 20d `>= 100 000 PLN` (min. 10 aktywnych sesji) i kursie `>= 1.00 PLN`.
2. **Bezpiecznik trendu (`SMA200`):** kurs zamkniecia `>= SMA200` (dla krotszej historii `>= SMA60`) — chroni przed klasycznymi pulapkami wartosci w silnej bessie.
3. **Etap 1 (Quant Screening):** dla wszystkich spolek powyzej `SMA200` liczymy deterministyczny `quant_fund_score` (0–100) ze sprawozdan kwartalnych (`yfinance` / Stooq), rejestru shortow KNF i przeplywow wolumenu.
4. **Etap 2 (Qwen3.5 9B CUDA):** najlepsza **30-tka fundamentalna** z calego rynku przechodzi gleboka ocene jakosciowa przez lokalny model `qwen3.5:9b` (sprawozdania kwartalne, bilans, gotowka FCF, ESPI/rekomendacje/KNF) + `AI Red-Flag Veto`.

## 3. Zarzadzanie Portfelem
- `final_score = 0.50 * quant_fund_score + 0.50 * ai_score - 0.15 * knf_penalty`.
- Koszyk **TOP 3** (rowne wagi), **bufor utrzymania TOP 5**, przeglad miesieczny, wykonanie **T+1 Close**, koszty `0.15%` oraz `0.50%`.

Weryfikacja lancucha: `python verify_ai_wide_gpw.py`
