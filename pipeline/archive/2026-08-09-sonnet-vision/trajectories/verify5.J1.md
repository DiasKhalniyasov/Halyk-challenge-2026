# verify5 — Borrower J1 (Almaty Cold Chain Logistics JSC, ACC-7601), covenant year 2025

Independent re-derivation from primary sources only: `pipeline/data/txt/*.txt` + `master_ledger_2025.csv`.

## Documents

`grep -l "ACC-7601" pipeline/data/txt/*.txt` → 6 files, all read completely.

| File | Type | Verdict | Proving line (verbatim) |
|---|---|---|---|
| 479c535eaf55 | Credit agreement, 2025 edition | **ACTIVE** — binds | «заключён 1 января 2025 года … в течение Ковенантного периода с 2025-01-01 по 2025-12-31» |
| 627fa3a6c0ae | Credit agreement, 2024 edition | **STALE** — ignored | «НЕДЕЙСТВУЮЩАЯ РЕДАКЦИЯ (2024 г.). Заменена и изложена в новой редакции действующим Договором текущего периода. НЕ ПРИМЕНЯЕТСЯ.» |
| fa0f7f76f31b | Agreed-upon-procedures report AR-2025-0103 | **FINAL audit** — binds | «Приведённые ниже выводы являются окончательной позицией аудитора для целей проверки ковенантов.» |
| 5f2c1d257654 | Notes to FS 2025 incl. covenant supplement (refs AR-2025-0103) | **FINAL audit** — binds | «Приведённые ниже раскрытия дополняют примечания выше и подготовлены аудитором исключительно для целей проверки ковенантов по Договору банковского займа.» |
| 35534d2594da | Interim classification worksheet AR-2025-5325 | **DRAFT** — establishes nothing | «ПРОЕКТ - ПРОМЕЖУТОЧНАЯ ВЕДОМОСТЬ. Направлена для обсуждения и заменена окончательным отчётом … НЕ ЯВЛЯЕТСЯ ОКОНЧАТЕЛЬНОЙ ПОЗИЦИЕЙ АУДИТОРА.» |
| 7a35bdbeefb1 | KYC dossier KYC-ACC-7601-2025 | KYC — binds for related parties | «Связанные стороны среди контрагентов не выявлены.» |

Draft note (35534d2594da) §4.1 proposed reclassifying TXN-J1-0097 ($1,682,077.55) from Операционные расходы to Маркетинговые расходы. Its own status clause: «Если поставленный здесь вопрос был впоследствии разрешён в пользу Организации либо были получены дополнительные документы, соответствующий вывод далее не переносится и первоначальная классификация сохраняется.» The FINAL report AR-2025-0103 does NOT carry this item → original classification (operating expense) stands. Reclass NOT applied.

## Covenant terms (active agreement 479c535eaf55, Статья 6)

**6.1 (verbatim):** «Пункт 6.1 Минимальная квартальная EBITDA. Заёмщик … обязуется не допускать снижения EBITDA за любой финансовый квартал, оканчивающийся в период с 2025-01-01 по 2025-12-31, ниже $600,000.00. Для целей настоящего ковенанта EBITDA определяется отдельно за каждый финансовый квартал как Выручка, признанная за соответствующий квартал, за вычетом Операционных расходов, понесённых в этом квартале, а соблюдение ковенанта проверяется поквартально, при этом выполнение показателя нарастающим итогом или за год не устраняет его нарушение в отдельном финансовом квартале. Выручка относится к тому финансовому кварталу, в котором она признана в соответствии с учётной политикой, принятой аудиторами Заёмщика для целей ковенантов, независимо от даты фактического поступления соответствующих сумм.»
- Metric: per-quarter EBITDA = quarterly Revenue − quarterly Operating expenses. Direction: >= $600,000.00 in EVERY quarter. Dollar threshold → actual is a dollar sum (binding = worst quarter).
- Term resolutions: «Выручка, признанная за квартал» → ledger sales-settlement rows, recognition per FINAL AR-2025-0103 §4.1 «Выручка признаётся в том ковенантном периоде, в котором фактически оказаны услуги, независимо от даты счёта-фактуры и даты поступления денежных средств» (fa0f7f76f31b). «Операционные расходы» → ledger servicing/maintenance rows (narrow category; 6.3 lists labor and rent as SEPARATE categories, so they are not Операционные расходы). «учётная политика, принятая аудиторами для целей ковенантов» → fa0f7f76f31b §4.1–4.2.

**6.2 (verbatim):** «Пункт 6.2 Максимальная капиталоёмкость. Заёмщик … обязуется не допускать превышения отношения Капитальных затрат к Выручке за период с 2025-01-01 по 2025-12-31 значения 0.18x. Для целей настоящего ковенанта Капитальные затраты означают совокупность всех сумм, израсходованных Заёмщиком на приобретение, создание или улучшение основных средств за период, а Выручка означает совокупность всех сумм, признанных выручкой за этот период, в каждом случае определяемых на основании аудированной отчётности Заёмщика и пересчитанных в доллары США по валютным курсам, принятым аудиторами Заёмщика для целей ковенантов.»
- Metric: Capex / Revenue, FY2025. Direction: <= 0.18. Coefficient threshold → actual is a ratio.
- Term resolutions: «Капитальные затраты» → ledger fixed-asset purchase rows of the Borrower (clause is borrower-level — «израсходованных Заёмщиком»; no Group/consolidated modifier). «Выручка» → same recognized-revenue set as 6.1 (annual). «аудированной отчётности Заёмщика» → final notes 5f2c1d257654. «валютные курсы, принятые аудиторами» → 5f2c1d257654 Note 9: «пересчитываются для целей проверки ковенантов по курсу фактического расчёта по операциям соответствующего периода; отдельная таблица курсов не ведётся», with (9.1) giving the actual settlement: EUR 68,204.25 ↔ USD 75,225.92 → rate = 75,225.92 / 68,204.25 = 1.1029506226. (Note 5's NBK-rate language governs ordinary FS preparation; the covenant supplement Note 9 overrides for covenant purposes and supplies the actual-settlement rate.)

**6.3 (verbatim):** «Пункт 6.3 Минимальный запас покрытия постоянных расходов. Заёмщик … обязуется поддерживать Запас покрытия постоянных расходов на уровне не менее $1,200,000.00 за период с 2025-01-01 по 2025-12-31. Для целей настоящего ковенанта Запас покрытия постоянных расходов означает Выручку за период за вычетом совокупности Операционных расходов, Расходов на оплату труда и Арендных платежей за этот период, в каждом случае определяемых на основании аудированной отчётности Заёмщика и с учётом корректировок, принятых аудиторами Заёмщика для целей ковенантов.»
- Metric: Revenue − (Opex + Labor + Rent), FY2025. Direction: >= $1,200,000.00. Dollar threshold → dollar sum.
- Term resolutions: «Выручка» → as 6.1 (annual). «Операционные расходы» → as 6.1 (annual). «Расходы на оплату труда» → TXN-J1-0043 payroll disbursement to own payroll account. «Арендные платежи» → TXN-J1-0092 warehouse premises rent. «корректировки, принятые аудиторами» → fa0f7f76f31b (only adjustment: TXN-J1-0080 revenue cut-off exclusion); no other final-audit adjustments exist.

## Related parties

KYC dossier 7a35bdbeefb1 contains NO ownership table and NO percentage threshold. Its binding statement: «Связанные стороны среди контрагентов не выявлены.» (No related parties identified among counterparties.)
- R1 cross-exam: I re-read all surrounding sections (Идентификация, Санкционные перечни, Источник средств, Характер операций, Уровень риска, Мониторинг) — **no modifying prose**: no ownership percentages, no effective/indirect share rule, no threshold anywhere in the dossier.
- R4: no ownership rows exist → no per-counterparty inequalities to evaluate. No related-party carve-out is triggered in any clause computation. (No clause of Article 6 references related parties anyway.)
- Sub-accounts: ledger contains zero rows with account_id `ACC-7601-*` (checked: `grep -c "ACC-7601-" master_ledger_2025.csv` → 0), so no affiliate-account exclusion question arises.

## Ledger selection

63 rows for ACC-7601, all dated within 2025-01-01..2025-12-31 (no cut-off exclusions by date). No empty-amount rows. Business = cold-chain logistics; clause categories filled only with rows whose counterparty + narrative genuinely match that business.

**Revenue (recognized 2025):**
| txn | date | counterparty | description | USD |
|---|---|---|---|---|
| TXN-J1-0073 | 2025-03-20 | Almaty Retail Distribution LLP | Cold chain distribution sales settlement Q1 | +2,599,883.56 |
| TXN-J1-0046 | 2025-06-18 | Kaspi Food Retail JSC | Refrigerated haulage sales settlement Q2 | +2,476,877.77 |
| TXN-J1-0029 | 2025-08-14 | Zhetysu Agro Trading LLP | Seasonal storage sales settlement Q3 | +1,698,329.04 |
| TXN-J1-0006 | 2025-11-21 | Almaty Retail Distribution LLP | Cold chain distribution sales settlement Q4 | +2,706,846.23 |

Annual revenue = 9,481,936.60.

Excluded near-miss: **TXN-J1-0080** (+284,215.08, Turkestan Fresh Produce LLP, "Advance storage contract settlement", 2025-09-26) — genuine storage-revenue narrative, but FINAL AR-2025-0103 §4.2: «Операция TXN-J1-0080 … относится к услугам, оказанным в период с 2026-01-12 по 2026-03-31» + §4.1 recognition-when-rendered → not 2025 revenue.

**Operating expenses:** TXN-J1-0097 Q1 −1,682,077.55; TXN-J1-0100 Q2 −1,646,084.95 (both Almaty Facility Services LLP, cold store servicing and maintenance); TXN-J1-0072 Q3 −1,331,773.54 (Talgar Logistics Support LLP, fleet servicing and depot maintenance); TXN-J1-0064 Q4 −1,715,190.94 (Almaty Facility Services LLP). Annual opex = 6,375,126.98. (TXN-J1-0097 stays opex — draft reclass not carried into final report, see Documents.)

**Capex:** TXN-J1-0047 2025-04-15 Kazakh Industrial Systems LLP "Cold storage equipment purchase" −1,292,795.26 USD; TXN-J1-0012 2025-10-08 Alpen Kaeltetechnik GmbH "Refrigeration machinery instalment" −403,067.98 EUR → ×1.1029506226 = 444,564.08 USD. Total capex = 1,737,359.34.

**Labor:** TXN-J1-0043 2025-07-31 "Almaty Cold Chain Logistics JSC Payroll Account", Payroll disbursement 2025, −949,889.74.

**Rent:** TXN-J1-0092 2025-03-01 Alatau Industrial Park LLP, Warehouse premises rent 2025, −429,479.24.

**Decoy bulk (excluded, 52 rows):** planted lines incoherent with a cold-chain borrower — generic foreign-sounding vendors with mismatched services (e.g. "Juniper Tax Advisory LLC" billing utility metering, "Eastgate Catering Services LLP" billing $260.6M political-risk insurance, "Ironwood Courier Co" billing $37.9M marine cargo insurance), absurd magnitudes ($286.1M water supply TXN-J1-0001, $30.5M estimated tax, $25.4M telecom), date/narrative mismatches ("December" heating dated Feb, "May" marketing dated Jan, 2026-dated instalments/taxes: TXN-J1-0024, -0042, -0054, -0090), and categories no clause names (insurance, marketing, taxes, utilities, interest income/expense, refunds, credit notes). EBITDA here is contractually Revenue−Opex only, so interest/tax lines are additionally excluded by definition. None of the excluded positive rows (interest income, tax refunds, insurance premium returns, marketing credit note, overbilling refund) is выручка.

## Adjustments (final audit only)

1. fa0f7f76f31b §4.1+§4.2 — TXN-J1-0080 excluded from 2025 revenue (services rendered 2026 Q1). Effect: annual revenue 9,481,936.60 (not 9,766,151.68); Q3 revenue 1,698,329.04.
2. 5f2c1d257654 Note 9/9.1 — EUR→USD covenant rate = actual settlement 75,225.92/68,204.25 = 1.1029506226; bank fee $1,162.84 «не входит в пересчитываемую сумму» (the $75,225.92 reflected amount is already net of the fee — the fee never enters the conversion). Effect: TXN-J1-0012 = 444,564.08 USD. R1 cross-exam of Note 9: prose confirms per-settlement rate, no rate table — quoted above; no other modifying prose.
3. No off-ledger transactions, add-backs, or set-amounts appear in any FINAL document. Draft worksheet establishes nothing.

## Computation

**6.1 quarterly EBITDA (threshold >= 600,000.00 each quarter):**
- Q1: 2,599,883.56 − 1,682,077.55 = 917,806.01 ✓
- Q2: 2,476,877.77 − 1,646,084.95 = 830,792.82 ✓
- Q3: 1,698,329.04 − 1,331,773.54 = **366,555.50 < 600,000.00 → BREACH**
- Q4: 2,706,846.23 − 1,715,190.94 = 991,655.29 ✓
- Actual = binding (minimum) quarter Q3 = 366,555.50. Status: BREACH.
- R3 counterfactuals: with all: Q3 = 366,555.50 breach. Without TXN-J1-0072: Q3 = 1,698,329.04 compliant → FLIP. With TXN-J1-0080 exclusion reverted (added back to Q3): Q3 = 650,770.58 compliant → FLIP. Without TXN-J1-0029: Q3 = −1,331,773.54, still breach → no flip. Two flippers; deterministic tie-break = largest absolute impact on the metric: TXN-J1-0072 (1,331,773.54) > TXN-J1-0080 (284,215.08). Evidence = TXN-J1-0072.

**6.2 Capex/Revenue (threshold <= 0.18):**
- Capex = 1,292,795.26 + 403,067.98 × 1.1029506226 = 1,292,795.26 + 444,564.08 = 1,737,359.34
- Revenue = 9,481,936.60
- Ratio = 1,737,359.34 / 9,481,936.60 = **0.1832283227 > 0.18 → BREACH** (raw value governs; 2-dp rounding to 0.18 does not cure).
- R3 counterfactuals: with all: 0.18323 breach. Without TXN-J1-0047: 444,564.08/9,481,936.60 = 0.04689 compliant → FLIP. Without TXN-J1-0012: 1,292,795.26/9,481,936.60 = 0.13634 compliant → FLIP. With TXN-J1-0080 reverted into revenue: 1,737,359.34/9,766,151.68 = 0.17790 compliant → FLIP. Three flippers; largest absolute impact: TXN-J1-0047 (Δ0.13634) > TXN-J1-0012 (Δ0.04689) > TXN-J1-0080 (Δ0.00533). Evidence = TXN-J1-0047.

**6.3 Fixed-charge headroom (threshold >= 1,200,000.00):**
- 9,481,936.60 − 6,375,126.98 (opex) − 949,889.74 (labor) − 429,479.24 (rent) = **1,727,440.64 >= 1,200,000.00 → COMPLIANT**
- R3 counterfactuals: with all: 1,727,440.64 compliant. Without TXN-J1-0006: −979,405.59 breach → FLIP. Without TXN-J1-0073: −872,442.92 breach → FLIP. Without TXN-J1-0046: −749,437.13 breach → FLIP. Without TXN-J1-0029: 29,111.60 breach → FLIP. With TXN-J1-0080 reverted: 2,011,655.72, still compliant → no flip. Removing any expense row only raises the metric → no flip. Four flippers; largest absolute impact: TXN-J1-0006 (2,706,846.23). Evidence = TXN-J1-0006.

## Verdicts

| Clause | Metric | Actual (raw) | Threshold | Status | Evidence txn |
|---|---|---|---|---|---|
| 6.1 | Min quarterly EBITDA (binding qtr = Q3) | 366,555.50 | >= 600,000.00 per quarter | **BREACH** | TXN-J1-0072 |
| 6.2 | Capex / Revenue FY2025 | 0.1832283227 | <= 0.18 | **BREACH** | TXN-J1-0047 |
| 6.3 | Revenue − (Opex+Labor+Rent) FY2025 | 1,727,440.64 | >= 1,200,000.00 | **COMPLIANT** | TXN-J1-0006 |
