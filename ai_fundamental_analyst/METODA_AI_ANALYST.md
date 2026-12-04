# Analityk Fundamentalny AI (CUDA Qwen3.5 9B) — Metodologia Shadow Forward-Test (EX_ANTE)

*Data rejestracji specyfikacji: 2026-12-04 (przed zebraniem pierwszej stopy zwrotu na zywo)*

## 1. Cel i Niezaleznosc
`AI_ANALYST_FUNDAMENTAL_MONTHLY_BUF5` to niezalezny wariant testowy (*Shadow Forward-Test*), w ktorym lokalny model AI pelni role analityka fundamentalnego *buy-side*. Strategia dziala w **100% bez sentymentu spolecznosciowego** i jest rejestrowana wylacznie **EX_ANTE** w lancuchu SHA-256 (`ledger.jsonl`).

## 2. Uniwersum i Zrodla Danych
- **Pula startowa:** TOP 30 najbardziej plynnych spolek GPW wg momentum 90d (mediana obrotu 20d `>= 100 000 PLN`, kurs `>= 1.00 PLN`).
- **Sprawozdania finansowe:** kwartalny rachunek wynikow, przeplywy pieniezne (OCF/FCF) i bilans (`yfinance` `<TICKER>.WA`, fallback Stooq `PE/PB`), w tym dynamika przychodow i zyskow r/r, marze operacyjne/netto, ROE, dlug netto / kapital, `EV/EBITDA` oraz `Trailing/Forward P/E`.
- **Zdarzenia korporacyjne:** ESPI/EBI (45d), rekomendacje domow maklerskich (120d) i DM BOS, transakcje insiderow MAR Art. 19 / Art. 69, rejestr krotkich pozycji KNF (`>= 0.5%`) oraz instytucjonalne przeplywy wolumenu.

## 3. Punktacja Dwuwarstwowa (skala 0–100)
1. **`quant_fund_score` (50%):** deterministyczny model punktowy z 5 blokow: Wzrost (25%), Rentownosc (25%), Bilans i Gotowka FCF (20%), Wycena (15%), Trend i Zdarzenia (15%).
2. **`ai_score` (50%):** ocena jakosciowa lokalnego modelu `qwen3.5:9b` (`temperature=0`, uruchamiana lokalnie na GPU CUDA RTX 2060 SUPER), weryfikujaca spojnosc wzrostu z gotowka, ryzyko bilansowe/regulacyjne oraz teze inwestycyjna.
3. **Korekta shortow KNF & AI Red-Flag Veto:** kara za pozycje krotkie KNF oraz blokada wejscia przy powaznym fundamentalnym lub regulacyjnym zagrozeniu z ESPI/sprawozdan.

## 4. Zarzadzanie Portfelem
- Koszyk **TOP 3** (rowne wagi), **bufor utrzymania TOP 5**, przeglad na ostatniej sesji miesiaca, wykonanie **T+1 Close**, raportowane koszty jednostronne `0.15%` i `0.50%`.

Weryfikacja lancucha: `python verify_ai_analyst.py`
