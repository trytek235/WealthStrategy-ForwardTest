# Konwikcja v3 Rolling 3x — Metodologia Shadow Forward-Test (EX_ANTE)

*Data rejestracji specyfikacji: 2026-12-04 (przed zebraniem pierwszej stopy zwrotu na zywo)*

## 1. Cel i Niezaleznosc
`5_V3_ROLLING_3X_MONTHLY_BUF5` jest niezaleznym wariantem rownoleglym (*Shadow Forward-Test*), zapisywanym wylacznie **EX_ANTE** w oddzielnym rejestrze `ledger.jsonl` (lancuch SHA-256). Nie modyfikuje zamrozonych rejestrow `konwikcja/`, `konwikcja_v2/`, `konwikcja_v3/` ani `nowe_strategie/`.

## 2. Uniwersum i Filtr Plynnosci
- Pula startowa: **TOP 30 Momentum 90-sesyjnego GPW** z filtrem plynnosci point-in-time:
  - mediana 20-sesyjnego obrotu na kalendarzu WIG `>= 100 000 PLN`,
  - cena zamkniecia `>= 1.00 PLN`.

## 3. Trzy Filary Punktacji (skala 0–100)
- **Filar P1 — Dynamiczny Wskaznik Konwikcji 3x (waga `55%`):**
  - Kazde zrodlo analityczne ma wage bazowa `1.0` z wykladniczym zanikiem czasowym (`half_life = 60 dni`) oraz wymogiem szerokiego konsensusu (`>= 3` unikalnych zrodel w ostatnich `90` dniach i `>= 3` wpisow w `365` dniach).
  - Scisle przyczynowa (bez look-ahead biasu) **premia `3.0x`** dla zrodel, ktore przed dniem decyzji zgromadzily `>= 5` zamknietych sygnalow 60-sesyjnych o trafnosci `>= 55%` wzgledem WIG (`+5 pp`).
  - Brak sztywnej, recznie dobranej listy ekspertow — skladowe moga sie dynamicznie zmieniac w czasie.
- **Filar P2 — Twarde Sygnaly Rynkowe (waga `35%`):** ESPI/EBI (45d AI), rekomendacje maklerskie (120d) + DM BOS oraz insiderzy MAR Art. 19 / Art. 69.
- **Filar P3 — Ryzyko i Przeplywy (waga `10%`):** rejestr krotkiej sprzedazy KNF (`>= 0.5%`) oraz Radar Wielorybow GPW.
- `v3_score_roll3x = 0.55 * P1 + 0.35 * P2 + 0.10 * P3`, z podwojnym filtrem **Dual-Source Red-Flag Veto**.

## 4. Zarzadzanie Portfelem
- Koszyk **TOP 3** (rowne wagi), **bufor utrzymania TOP 5**, przeglad na ostatniej sesji miesiaca, wykonanie **T+1 Close**, raportowane koszty jednostronne `0.15%` oraz `0.50%`.

Weryfikacja lancucha: `python verify_v3_rolling.py`
