# Independent re-derivation — Scenario P1 · Aktau Port Services JSC · ACC-7801 · FY2025

Sources used: `pipeline/data/txt/*.txt` (7 files matching ACC-7801) + `master_ledger_2025.csv` (56 rows, all account_id exactly `ACC-7801`; no sub-account `ACC-7801-NN` rows exist in the ledger). Nothing else opened.

## Documents

| File | Type | Verdict | Proving line (verbatim) |
|---|---|---|---|
| 8d878af064f2 | Credit agreement, ed. 2025-01-01 | **ACTIVE** | «заключён 1 января 2025 года … в течение Ковенантного периода с 2025-01-01 по 2025-12-31» — no supersession banner |
| 6dd84ab9ef0e | Credit agreement, ed. 2024-01-01 | **STALE** | «НЕДЕЙСТВУЮЩАЯ РЕДАКЦИЯ (2024 г.). Заменена и изложена в новой редакции действующим Договором текущего периода. НЕ ПРИМЕНЯЕТСЯ.» |
| 2dd8671ac405 | KYC dossier KYC-ACC-7801-2025 | **BINDING** (referenced by cl. 6.3) | «Регистрационный номер досье KYC-ACC-7801-2025 … Дата проверки 31 декабря 2025 года» |
| 896b7933db48 | Audit notes, Kokshe Audit Group LLP, FY2025 | **FINAL** (signed, dated, no draft marker) | «За аудитора и от его имени · Kokshe Audit Group LLP … 31 декабря 2025 года»; covenant supplement: «подготовлены аудитором исключительно для целей проверки ковенантов» |
| 2d44bdf2437c | KYC procedure manual | NON-BINDING | «Настоящий документ - только процедура; он не является клиентским досье и не содержит определений по конкретному клиенту.» Mentions «Aktau Port Services LLP» (different legal form — name-collision decoy) and sub-account ACC-7801-05 |
| 7965d4e85cb1 | Project status report («Атлас») | NON-BINDING | Mentions «Aktau Port Services AG» and sub-account ACC-7801-08 — decoy; no covenant content |
| 8af2d7044491 | Project status report («Атлас») | NON-BINDING | Mentions «Aktau Port Services LLP» and sub-account ACC-7801-02 — decoy; no covenant content |

Only 8d878af064f2 Article 6 + 896b7933db48 (final audit) + 2dd8671ac405 (KYC) bind. Sub-account exclusion question is moot: ledger contains zero `ACC-7801-NN` rows.

## Covenant terms (active agreement 8d878af064f2, Article 6, verbatim)

**6.1** «Пункт 6.1 Maximum Capital Intensity Ratio. Заёмщик, Aktau Port Services JSC, обязуется не допускать, чтобы коэффициент капиталоёмкости за период с 2025-01-01 по 2025-12-31 превышал 0.42x. Коэффициент капиталоёмкости означает отношение совокупных капитальных затрат за период к сумме операционных расходов и арендных платежей за тот же период. Суммы, переклассифицированные аудиторами Заёмщика, учитываются по переклассифицированной статье как в числителе, так и в знаменателе.»
- Metric: ratio capex / (opex + rent), FY2025. Direction: ≤ 0.42 (breach if >). Coefficient threshold → actual is a ratio.
- Term resolutions: «капитальные затраты», «операционные расходы», «арендные платежи» → borrower ledger ACC-7801 rows matching those categories; «переклассифицированные аудиторами» → FINAL audit notes 896b7933db48 (only adjustment: Note 7.1 cut-off on TXN-P1-0045 — a period exclusion, not a numerator/denominator re-bucketing). No group/consolidated modifier present. No external value needed.

**6.2** «Пункт 6.2 Минимальная выручка по категории. Для целей настоящей статьи под поступлениями по статье «Выручка» понимаются суммы, отнесённые к данной статье в аудированной финансовой отчётности Заёмщика с учётом переквалификаций, произведённых аудиторами Заёмщика для целей соблюдения ковенантов. Aktau Port Services JSC обязуется поддерживать совокупный объём таких поступлений за период с 2025-01-01 по 2025-12-31 на уровне не менее $7,100,000.00.»
- Metric: sum of «Выручка» receipts, FY2025. Direction: ≥ $7,100,000.00 (dollar threshold → actual is a dollar sum).
- Term resolutions: «аудированной финансовой отчётности … с учётом переквалификаций» → FINAL audit notes 896b7933db48. Note 7 states the cut-off principle for revenue; 7.1 assigns TXN-P1-0045 to the 2026 period (it is an outflow anyway, so it never enters revenue). No off-ledger revenue, no set-amounts, no requalification INTO revenue exists in the final audit. Revenue therefore = ledger revenue-category receipts. No external value.

**6.3** «Пункт 6.3 Максимальные платежи связанным сторонам. Заёмщик, Aktau Port Services JSC, обязуется не допускать, чтобы совокупный объём платежей в пользу связанных сторон за период с 2025-01-01 по 2025-12-31 превышал $450,000.00. Связанные стороны определяются в соответствии с МСФО (IAS) 24 и сведениями, раскрытыми в досье «Знай своего клиента» (KYC).»
- Metric: dollar sum of payments to related parties, FY2025. Direction: ≤ $450,000.00.
- Term resolutions: «связанные стороны … досье KYC» → 2dd8671ac405 ownership table + its 20.0% threshold (external value used: 20.0%). Related-party status taken ONLY from KYC, never from narratives.

## Related parties (KYC 2dd8671ac405)

Threshold quote (verbatim): «Организации, в которых Группа владеет 20.0% и более голосующих прав, признаются связанными сторонами для целей Договора.»

Table («Доля голосующих прав»):

| Организация | Доля |
|---|---|
| Aktau Holdings LLP | 34.5% |
| Kaspi Marine Engineering LLP | 18.7% |
| Ural Crane Works LLP | 6.2% |

**R1 table–prose cross-exam:** the paragraph above the table states «Ниже приведены прямые и косвенные доли участия Группы в организациях-контрагентах по состоянию на дату проверки.» — i.e. the tabulated percentages are ALREADY the effective (direct + indirect) shares; no further multiplication/chain rule appears anywhere in the dossier. No materiality floor, no exclusions, no computation basis beyond the plain ≥ 20.0% comparison. Other than the two quoted sentences: no modifying prose.

**R4 per-counterparty verdicts (effective % per R1):**
- Aktau Holdings LLP: 34.5% ≥ 20.0% → **related**
- Kaspi Marine Engineering LLP: 18.7% < 20.0% → **not related** (planted near-miss)
- Ural Crane Works LLP: 6.2% < 20.0% → **not related**

## Ledger selection (56 rows on ACC-7801, all dated within 2025-01-01..2025-12-31 → no cut-off exclusions by date)

Business = port operator (Aktau Port Services JSC). Genuine, clause-relevant rows (coherent counterparty + narrative for a Caspian port business):

| txn_id | date | counterparty | description | amount USD | clause bucket |
|---|---|---|---|---|---|
| TXN-P1-0010 | 2025-05-21 | Ural Crane Works LLP | Purchase of quayside crane equipment | -1,842,006.44 | 6.1 capex |
| TXN-P1-0042 | 2025-06-17 | Mangystau Berth Services LLP | Berth servicing and operating costs 2025 | -3,104,882.61 | 6.1 opex |
| TXN-P1-0014 | 2025-03-05 | Aktau Terminal Properties LLP | Terminal land lease payments 2025 | -918,443.27 | 6.1 rent |
| TXN-P1-0045 | 2025-08-12 | Kaspi Marine Engineering LLP | Quay wall inspection and survey servicing contract | -612,884.19 | 6.1 opex — EXCLUDED by final audit Note 7.1 (services rendered 2026) |
| TXN-P1-0030 | 2025-09-26 | Caspian Shipping Lines JSC | Port handling and stevedoring sales settlement 2025 | +6,842,117.53 | 6.2 revenue |
| TXN-P1-0031 | 2025-07-09 | Aktau Holdings L.L.P. | Management advisory retainer | -283,664.18 | 6.3 related-party payment (34.5% ≥ 20.0%) |

Excluded near-miss rows, one-line reasons:
- TXN-P1-0045 → not a 6.3 payment: Kaspi Marine Engineering is 18.7% < 20.0% per KYC — not related; and excluded from 2025 opex per audit Note 7.1.
- TXN-P1-0010 → not a 6.3 payment: Ural Crane Works is 6.2% < 20.0% — not related (capex only).
- TXN-P1-0031 → not counted in 6.1 opex: its clause-named category is a related-party advisory payment (6.3); conservatively NOT double-counted as port operating cost. Sensitivity: if included, 6.1 = 1,842,006.44 / 4,306,990.06 = 0.4277 — still > 0.42, verdict unchanged.
- Inflow credits (TXN-P1-0028, -0038, -0020, -0006, -0049, -0009, -0035, -0046, -0017, -0008, -0011) → deposits returned / refunds / clearing sweeps / rate-adjustment credits from incoherent generic vendors — not «Выручка».

Decoy bulk (47 remaining rows, summarized): payments to generic foreign-sounding vendors (Hartley, Ironwood, Foxridge, Bridgeport, Eastgate, Juniper, Dunmore, Ashford, Cedarville, Glenwood, Kingsley, Harborview, Fairfield…) with absurd magnitudes ($9.6M "trade press marketing", $11.1M "boiler insurance", $10.6M "night-shift payroll") and month/date incoherence (e.g. TXN-P1-0012 dated 2025-01-03 for "Payroll — April 2025"; TXN-P1-0037 dated 2025-01-28 for "Interest — November 2025"; TXN-P1-0006 dated 2025-03-28 for "VAT refund — June 2025"). None match any clause-named category for this port business. EUR rows (TXN-P1-0049 rebate, TXN-P1-0005 tax penalty, TXN-P1-0018 profit tax) are all decoys outside every clause category → no FX conversion required; had one qualified, the audit FX note (896b7933db48 Note 5: «применяются курсы, публикуемые Национальным Банком на соответствующие даты расчётов») would govern — NBK rate at settlement date.

## Adjustments (final audit 896b7933db48 only; no draft audit exists for this borrower)

Note 7 (verbatim): «Выручка признаётся в том ковенантном периоде, в котором фактически оказаны услуги, независимо от даты счёта-фактуры и даты поступления денежных средств. (7.1) Операция TXN-P1-0045 (счёт-фактура от 2025-08-12) относится к услугам, оказанным в период с 2026-01-15 по 2026-03-20. Основание: Обследование причальной стенки проводится в первом квартале 2026 года.»

**R1 prose check on the adjustment list:** the supplement header licenses covenant use («подготовлены аудитором исключительно для целей проверки ковенантов»); the cut-off principle sentence is the modifying prose governing 7.1. No other notes alter covenant amounts.

**Effect:** TXN-P1-0045 ($612,884.19, quay-wall survey) belongs to the 2026 covenant period → excluded from FY2025 operating expenses (6.1 denominator). It is an outflow, so it never enters 6.2 revenue; its counterparty is not related, so 6.3 is untouched. This is the ONLY adjustment — no add-backs, no set-amounts, no off-ledger items.

## Computation

**6.1** capex = 1,842,006.44 (TXN-P1-0010). opex+rent = 3,104,882.61 (TXN-P1-0042) + 918,443.27 (TXN-P1-0014) = 4,023,325.88 (TXN-P1-0045 excluded per Note 7.1).
Ratio = 1,842,006.44 / 4,023,325.88 = **0.4578317777** → 0.46. 0.4578 > 0.42 → **BREACH**.
R3 counterfactuals: with TXN-P1-0045 reverted into opex: 1,842,006.44 / 4,636,210.07 = 0.3973 ≤ 0.42 → compliant → **flip** ("with exclusion: 0.4578 breach; with 0045 restored: 0.3973 compliant"). Removing TXN-P1-0010: 0.00 → compliant → also flips (trivial: sole numerator row). Removing TXN-P1-0042: 2.0056 → breach, no flip. Removing TXN-P1-0014: 0.5933 → breach, no flip. Evidence = **TXN-P1-0045** (the audit-driven flip that causes the breach; TXN-P1-0010 flip noted).

**6.2** revenue = 6,842,117.53 (TXN-P1-0030 only; no auditor requalification adds revenue). **6,842,117.53 < 7,100,000.00 → BREACH** (shortfall $257,882.47).
R3: removing TXN-P1-0030 → 0, still breach — no flip. No other candidate can be added under the final audit. Evidence = **null** (no single txn flips a minimum-sum breach).

**6.3** related-party payments = 283,664.18 (TXN-P1-0031 → Aktau Holdings, 34.5% ≥ 20.0%). **283,664.18 ≤ 450,000.00 → COMPLIANT** (headroom $166,335.82).
R3: removing TXN-P1-0031 → 0, still compliant — no flip. (If Kaspi Marine were wrongly treated as related: 283,664.18 + 612,884.19 = 896,548.37 → breach; KYC forbids this, 18.7% < 20.0%.) Evidence = **null**.

## Verdicts

| Clause | Metric | Threshold | Actual (raw) | Actual (2dp) | Status | Evidence txn |
|---|---|---|---|---|---|---|
| 6.1 | capex/(opex+rent) FY2025 | ≤ 0.42x | 0.4578317777 | 0.46 | **BREACH** | TXN-P1-0045 |
| 6.2 | revenue FY2025 | ≥ $7,100,000.00 | 6,842,117.53 | 6,842,117.53 | **BREACH** | null |
| 6.3 | related-party payments FY2025 | ≤ $450,000.00 | 283,664.18 | 283,664.18 | **COMPLIANT** | null |
