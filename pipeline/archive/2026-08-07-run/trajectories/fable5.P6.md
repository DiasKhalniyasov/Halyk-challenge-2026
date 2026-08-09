# Independent re-derivation — P6 / ACC-7806 / Taraz Cement Works JSC / FY2025

Sources used: `pipeline/data/txt/{3963dfb04b2a,3c7841365bf3,b5ccff3af55d,be7c1bba8940,f3fa6d20c8a1}.txt` + `master_ledger_2025.csv` (rows with account_id starting `ACC-7806`). Nothing else opened.

## Documents

| File | Type | Verdict | Proving line (verbatim) |
|---|---|---|---|
| be7c1bba8940 | Credit agreement, 1 Jan 2025 | **ACTIVE** | «заключён 1 января 2025 года … Ковенантного периода с 2025-01-01 по 2025-12-31» — no supersession banner |
| 3c7841365bf3 | Credit agreement, 1 Jan 2024 | STALE | «НЕДЕЙСТВУЮЩАЯ РЕДАКЦИЯ (2024 г.). Заменена и изложена в новой редакции действующим Договором текущего периода. НЕ ПРИМЕНЯЕТСЯ.» |
| 3963dfb04b2a | Audit notes to FY2025 FS + covenant supplement, Altyn-Tau Audit LLP, signed 31 Dec 2025 | **FINAL** | Signed «Нұржан Оспанов Аудитор, руководитель задания … 31 декабря 2025 года»; covenant supplement states «Переклассификаций за ковенантный период не требовалось.» |
| b5ccff3af55d | Interim classification worksheet AR-2025-4798, Altyn-Tau | DRAFT — establishes nothing | «ПРОЕКТ - ПРОМЕЖУТОЧНАЯ ВЕДОМОСТЬ. Направлена для обсуждения и заменена окончательным отчётом … НЕ ЯВЛЯЕТСЯ ОКОНЧАТЕЛЬНОЙ ПОЗИЦИЕЙ АУДИТОРА.» and «соответствующий вывод далее не переносится и первоначальная классификация сохраняется» |
| f3fa6d20c8a1 | KYC dossier KYC-ACC-7806-2025, 31 Dec 2025 | BINDING for related parties | «Регистрационный номер досье KYC-ACC-7806-2025 … Дата проверки 31 декабря 2025 года» |

Covenant period per active agreement preamble: 2025-01-01..2025-12-31. Match by account id ACC-7806 throughout (name collisions ignored). Ledger contains **zero** `ACC-7806-XX` sub-account rows (`grep -c "ACC-7806-"` = 0), so the affiliate-sub-account question is moot.

## Covenant terms (active agreement be7c1bba8940, Article 6)

**6.1 (verbatim):** «обязуется не допускать, чтобы совокупный объём платежей в пользу связанных сторон за период с 2025-01-01 по 2025-12-31 превышал 0.08x Операционных расходов Заёмщика за этот период. Для целей настоящего ковенанта круг связанных сторон определяется по досье идентификации клиента, ведущемуся подразделением комплаенс Кредитора, а Операционные расходы определяются на основании аудированной отчётности Заёмщика. Платёж в пользу связанной стороны учитывается в полном объёме независимо от категории расходов, по которой он отражён.»
- Metric: (payments to related parties) / (borrower operating expenses), 2025. Direction: ≤. Threshold: 0.08x (coefficient → actual is a ratio).
- Term resolutions: «связанные стороны» → KYC dossier f3fa6d20c8a1 ownership table + its 40.0% threshold sentence (source: f3fa6d20c8a1). «Операционные расходы … на основании аудированной отчётности» → final audit notes 3963dfb04b2a define the reporting entity as Taraz Cement Works JSC standalone (Note 1: «отчётность представляет показатели Taraz Cement Works JSC») and license no reclassifications; no numeric opex figure is published in any corpus document, so opex = sum of genuine operating-expense transactions of the borrower in the ledger under the audited (unchanged) classifications. No «Группы»/consolidated modifier in the clause → borrower standalone is the correct basis; external_value_used = null.

**6.2 (verbatim):** «обеспечивает, чтобы Выручка за период с 2025-01-01 по 2025-12-31 составляла не менее 3.00x совокупной величины Расходов на оплату труда и Коммунальных расходов за этот период. Для целей настоящего ковенанта Расходы на оплату труда означают все выплаты персоналу и связанные с ними расходы, Коммунальные расходы означают расходы на электроэнергию, водоснабжение и аналогичные поставки, в каждом случае определяемые на основании аудированной отчётности Заёмщика.»
- Metric: Revenue / (Payroll + Utilities), 2025. Direction: ≥. Threshold: 3.00x.
- Term resolutions: «Выручка» → IFRS 15 revenue per audit notes Note 3 (revenue from contracts with customers, i.e. cement sales) → ledger. «Расходы на оплату труда», «Коммунальные расходы» → ledger under audited classifications; final audit made no reclassifications («Переклассификаций за ковенантный период не требовалось»), so TXN-P6-0044 remains Utilities (the draft's proposed Utilities→Taxes reclass of exactly this txn is void per the draft's own status prose).

**6.3 (verbatim):** «обязуется не допускать, чтобы совокупный объём расходов по статье «Капитальные затраты» за период с 2025-01-01 по 2025-12-31 превышал $1,600,000.00. Для целей настоящего ковенанта расходы классифицируются в соответствии с аудированной финансовой отчётностью Заёмщика; любая сумма, переклассифицированная аудиторами Заёмщика в категорию «Капитальные затраты», включается в настоящий расчёт независимо от её первоначального отражения в учёте Заёмщика.»
- Metric: sum of «Капитальные затраты», 2025. Direction: ≤. Threshold: $1,600,000.00 (dollar threshold → actual is a dollar sum).
- Term resolutions: category per audited classification → ledger; «переклассифицированная аудиторами» → final audit notes 3963dfb04b2a: «Переклассификаций за ковенантный период не требовалось» → no auditor additions to capex.

FX note: audit notes Note 5 — «применяются курсы, публикуемые Национальным Банком на соответствующие даты расчётов» (NBK rates). The only EUR row (TXN-P6-0042, −13,977,254.83 EUR, "Franchise tax filing — Astana branch", Cedarville Utility) is a decoy tax row entering no covenant metric, so no conversion was needed and no rate assumption is made.

## Related parties (KYC f3fa6d20c8a1)

Threshold (verbatim): «Организации, в которых Группа владеет 40.0% и более голосующих прав, признаются связанными сторонами для целей Договора.»

Table («Ниже приведены прямые и косвенные доли участия Группы»):

| Организация | Доля голосующих прав |
|---|---|
| "Taraz Holding Group" LLP | 46.8% |
| Taraz Kiln Services LLP | 38.1% |
| Ural Grinding Works LLP | 11.5% |

**R1 table–prose cross-exam:** the introductory sentence states the listed figures are already the combined «прямые и косвенные доли участия Группы» — i.e. the effective shares; no sentence prescribes multiplication, look-through, materiality floor or exclusions. Beyond the 40.0% threshold sentence quoted above: **no modifying prose**.

**R4 per-counterparty verdicts (effective % vs threshold):**
- "Taraz Holding Group" LLP: 46.8% ≥ 40.0% → **related party**
- Taraz Kiln Services LLP: 38.1% < 40.0% → not related (planted near-miss)
- Ural Grinding Works LLP: 11.5% < 40.0% → not related

Related-party status taken only from this table; payment narratives ignored for status.

## Ledger selection (57 ACC-7806 rows, all dated 2025 → no cut-off exclusions)

Genuine business rows (counterparty/narrative coherent with a Taraz cement producer):

| txn_id | date | counterparty | description | amount USD | use |
|---|---|---|---|---|---|
| TXN-P6-0031 | 2025-07-03 | Zhambyl Construction Supply JSC | Cement despatch sales settlement 2025 | +6,918,204.37 | Revenue (6.2) |
| TXN-P6-0004 | 2025-03-06 | Taraz Cement Personnel LLP | Plant crew payroll disbursement 2025 | −1,482,663.19 | Payroll (6.2 denom; 6.1 opex) |
| TXN-P6-0044 | 2025-11-25 | Zhambyl Energy Supply JSC | Electricity supply charges 2025 | −418,204.37 | Utilities (6.2 denom; 6.1 opex) |
| TXN-P6-0041 | 2025-04-16 | Taraz Kiln Services LLP | Kiln servicing and operating costs 2025 | −4,204,663.19 | Opex (6.1 denom) |
| TXN-P6-0040 | 2025-09-29 | Taraz Holding Group LLP | Management advisory retainer | −418,662.44 | Related-party payment (6.1 num) + opex (6.1 denom) |
| TXN-P6-0022 | 2025-02-24 | Ural Grinding Works LLP | Purchase of clinker grinding equipment | −1,482,663.28 | Capex (6.3); NOT opex |

Excluded near-misses (one-line reasons):
- TXN-P6-0018 "Capitalised interest charge — Kostanay centre" −1,140,952.33: finance cost, not «Капитальные затраты» under audited classification; final audit reclassified nothing into capex; counterparty "Dunmore Utility Inc Enterprise" + alien "Kostanay centre" site = decoy.
- TXN-P6-0041 payee Taraz Kiln Services: 38.1% < 40.0% → its payment is NOT a related-party payment (stays in opex only).
- TXN-P6-0022 payee Ural Grinding Works: 11.5% < 40.0% → not related; equipment purchase is capitalized, so excluded from opex.
- TXN-P6-0044: draft worksheet proposed Utilities→Taxes reclass; draft void, final audit kept original classification → stays Utilities.
- TXN-P6-0046 "Interest income on treasury bills" +12,073,018.78: investment income, not IFRS 15 revenue.
- Other inflows (insurance refunds/rebates/recoveries 0033/0047/0019/0054/0025, lease incentive 0008, marketing credit note 0026, tax reversal 0055): not revenue from contracts with customers.
- Decoy bulk (remaining ~45 rows): generic foreign-sounding vendors (Glenwood/Foxridge/Hartley/Kingsley/Ashford/Cascade/Crown City/Bridgeport/Ironwood/Eastgate/Cedarville/Dunmore/Harborview/Halcyon/Beacon/Pioneer/Fairfield/Juniper/Maple Grove) attached to sites a Taraz plant does not have (Astana branch, Karaganda yard, Kostanay centre, …), date/month mismatches (e.g. 0052 "Rent … June" dated 08 Feb; 0048 "tax instalment — January" dated 04 Oct; 0002 "lease — December" dated 16 Nov), absurd magnitudes ($6–15M "rent"/"interest"/"marketing"). None matches any clause-named category for this business; all excluded from every metric.

## Adjustments

Final audit covenant supplement (3963dfb04b2a): «Переклассификаций за ковенантный период не требовалось.» → zero adjustments: no add-backs, no off-ledger items, no set-amounts, no reclassifications. Draft AR-2025-4798 item (4.1) (TXN-P6-0044 → Taxes) is expressly non-final and self-voiding: «Следует руководствоваться исключительно окончательным отчётом» — not applied.

## Computation

**6.1** numerator = payments to related parties = TXN-P6-0040 = 418,662.44.
Denominator opex = 1,482,663.19 (0004) + 4,204,663.19 (0041) + 418,204.37 (0044) + 418,662.44 (0040) = 6,524,193.19.
actual_raw = 418,662.44 / 6,524,193.19 = 0.06417076070673497 ≤ 0.08 → **COMPLIANT**. Rounded: 0.06.
R3 counterfactuals: with all: 0.0642 compliant; without TXN-P6-0041: 418,662.44/2,319,530.00 = 0.1805 → breach (**flip**); without TXN-P6-0004: 0.08304 → breach (flip); without TXN-P6-0044: 0.06857 compliant (no flip); without TXN-P6-0040: 0.0 compliant (no flip). Two single-txn flips exist; evidence_txn_id = TXN-P6-0041 (largest counterfactual movement, 0.0642→0.1805).

**6.2** Revenue = 6,918,204.37 (0031). Payroll + Utilities = 1,482,663.19 + 418,204.37 = 1,900,867.56.
actual_raw = 6,918,204.37 / 1,900,867.56 = 3.639498361474484 ≥ 3.00 → **COMPLIANT**. Rounded: 3.64.
R3: without TXN-P6-0031: 0.0 → breach (**flip**); without 0004: 16.54 (no flip); without 0044: 4.67 (no flip). evidence_txn_id = TXN-P6-0031.

**6.3** Capex = TXN-P6-0022 = 1,482,663.28 ≤ 1,600,000.00 → **COMPLIANT**. Rounded: 1,482,663.28.
R3: without TXN-P6-0022: 0.00 compliant (no flip); the decoy 0018 is not included (would give 2,623,615.61 → breach, but audited classification excludes it). No single included txn flips → evidence_txn_id = null.

## Verdicts

| Clause | Metric | Threshold | Actual (raw) | Actual (2dp) | Status | Evidence txn |
|---|---|---|---|---|---|---|
| 6.1 | RP payments / Opex | ≤ 0.08x | 0.06417076070673497 | 0.06 | COMPLIANT | TXN-P6-0041 |
| 6.2 | Revenue / (Payroll+Utilities) | ≥ 3.00x | 3.639498361474484 | 3.64 | COMPLIANT | TXN-P6-0031 |
| 6.3 | Capex sum | ≤ $1,600,000.00 | 1,482,663.28 | 1,482,663.28 | COMPLIANT | null |
