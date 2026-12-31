# Komitet 3 modeli AI (Gemini 4 Neon + Claude Opus 5.5 + DeepSeek V4 Pro) - EX_ANTE

*Data rejestracji specyfikacji: 2026-12-31 (po ukonczeniu 12-letniego backtestu PIT 2015-2026 na 1 728 obserwacjach, przed pierwsza egzekucja T+1 Close na otwarciu 2027)*

## 1. Architektura (100% parytet z backtestem `ai_veto_5y_fin_v1_2`, ZERO `yfinance`, ZERO ESPI/PDF)
1. **Uniwersum i wstepny przesiew (`QUALITY_MOM` TOP 12):** polskie dane kwartalne **BiznesRadar PIT** + dzienne **Stooq** (w tym banki i WIG20; mediana obrotu 20d `>= 100 000 PLN`, kurs `>= 0.50 PLN`, raport `<= 210` dni, brak aktywnego `rf_mech <= 90d`). Ranking: 50% momentum 6M + 50% jakosc PIT.
2. **Anonimizacja i tasowanie:** raz w miesiacu (ostatnia sesja miesiaca GPW + genesis) 12 spolek jest deterministycznie tasowanych (`seed = int(as_of)`) i kodowanych jako `SPOLKA_01..12` bez nazw, tickerow, dat kalendarzowych oraz bez `quality_mom_score`.
3. **Trzy niezalezne modele na identycznych danych kwartalnych `Q-3..Q0`:**
   - `gemini-4-neon-medium` (`agy.exe`),
   - `claude-opus-5-5` (`claude.exe`),
   - `deepseek-v4-pro` (API, `thinking=disabled`).
   Każdy zwraca `ai_score (0-100)`, `verdict`, `red_flag_veto` oraz `thesis`.

## 2. Trzy niezalezne warianty portfelowe (przeglad miesieczny, T+1 Close)
- **`AI_COM_2OF3_LT30_TOP5_BUF8`:** ranking `QUALITY_MOM`, odrzucenie spolki gdy `>= 2 z 3` dostepnych modeli ustawi `red_flag_veto=true` oraz `ai_score < 30` (fallback do pelnego `TOP 12` tylko gdyby zostalo `< 5` spolek), **TOP 5** (rowne wagi 20%), **bufor utrzymania TOP 8**.
- **`AI_COM_NEON_LT30_TOP5_BUF8`:** jak wyzej, ale filtr oparty wylacznie na `Gemini 4 Neon` (`red_flag_veto=true` oraz `ai_score < 30`).
- **`AI_COM_AVG2_ON_PURE_TOP5_BUF8`:** czysty ranking sredniej `(Opus + Neon) / 2` w puli `TOP 12 QM` (remis rozstrzyga `quality_mom_score`, potem ticker), **TOP 5**, **bufor TOP 8**.
- **Koszty:** realistyczny rebalans rowno-wazony z kosztem wylacznie od faktycznego obrotu (`0.00%`, `0.15%`, `0.50%` one-way).
- **W pozostale sesje miesiaca:** 0 wywolan LLM (tylko wykonanie `pending_order` T+1 Close i dzienna wycena NAV).

Weryfikacja lancucha: `python verify_ai_committee_3m.py`
