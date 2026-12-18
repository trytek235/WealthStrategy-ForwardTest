# Quant PIT TOP 10 (>=100 tys. zl/d) - EX_ANTE Forward-Test

*Data rejestracji specyfikacji: 2026-12-18 (przed pierwsza egzekucja T+1 Close)*

## 1. Zestaw strategii
1. **`QUALITY_MOM_TOP10_100K_MONTHLY_BUF15` (#21):** 50% momentum 6M + 50% jakosc fundamentalna PIT (`rev_yoy_q`, `ebit_margin_chg`, `fcf_to_assets`, `roe_ttm`, `-accruals_ratio`) + filtr Red-Flag Veto (`rf_mech` <= 90d).
2. **`WF_CLEAN7_RIDGE_TOP10_100K_MONTHLY_BUF15` (#22):** Walk-Forward `MonotonicRidge` (`l2=0.25`, wagi >= 0) na 7 najczystszych cechach PIT po korekcie Newey-Westa (`dist_52w_high`, `ebit_yoy_q`, `np_yoy_q`, `fcf_to_assets`, `fcf_yield`, `mom_6m`, `roe_ttm`) + filtr Red-Flag Veto.

## 2. Filtry uniwersum i zasady portfelowe
- **Plynnosc i cena:** mediana obrotu 20d >= `100 000 PLN` (min. 10 aktywnych sesji), kurs >= `0.50 PLN`, raport kwartalny BiznesRadar PIT nie starszy niz `210` dni.
- **Portfel:** TOP 10 (rowne wagi 10%), bufor utrzymania TOP 15 (utrzymujemy obecna pozycje jesli pozostaje w TOP 15 bez aktywnego Veto).
- **Harmonogram i egzekucja:** przeglad na zamknieciu ostatniej sesji miesiaca GPW, realizacja po kursie zamkniecia kolejnej sesji (**T+1 Close**), koszt **0.50%** one-way (raportowane rowniez brutto).
- **Wagi `WF_CLEAN7_RIDGE`:** zamrazane na caly rok kalendarzowy w `clean7_model_weights.json`, przetrenowywane wylacznie raz na rok na historycznych zamknietych oknach 3M.

Weryfikacja lancucha: `python verify_quant_pit_top10.py`
