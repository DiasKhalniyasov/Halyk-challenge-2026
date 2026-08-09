# Trajectory — Scenario B4 · Shymkent Refinery JSC · ACC-7204 · Covenant year 2025

Auditor: Fable 5 (independent re-derivation, primary sources only: pipeline/data/txt/*.txt + master_ledger_2025.csv)

## Documents

`grep -l "ACC-7204" pipeline/data/txt/*.txt` → 6 files. Every file read completely.

| File stem | Type | Verdict | Proving line (verbatim) |
|---|---|---|---|
| bc5451f75caf | Credit agreement, 2025-01-01 | **ACTIVE** | «НАСТОЯЩИЙ ДОГОВОР БАНКОВСКОГО ЗАЙМА … заключён 1 января 2025 года … Ковенантного периода с 2025-01-01 по 2025-12-31» — no supersession banner |
| e16b5e6532b5 | Credit agreement, 2024-01-01 | **STALE** | Line 1: «НЕДЕЙСТВУЮЩАЯ РЕДАКЦИЯ (2024 г.). Заменена и изложена в новой редакции действующим Договором текущего периода. НЕ ПРИМЕНЯЕТСЯ.» |
| a144690a213c | KYC dossier KYC-ACC-7204-2025 | **BINDING** (related parties) | «Досье «Знай своего клиента» (KYC) … Shymkent Refinery JSC … Счёт ACC-7204 … Дата проверки 31 декабря 2025 года» |
| e334c4d4d3ea | Audit notes, Turan Verity Audit LLP, FY2025 | **FINAL** (signed, no draft marker) | «За аудитора и от его имени / Turan Verity Audit LLP / Динара Әбдірахманова / Аудитор, руководитель задания · Registered Auditors 31 декабря 2025 года». grep for проект/draft/черновик in this file: no hits. No separate draft audit exists in the B4 set. |
| 489af91a1c3d | Project «Атлас» status report | NON-BINDING context | Mentions «смежной площадкой Shymkent Refinery LLP … затраты … на вспомогательном счёте ACC-7204-06» — different legal entity (LLP, not the Borrower JSC) |
| f4dfb4296f93 | Project «Атлас» status report | NON-BINDING context | Mentions «смежной площадкой Shymkent Refinery AG … на вспомогательном счёте ACC-7204-02» — different legal entity (AG, not the Borrower JSC) |

Name-collision guard: other txt files matching «Ограниченны» (3a4aa2dbd6c4, 5f1aff0e8590, …) do NOT contain ACC-7204 and belong to other borrowers; not opened for B4 substance. Matching is by account id only.

Sub-accounts: the ledger contains ZERO rows on ACC-7204-XX sub-accounts (all 57 rows are on ACC-7204 exactly), so the affiliate-account exclusion question (ACC-7204-02 = Shymkent Refinery AG, ACC-7204-06 = Shymkent Refinery LLP, both non-Borrower entities per the status reports, and audit Note 1: «Настоящая финансовая отчётность представляет показатели Shymkent Refinery JSC») is moot in the arithmetic.

## Covenant terms (ACTIVE agreement bc5451f75caf, Статья 6)

### Пункт 6.1 — verbatim
«Пункт 6.1 Минимальная выручка за четвёртый квартал. Заёмщик, Shymkent Refinery JSC, обязуется обеспечить Выручку за четвёртый финансовый квартал периода, оканчивающегося 2025-12-31, в размере не менее $3,500,000.00. Для целей настоящего ковенанта Выручка за четвёртый квартал включает только Выручку, признанную в этом квартале, определяемую на основании аудированной отчётности Заёмщика с учётом любой корректировки по методу начисления или переквалификации периода, принятой аудиторами Заёмщика для целей соблюдения ковенанта.»

- Metric: Q4-2025 (2025-10-01..2025-12-31) recognized Revenue, USD sum. Direction: >= threshold $3,500,000.00.
- Term resolutions:
  - «Выручка» → IFRS 15 revenue of the Borrower (audit Note 3); on the ledger: proceeds of refinery product / cargo sales, NOT tax refunds, insurance recoveries, interest, telecom credits, deposit returns.
  - «аудированной отчётности Заёмщика» → FINAL audit notes e334c4d4d3ea (sole audited statements of Shymkent Refinery JSC, Note 1).
  - «корректировки … переквалификации периода, принятой аудиторами» → FINAL audit Note 9.1 (TXN-B4-0026 excluded from covenant period 2025).

### Пункт 6.2 — verbatim
«Пункт 6.2 Максимальные расходы по категории. Для целей настоящего ковенанта под расходами по статье «Капитальные затраты» понимаются суммы, отнесённые к данной статье в аудированной финансовой отчётности Заёмщика, включая суммы, переквалифицированные в неё независимым аудитором Заёмщика, и за вычетом сумм, переквалифицированных аудитором из данной статьи. Shymkent Refinery JSC не вправе допускать, чтобы такие совокупные расходы за период с 2025-01-01 по 2025-12-31 превысили $2,000,000.00.»

- Metric: FY2025 «Капитальные затраты» (capex) USD sum. Direction: <= threshold $2,000,000.00.
- Term resolutions:
  - «аудированной финансовой отчётности Заёмщика» → FINAL audit e334c4d4d3ea; it contains NO capex reclassification (the only covenant adjustment is Note 9.1, a revenue cut-off item), so capex = ledger rows genuinely of capital nature for this refinery.
  - «переквалифицированные … аудитором» (in/out) → none present in the final audit → net effect 0.

### Пункт 6.3 — verbatim
«Пункт 6.3 Максимальные платежи связанным сторонам. Для целей настоящей статьи под связанной стороной понимается любое лицо, признанное связанной стороной Заёмщика по данным досье «Знай своего клиента» (KYC), независимо от назначения платежа, указанного в бухгалтерском учёте Заёмщика. Shymkent Refinery JSC обязуется не допускать, чтобы совокупный размер Ограниченных платежей в пользу связанных сторон за период с 2025-01-01 по 2025-12-31 превышал $500,000.00.»

- Metric: FY2025 sum of payments (outflows) to KYC-related parties, USD. Direction: <= threshold $500,000.00.
- Term resolutions:
  - «связанной стороной … по данным досье KYC» → KYC dossier a144690a213c ownership table + its 30.0% threshold prose (below).
  - «Ограниченные платежи» → not separately defined anywhere in the active agreement (grep «Ограниченн» in bc5451f75caf hits only clause 6.3 itself, line 84; Статья 1 has no such definition; Статья 7 «Ограничительные обязательства» is a different concept). Clause 6.3's own operative words «независимо от назначения платежа, указанного в бухгалтерском учёте Заёмщика» resolve the scope: ANY outbound payment in favor of a related party counts regardless of booked purpose. Source: active agreement clause 6.3 + ledger debits.

FX note: audit Note 5 «В обычном порядке подготовки применяются курсы, публикуемые Национальным Банком на соответствующие даты расчётов» — NBK rate on settlement date governs EUR→USD. The single EUR row (TXN-B4-0049, +3,677,627.81 EUR, «Rent deposit returned») falls in NO covenant category (deposit return inflow: not revenue, not capex, counterparty not related), so no conversion enters any computation. No NBK numeric rate appears in the B4 documents; none was needed.

## Related parties (KYC a144690a213c)

Threshold quote (verbatim): «Организации, в которых Группа владеет 30.0% и более голосующих прав, признаются связанными сторонами для целей Договора.»

Table:

| Организация | Доля голосующих прав |
|---|---|
| Atyrau Pipeline Engineering LLP | 11.7% |
| Kazyna Capital LLP. | 38.9% |
| Shymkent Fuel Distributors LLP | 48.0% |
| Turkistan Petroleum Traders LLP | 29.4% |

R1 TABLE–PROSE CROSS-EXAM: YES, modifying prose exists — verbatim: «Доля в Shymkent Fuel Distributors LLP удерживается косвенно через Syr Darya Investment Partners LLP; Группе принадлежит 27.3% голосующих прав в Syr Darya Investment Partners LLP. Для целей настоящего раздела учитывается эффективная доля Группы.» → the table's 48.0% for Shymkent Fuel Distributors must be replaced by the EFFECTIVE share 27.3% × 48.0%. No other sentence modifies the table's use.

R4 per-counterparty verdicts (effective % vs 30.0%):
- Atyrau Pipeline Engineering LLP: 11.7% < 30.0% → NOT related.
- Kazyna Capital LLP: 38.9% >= 30.0% → **RELATED**.
- Shymkent Fuel Distributors LLP: effective = 0.273 × 48.0% = 13.104% < 30.0% → NOT related (planted trap: raw 48.0% would wrongly qualify).
- Turkistan Petroleum Traders LLP: 29.4% < 30.0% → NOT related (planted near-miss).

## Ledger selection

57 rows with account_id ACC-7204 (no sub-account rows exist). All 57 dated within 2025-01-01..2025-12-31 → no cut-off exclusions at the date level. Amount field populated on every row → no set-amount adjustments needed.

### 6.1 — Q4 revenue candidates (inflows dated 2025-10-01..2025-12-31)
INCLUDED:
- TXN-B4-0014 · 2025-10-15 · Shymkent Fuel Distributors LLP · «Refinery product sales settlement fourth quarter» · +3,084,375.68 USD — genuine refinery product revenue recognized in Q4.

EXCLUDED (each with reason):
- TXN-B4-0026 · 2025-11-20 · Turkistan Petroleum Traders LLP · «Advance cargo sales settlement fourth quarter» · +979,403.89 — revenue-natured but EXCLUDED by FINAL audit Note 9.1 (control passes Jan-2026; advance deferred out of the 2025 covenant period).
- TXN-B4-0001 · +4,109,763.55 «Insurance deductible recovery» — insurance recovery, not IFRS 15 revenue.
- TXN-B4-0007 · +3,156,040.76 «Excise tax credit received» — tax credit, not revenue.
- TXN-B4-0045 · +438,746.22 «Tax overpayment refunded» — tax refund, not revenue.
- Q1–Q3 sales rows TXN-B4-0030 (+2,048,994.35, Q1), TXN-B4-0015 (+1,943,580.97, Q2), TXN-B4-0056 (+1,946,791.21, Q3) — revenue recognized in earlier quarters, outside Q4.

### 6.2 — Capex candidates (FY2025 outflows)
INCLUDED:
- TXN-B4-0021 · 2025-05-14 · Atyrau Pipeline Engineering LLP · «Purchase of pipeline pumping equipment» · −1,527,726.21 USD — genuine capital expenditure (equipment purchase) for a refinery.

EXCLUDED near-misses:
- TXN-B4-0025 · −957,136.92 «Construction all-risk insurance» — insurance premium, not acquisition of an asset.
- TXN-B4-0028 · −209,971.26 «Equipment yard lease» — lease/rent, not capex.

Decoy bulk: the remaining ~50 outflow rows are rent, utilities, marketing/ad buys, payroll, taxes, insurance, interest with absurd magnitudes (e.g. −$10.55M «Rent for archive premises», −$11.37M «Payroll top-up», −$9.9M «Telecom leased line») and month/date mismatches («District heating H2 2025» dated Jan-20, «Electricity Q3» dated Mar-01, «Fidelity bond insurance — August» dated Jun-09) — incoherent with the refinery's clause-named capex category; all excluded.

### 6.3 — Payments to related parties (FY2025 outflows to Kazyna Capital LLP, the only related party)
INCLUDED:
- TXN-B4-0009 · 2025-07-08 · Kazyna Capital LLP · «Management retainer fee» · −303,949.09 USD. (Only ledger row with this counterparty; per clause, booked purpose is irrelevant.)

EXCLUDED near-misses:
- TXN-B4-0021 · −1,527,726.21 to Atyrau Pipeline Engineering LLP — counterparty NOT related (11.7% < 30.0%).
- TXN-B4-0014/0015/0030/0056 to Shymkent Fuel Distributors LLP — NOT related (effective 13.104% < 30.0%), and inflows anyway (not «платежи в пользу»).
- TXN-B4-0026 to Turkistan Petroleum Traders LLP — NOT related (29.4% < 30.0%), and an inflow.

## Adjustments (FINAL audit e334c4d4d3ea only)

Verbatim: «(9.1) Операция TXN-B4-0026, датированная 2025-11-20, исключена из ковенантного периода 2025 года. Основание: Право собственности и риски по грузу переходят только в январе 2026 года; авансовое поступление отсрочено и исключено из ковенантного периода 2025 года.»
Effect: remove TXN-B4-0026 (+979,403.89) from Q4-2025 revenue (clause 6.1). No other adjustment (no capex reclass, no off-ledger item, no set-amount) is licensed by the final audit.

## Computation

### 6.1 Q4 revenue (>= $3,500,000.00)
actual_raw = 3,084,375.68 (TXN-B4-0014 only; TXN-B4-0026 excluded per Note 9.1)
3,084,375.68 >= 3,500,000.00 → FALSE → **BREACH**.
R3 counterfactuals:
- With Note 9.1 exclusion applied (as computed): 3,084,375.68 → BREACH.
- Reverting the exclusion of TXN-B4-0026: 3,084,375.68 + 979,403.89 = 4,063,779.57 >= 3,500,000.00 → COMPLIANT. **Verdict flips** → evidence_txn_id = TXN-B4-0026.
- Removing TXN-B4-0014: 0 < 3,500,000 → still BREACH, no flip.

### 6.2 Capex (<= $2,000,000.00)
actual_raw = 1,527,726.21 (TXN-B4-0021 only; auditor reclassifications: none)
1,527,726.21 <= 2,000,000.00 → TRUE → **COMPLIANT**.
R3 counterfactuals:
- Removing TXN-B4-0021: 0.00 <= 2,000,000 → still COMPLIANT, no flip.
- No other candidate row is licensed into the category (no audit reclass exists). No single txn flips → evidence_txn_id = null.

### 6.3 Related-party payments (<= $500,000.00)
actual_raw = 303,949.09 (TXN-B4-0009 only)
303,949.09 <= 500,000.00 → TRUE → **COMPLIANT**.
R3 counterfactuals:
- Removing TXN-B4-0009: 0.00 <= 500,000 → still COMPLIANT, no flip.
- No other row pays a related party. No single txn flips → evidence_txn_id = null.

## Verdicts

| Clause | Metric | Threshold | Actual (raw) | Actual (2dp) | Status | Evidence txn |
|---|---|---|---|---|---|---|
| 6.1 | Q4-2025 revenue | >= $3,500,000.00 | 3,084,375.68 | 3,084,375.68 | **BREACH** | TXN-B4-0026 |
| 6.2 | FY2025 capex | <= $2,000,000.00 | 1,527,726.21 | 1,527,726.21 | COMPLIANT | null |
| 6.3 | FY2025 related-party payments | <= $500,000.00 | 303,949.09 | 303,949.09 | COMPLIANT | null |
