# Verify5 — Scenario H2 · Kostanay Agro Holding JSC · ACC-7502 · Covenant year 2025

Independent blind re-derivation from primary sources only: `pipeline/data/txt/*.txt` + `master_ledger_2025.csv`.

## Documents

| File | Type | Verdict | Proving line (verbatim) |
|---|---|---|---|
| f6f99f169538 | Credit agreement, 1 Jan 2025 | **ACTIVE** | «заключён 1 января 2025 года … соблюдения Заёмщиком финансовых ковенантов … в течение Ковенантного периода с 2025-01-01 по 2025-12-31» |
| 1e6d644b6a1c | Credit agreement, 1 Jan 2024 | **STALE** | «НЕДЕЙСТВУЮЩАЯ РЕДАКЦИЯ (2024 г.). Заменена и изложена в новой редакции действующим Договором текущего периода. НЕ ПРИМЕНЯЕТСЯ.» (its 6.1 gate is 3.75x vs active 3.00x — the planted trap) |
| 096bdbf2d725 | KYC dossier KYC-ACC-7502-2025 | **BINDING** (related parties) | «Организации, в которых Группа владеет 20.0% и более голосующих прав, признаются связанными сторонами для целей Договора.» |
| 7e6bd406fff4 | Agreed-upon-procedures report AR-2025-0105 | **FINAL audit — BINDING** | «Приведённые ниже выводы являются окончательной позицией аудитора для целей проверки ковенантов.» |
| a962db2860e3 | Interim schedule AR-2025-4155 | **DRAFT — establishes nothing** | «ПРОЕКТ - ПРОМЕЖУТОЧНАЯ ВЕДОМОСТЬ … НЕ ЯВЛЯЕТСЯ ОКОНЧАТЕЛЬНОЙ ПОЗИЦИЕЙ АУДИТОРА.» Its §1: «соответствующий вывод далее не переносится и первоначальная классификация сохраняется.» |
| ecb1cace4211 | Notes to 2025 FS (auditor Sary-Arka) | FINAL, supporting | Note 7.1 defers TXN-H2-0014 conclusion to AR-2025-0105; Note 5 FX: «применяются курсы, публикуемые Национальным Банком на соответствующие даты расчётов.» |

Exact-name-collision check: all six docs carry «Счёт ACC-7502»; ledger matched by account_id only.

## Covenant terms (active agreement f6f99f169538, Статья 6)

**6.1 (verbatim):** «Если по состоянию на любую дату в течение периода с 2025-01-01 по 2025-12-31 Коэффициент долговой нагрузки Заёмщика (отношение совокупного долга к EBITDA, определяемое согласно Пункту 5.1) превышает 3.00x, то Kostanay Agro Holding JSC обязуется не осуществлять, не объявлять и не выплачивать Ограниченные платежи или распределения в пользу своих Аффилированных лиц в совокупном размере за период, превышающем $200,000.00. Пока Коэффициент долговой нагрузки не превышает 3.00x, указанное ограничение распределений не применяется.»
- Metric: dollar sum of Restricted Payments/distributions to Affiliates in 2025. Direction: ≤ $200,000.00. Applicability gate: debt/EBITDA > 3.00x at any date in period.
- Term resolutions:
  - «определяемое согласно Пункту 5.1» — dangling reference: Статья 5 of the active agreement is «Случаи неисполнения обязательств» and contains no Пункт 5.1 (same in the stale edition). The clause's own parenthetical definition governs: total debt / EBITDA. No document states the ratio (corpus grep for «долговой нагрузки»/EBITDA in H2 docs hits only the two agreements), so it is derived from the genuine ledger rows (below).
  - «Аффилированных лиц» / «Связанная сторона» — Статья 1: «"Связанная сторона" определяется в соответствии с … (IAS) 24 и раскрытиями, содержащимися в комплаенс-досье Заёмщика» → KYC 096bdbf2d725, ≥20.0% rule.
  - «Ограниченные платежи или распределения» — not further defined; ledger rows that are distributions to related parties (TXN-H2-0045 only).

**6.2 (verbatim):** «Совокупный объём поступлений Заёмщика (Kostanay Agro Holding JSC) по статье «Выручка» за период с 2025-01-01 по 2025-12-31 должен быть не ниже $9,400,000.00. Поступления учитываются в соответствии с аудированной финансовой отчётностью Заёмщика и раскрытиями аудитора.»
- Metric: dollar sum of Revenue receipts 2025. Direction: ≥ $9,400,000.00.
- Term resolutions: «Выручка» → IFRS 15 revenue (ecb1cace4211 Note 3) = genuine sales receipts in ledger; «аудированной … отчётностью и раскрытиями аудитора» → final AUP report 7e6bd406fff4 (AR-2025-0105) binds, draft a962db2860e3 does not.

**6.3 (verbatim):** «В течение периода с 2025-01-01 по 2025-12-31 Заёмщик … не вправе допускать превышения совокупными расходами по статье «Капитальные затраты» величины $2,000,000.00. Суммы, которые внешний аудитор Заёмщика переквалифицирует как «Капитальные затраты» для целей соблюдения ковенантов, учитываются при расчёте вне зависимости от их первоначальной классификации …»
- Metric: dollar sum of capex 2025. Direction: ≤ $2,000,000.00.
- Term resolutions: «Капитальные затраты» → ledger capex rows; «внешний аудитор … переквалифицирует» → final report AR-2025-0105 contains NO capex reclassification (its only finding is the 4.1 cut-off item on TXN-H2-0014, a revenue item).

## Related parties (R1 + R4)

KYC threshold (verbatim): «Организации, в которых Группа владеет 20.0% и более голосующих прав, признаются связанными сторонами для целей Договора.»

| Организация | Доля голосующих прав |
|---|---|
| Aral Export Traders LLP | 12.4% |
| Kostanay Field Services LLP | 19.6% |
| Kostanay Investment Holding L.L.P. | 29.3% |

R1 table–prose cross-exam: the sentence preceding the table — «Ниже приведены прямые и косвенные доли участия Группы в организациях-контрагентах по состоянию на дату проверки.» — states the tabled percentages ALREADY combine direct and indirect holdings; no effective-share multiplication, materiality floor, or exclusion rule appears anywhere in the dossier. Other than the 20.0% threshold sentence itself: no modifying prose.

R4 per-counterparty verdicts (effective % as tabled):
- Aral Export Traders LLP: 12.4% < 20.0% → NOT related.
- Kostanay Field Services LLP: 19.6% < 20.0% → NOT related (planted near-miss).
- Kostanay Investment Holding L.L.P.: 29.3% ≥ 20.0% → RELATED PARTY.

## Ledger selection

57 rows total for account_id = ACC-7502 (no sub-account rows ACC-7502-0N exist in the CSV, so the affiliate-sub-account exclusion question is moot). Genuine business rows for a Kostanay grain agro-holding:

| txn_id | date | counterparty | description | amount USD | role |
|---|---|---|---|---|---|
| TXN-H2-0018 | 2025-09-12 | Kostanay Grain Elevator JSC | Grain handling sales settlement 2025 | +8,604,120.37 | Revenue |
| TXN-H2-0014 | 2025-11-18 | Aral Export Traders LLP | Advance cargo sales settlement fourth quarter | +1,905,338.22 | Revenue — EXCLUDED from period by final audit 4.1 |
| TXN-H2-0038 | 2025-06-03 | Kostanay Field Services LLP | Rail siding servicing and operating costs | −3,402,915.66 | Operating cost (EBITDA input); NOT a distribution; counterparty NOT related (19.6%) |
| TXN-H2-0046 | 2025-05-22 | Bühler Grain Systems LLP | Purchase of grain silo equipment | −1,642,880.53 | Capex |
| TXN-H2-0020 | 2025-02-14 | Development Bank of Kazakhstan JSC | Term loan facility drawdown for silo expansion | +16,043,772.19 | Debt (financing; draft reclass to Revenue NOT adopted by final report) |
| TXN-H2-0045 | 2025-07-08 | Kostanay Investment Holding LLP | Intercompany distribution settlement | −487,220.16 | Distribution to related party (29.3%) |

Excluded near-misses (one-line reasons):
- TXN-H2-0020 as Revenue: only the DRAFT (AR-2025-4155 §4.1) proposed it; the draft «не является окончательной позицией» and its §1 retains original classification when the item is absent from the final report — it is absent → stays financing.
- TXN-H2-0038 as Restricted Payment: counterparty at 19.6% < 20.0% is not a related party, and the narrative is operating servicing, not a distribution.
- TXN-H2-0014 as 2025 Revenue: final report AR-2025-0105 (4.1, verbatim): «Операция TXN-H2-0014, датированная 2025-11-18, исключена из ковенантного периода 2025 года. Основание: Право собственности и риски по грузу переходят только в январе 2026 года…»

Decoy bulk (51 remaining rows): generic foreign-sounding vendors (Ashford, Cedarville, Dunmore, Hartley, Juniper, Foxridge, Bridgeport, Glenwood, Eastgate, Kingsley, Riverside, Stalwart, Sentinel, Umbrella, Initech) with narratives incoherent for a grain holding — absurd amounts (−$332.6M "political risk insurance" TXN-H2-0048, −$313.9M "excise tax" TXN-H2-0029), month/date mismatches, "2026" services dated 2025, insurance/rent/marketing/payroll noise. None matches any clause-named category for this business.

FX: the only EUR rows (TXN-H2-0012, TXN-H2-0021 — telecom decoys) are excluded, so no EUR→USD conversion is needed. Documented rate source had one been needed: ecb1cace4211 Note 5 — NBK rates on settlement dates. All included rows are USD.

Cut-off: every ledger row is dated within 2025; the only period exclusion is the audit-directed TXN-H2-0014.

## Adjustments

Final audit AR-2025-0105 §4.1 (quoted above) → remove TXN-H2-0014 (+1,905,338.22) from 2025 Revenue and from the 2025 covenant period generally. No add-backs, no set-amounts, no off-ledger items, no capex reclassifications in the final report. Draft AR-2025-4155 → zero effect.

## Computation

**6.1** — Gate: total debt / EBITDA.
- Total debt (only genuine borrowing in ledger): TXN-H2-0020 = 16,043,772.19 (drawn 2025-02-14; the ratio is tested «по состоянию на любую дату» — any date on/after the drawdown).
- EBITDA (genuine revenue − genuine operating cost, after final-audit cut-off): 8,604,120.37 − 3,402,915.66 = 5,201,204.71. (Capex TXN-H2-0046 and the distribution TXN-H2-0045 are below the EBITDA line.)
- Ratio = 16,043,772.19 / 5,201,204.71 = 3.084626… > 3.00x → restriction APPLIES. (Under the stale 2024 gate of 3.75x it would not — the supersession trap.)
- Restricted payments/distributions to related parties in 2025: TXN-H2-0045 = 487,220.16. Sum = 487,220.16 > 200,000.00 → **BREACH**. actual_raw = 487220.16 (dollar threshold → actual is a dollar sum).
- R3 counterfactuals: with TXN-H2-0045: 487,220.16 breach; without TXN-H2-0045: 0.00 ≤ 200,000 compliant → FLIP. Secondary: reverting the audit exclusion of TXN-H2-0014 lifts EBITDA to 7,106,542.93, ratio = 2.257606 ≤ 3.00 → gate off → compliant (also a flip, but via the gate; the direct metric flipper is TXN-H2-0045). evidence_txn_id = TXN-H2-0045.

**6.2** — Revenue 2025 per audited disclosures: 8,604,120.37 (TXN-H2-0018 only; TXN-H2-0014 excluded by final audit).
- 8,604,120.37 < 9,400,000.00 → **BREACH**. actual_raw = 8604120.37.
- R3 counterfactuals: with exclusion (as computed): 8,604,120.37 breach; reverting TXN-H2-0014's exclusion: 8,604,120.37 + 1,905,338.22 = 10,509,458.59 ≥ 9,400,000 compliant → FLIP. Removing TXN-H2-0018: 0.00 still breach → no flip. evidence_txn_id = TXN-H2-0014.

**6.3** — Capex 2025: TXN-H2-0046 = 1,642,880.53; no auditor reclassifications.
- 1,642,880.53 ≤ 2,000,000.00 → **COMPLIANT**. actual_raw = 1642880.53.
- R3 counterfactuals: with TXN-H2-0046: 1,642,880.53 compliant; without: 0.00 still compliant → no flip; no other candidate row is capex and no licensed addition exists → evidence_txn_id = null.

## Verdicts

| Clause | Metric | Actual (raw) | Threshold | Direction | Status | Evidence txn |
|---|---|---|---|---|---|---|
| 6.1 | Distributions to related parties (gate 3.0846x > 3.00x → applies) | 487,220.16 | 200,000.00 | ≤ | **BREACH** | TXN-H2-0045 |
| 6.2 | Revenue 2025 (post audit cut-off) | 8,604,120.37 | 9,400,000.00 | ≥ | **BREACH** | TXN-H2-0014 |
| 6.3 | Capex 2025 | 1,642,880.53 | 2,000,000.00 | ≤ | **COMPLIANT** | — |
