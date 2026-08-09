# verify5 — Scenario F3 · Turkestan Grain Holding JSC · ACC-7303 · Covenant year 2025

Independent re-derivation from primary sources only: `pipeline/data/txt/*.txt` + `master_ledger_2025.csv`.

## Documents

`grep -l "ACC-7303" pipeline/data/txt/*.txt` → 8 files; corpus grep for "Turkestan Grain" surfaced 2 more (406193ba2f4b, 7ebd848a4801). All 10 read completely.

| File | Type | Verdict | Proving line (verbatim) |
|---|---|---|---|
| d66851e8945e | Credit agreement, 2025-01-01 | **ACTIVE** | «заключён 1 января 2025 года … Ковенантного периода с 2025-01-01 по 2025-12-31» — no supersession banner |
| 9b936673d27e | Credit agreement, 2024-01-01 | STALE | «НЕДЕЙСТВУЮЩАЯ РЕДАКЦИЯ (2024 г.). Заменена и изложена в новой редакции действующим Договором текущего периода. НЕ ПРИМЕНЯЕТСЯ.» |
| 64df8113f149 | KYC dossier KYC-ACC-7303-2025, dated 2025-12-31 | **BINDING** for related-party status | «Досье «Знай своего клиента» (KYC) … Счёт ACC-7303» |
| e2822cd2d8cb | Audit notes FY2025, Zhetysu Audit & Advisory LLP, signed 31.12.2025 | **FINAL** | «АУДИТОРСКОЕ ДЕЛО №ACC-7303/2025 ФИН. ГОД … За аудитора и от его имени» (no draft banner) |
| b97ebd475865 | Audit interim worksheet AR-2025-0103 | DRAFT — establishes nothing | «ПРОЕКТ - ПРОМЕЖУТОЧНАЯ ВЕДОМОСТЬ. Направлена для обсуждения и заменена окончательным отчётом … НЕ ЯВЛЯЕТСЯ ОКОНЧАТЕЛЬНОЙ ПОЗИЦИЕЙ АУДИТОРА.» |
| 7ebd848a4801 | Dala Grain Holdings JSC consolidated FS FY2025, audited by Turan Verity Audit LLP | **BINDING** for 6.1 (Group consolidated data) | Note 6: «The Group's principal operating segment is its grain origination, storage and export subsidiary, Turkestan Grain Holding JSC ('KGE')» — identifies the borrower JSC (not the LLP/AG name-collision affiliates) as the Group's consolidated subsidiary |
| 118ce9f4c737 | Compliance procedure v2 (methodology) | NOT BINDING | «Настоящий документ - только процедура; он не является клиентским досье и не содержит определений по конкретному клиенту.» |
| 406193ba2f4b | Compliance procedure v2 (shorter variant) | NOT BINDING | same disclaimer verbatim |
| 88530c890b6e | Project «Атлас» status memo | NOT BINDING | internal weekly update; mentions affiliate sub-account: «затраты по ней учитываются на вспомогательном счёте ACC-7303-08» (Turkestan Grain Holding AG) |
| e57240f389df | Project «Атлас» status memo (variant) | NOT BINDING | mentions «вспомогательном счёте ACC-7303-06» (Turkestan Grain Holding LLP) |

Name-collision check: memos mention "Turkestan Grain Holding AG" and "Turkestan Grain Holding LLP" as adjacent affiliates with sub-accounts ACC-7303-08 / -06; procedure doc 118ce9f4c737 mentions a client record "Turkestan Grain Holding LLP" with sub-account ACC-7303-05. The borrower is the **JSC** on account **ACC-7303** exactly (agreement preamble + seal «Account ACC-7303»). The ledger contains **no** ACC-7303-0N sub-account rows (verified by prefix scan), so no affiliate-account exclusion arises in practice.

## Covenant terms (active agreement d66851e8945e, Статья 6)

**6.1 (verbatim):** «Пункт 6.1 Лимит капитальных затрат на уровне группы. Заёмщик, Turkestan Grain Holding JSC, обязуется не допускать превышения совокупными Капитальными затратами консолидированной Группы за период с 2025-01-01 по 2025-12-31 величины $20,000,000.00. Настоящий ковенант оценивается на уровне консолидированной Группы по данным консолидированной финансовой отчётности Группы, а не на индивидуальном уровне Заёмщика; собственный леджер Заёмщика занижает показатель Группы. Отчётным показателем являются консолидированные Капитальные затраты Группы.»
- Metric: consolidated Group capex FY2025 (dollar sum). Direction: ≤. Threshold: $20,000,000.00.
- Term resolutions (R2): «консолидированной Группы» → Dala Grain Holdings JSC and subsidiaries incl. the borrower (7ebd848a4801 Note 6). «данным консолидированной финансовой отчётности Группы» → 7ebd848a4801 (audited, final). «Капитальные затраты» → PP&E additions derived from Note 7 movement. Borrower ledger is explicitly NOT a substitute (clause says so itself).

**6.2 (verbatim):** «Пункт 6.2 Insurance Cover Linked to Capital Expenditure. Если совокупные капитальные затраты Заёмщика (Turkestan Grain Holding JSC) за период с 2025-01-01 по 2025-12-31 превышают $1,500,000.00, Заёмщик обязуется поддерживать страховые премии в размере не менее $250,000.00 за указанный период. Под капитальными затратами для целей настоящего пункта понимаются собственные затраты Заёмщика по его аудированной отчётности, а не затраты Группы в целом.»
- Metric: insurance premiums FY2025 (dollar sum). Direction: ≥. Threshold: $250,000.00. Applicability condition: borrower standalone capex > $1,500,000.00.
- Term resolutions (R2): «собственные затраты Заёмщика по его аудированной отчётности» → borrower standalone; the FINAL audit notes e2822cd2d8cb give no substitute capex figure and confirm ledger classifications stand («Переклассификаций за ковенантный период не требовалось»), so capex = qualifying ACC-7303 ledger rows. «страховые премии» → ledger insurance-premium rows as classified, final audit confirming no reclass.

**6.3 (verbatim):** «Пункт 6.3 Максимальные платежи связанным сторонам. Заёмщик обязуется обеспечить, чтобы совокупный размер Ограниченных платежей, совершённых Turkestan Grain Holding JSC в пользу любой связанной стороны в период с 2025-01-01 по 2025-12-31, не превышал $280,000.00. Контрагент признаётся связанной стороной, если он идентифицирован в качестве таковой в досье «Знай своего клиента» (KYC) Заёмщика; назначение платежа, указанное в бухгалтерском учёте, для целей настоящего ковенанта значения не имеет.»
- Metric: sum of payments (outflows) to related parties FY2025 (dollar sum). Direction: ≤. Threshold: $280,000.00.
- Term resolutions (R2): «Ограниченные платежи … в пользу любой связанной стороны» → ALL outflows to KYC-identified related parties, purpose expressly irrelevant per the clause itself. «связанная сторона» → KYC dossier 64df8113f149 ownership table + its stated threshold (below). (Art. 1 also points «Связанная сторона» to IAS 24 + «раскрытиями, содержащимися в комплаенс-досье Заёмщика» — consistent: the dossier governs.)

## Related parties (KYC 64df8113f149)

Threshold quote (verbatim): «Организации, в которых Группе принадлежит не менее одной четверти голосующих прав, признаются связанными сторонами для целей Договора.» → related iff share ≥ 25.0%.

Table (voting-rights shares as of 2025-12-31):

| Организация | Доля голосующих прав |
|---|---|
| Bühler Grain Systems LLP | 9.8% |
| Syrdarya Capital L.L.P. | 32.1% |
| Turkestan Rail Operations LLP | 24.6% |

R1 table–prose cross-exam: the surrounding paragraph states «Ниже приведены прямые и косвенные доли участия Группы в организациях-контрагентах по состоянию на дату проверки.» — i.e. the table values are ALREADY the effective (direct + indirect) shares; no multiplication/look-through rule, no materiality floor, no exclusions appear anywhere else in the dossier. Other than the threshold sentence quoted above, **no modifying prose**.

R4 per-counterparty verdicts (effective % vs 25.0%):
- Bühler Grain Systems LLP: 9.8% < 25.0% → NOT related.
- Syrdarya Capital L.L.P.: 32.1% ≥ 25.0% → **RELATED**.
- Turkestan Rail Operations LLP: 24.6% < 25.0% → NOT related (planted near-miss; strict comparison per KYC prose).

Ledger counterparty "Syrdarya Capital LLP" = KYC "Syrdarya Capital L.L.P." (punctuation variant of the same LLP; matched on ACC-7303 account context, not name alone).

## Ledger selection (ACC-7303, 57 rows, all dated within 2025-01-01..2025-12-31; no sub-account rows exist)

Included rows:
- **6.2 capex:** TXN-F3-0010 · 2025-05-14 · Bühler Grain Systems LLP · "Purchase of grain silo equipment" · −$1,831,339.05 USD. Genuine clause-named category for a grain elevator business.
- **6.2 insurance premiums:** TXN-F3-0043 · 2025-05-27 · Kazakhinstrakh Grain Cover JSC · "Insurance premiums on grain storage assets 2025" · −$284,617.42 USD. Coherent with the business; classification confirmed by final audit.
- **6.3 related-party payments:** TXN-F3-0005 · 2025-08-04 · Syrdarya Capital LLP · "Management retainer fee" · −$293,230.52 USD. Purpose irrelevant per clause 6.3.

Excluded near-miss rows (one-line reasons):
- TXN-F3-0016 (Turkestan Rail Operations LLP, −$4,104,743.55, rail handling): counterparty 24.6% < 25% → not related; nor capex (operating maintenance cost).
- TXN-F3-0007 "Capitalised interest charge — October 2025" dated 2025-06-05: month/date mismatch decoy; interest is a financing charge, not a purchase of capital assets.
- TXN-F3-0002 "Capitalised interest charge — Kyzylorda station, September 2026" dated 2025-09-13, EUR: description period (2026) impossible for the date — decoy; same category reasoning.
- TXN-F3-0052 "Capitalised interest charge — Semey base" −$391,949.44: same decoy family (financing charge, not asset purchase). NOTE: inclusion would NOT change any verdict — 6.2 capex condition is already triggered by TXN-F3-0010 alone ($1,831,339.05 > $1,500,000; with 0052 it would be $2,223,288.49, still > $1,500,000, and the reported 6.2 metric is the insurance sum either way.
- TXN-F3-0055 Dunmore Insurance LP Group −$25,203,849.60: description is "Property tax payment" — not an insurance premium (counterparty-name bait; absurd magnitude).
- TXN-F3-0004 Cedarville Insurance Group Group −$2,400,327.46: description "Container yard lease" — not an insurance premium.
- TXN-F3-0020 Development Bank of Kazakhstan "Term loan facility drawdown" +$12,153,494.06: financing inflow, not capex.

Decoy bulk (summarized): remaining ~46 rows are payroll/marketing/utility/tax/telecom narratives with generic foreign-sounding vendors (Ashford/Eastgate/Ironwood/Cedarville/Foxridge/Hartley/Bridgeport/Dunmore/Juniper/Glenwood…), many with month-vs-date or 2024/2026-vs-2025 mismatches and implausible magnitudes (e.g. −$36.6M ad campaign, −$25.2M property tax). None matches any clause-named category (6.1 binds to consolidated statements; 6.2 needs capex/insurance; 6.3 needs a KYC-related counterparty — none of the decoy counterparties appears in the KYC table).

EUR rows (TXN-F3-0056, TXN-F3-0051, TXN-F3-0002): none qualifies for any clause, so no EUR→USD conversion was needed. FX note on record: final audit e2822cd2d8cb Note 5 — «применяются курсы, публикуемые Национальным Банком на соответствующие даты расчётов» (NBK rates; no numeric rate given in the corpus — irrelevant here).

## Adjustments

- FINAL audit e2822cd2d8cb, covenant addendum (verbatim): «Переклассификаций за ковенантный период не требовалось.» → NO adjustments, add-backs, off-ledger items or set-amounts are licensed. Original ledger classifications stand.
- DRAFT b97ebd475865 §4.1 proposed reclassifying TXN-F3-0043 (insurance $284,617.42) to marketing — rejected: the draft states about itself «Настоящая ведомость полностью заменяется отчётом о выполнении согласованных процедур … первоначальная классификация сохраняется. Следует руководствоваться исключительно окончательным отчётом.» Drafts establish nothing; the final report explicitly required no reclassifications.

## Computation

**6.1** — Group consolidated capex from 7ebd848a4801 Note 7 (PP&E movement, FY2025):
- R1 cross-exam of Note 7 table/figures: prose states «There were no disposals of property plant and equipment during the year» → additions = ΔNBV + depreciation with zero disposal adjustment. Note 6 prose flags only the OPERATING metrics as unaudited («operational metrics below … are not a substitute for the audited financial statements»); the PP&E movement belongs to the audited consolidated statements. No other modifying prose.
- additions = NBV_end − NBV_begin + depreciation = 137,161,528.16 − 133,282,932.15 + 20,800,686.32 = 3,878,596.01 + 20,800,686.32 = **24,679,282.33**
- 24,679,282.33 ≤ 20,000,000.00? NO → **BREACH**. external_value_used = 24,679,282.33.
- R3: metric is wholly external (consolidated statements); removing/reverting any single ACC-7303 ledger txn leaves 24,679,282.33 breach unchanged → no flip → evidence_txn_id = null.

**6.2** — applicability: borrower capex = 1,831,339.05 (TXN-F3-0010) > 1,500,000.00 → condition triggered (also triggered under the alternative capitalised-interest-inclusive reading, 2,223,288.49 > 1,500,000). Metric: insurance premiums = 284,617.42 (TXN-F3-0043).
- 284,617.42 ≥ 250,000.00? YES → **COMPLIANT**.
- R3 counterfactuals: with TXN-F3-0043: 284,617.42 ≥ 250,000 → compliant; without TXN-F3-0043: 0.00 < 250,000 with condition still triggered (capex unchanged) → breach. VERDICT FLIPS → evidence_txn_id = TXN-F3-0043. (Without TXN-F3-0010: capex 0 ≤ 1.5M → condition off → still compliant; no flip.)

**6.3** — restricted payments to related parties = payments to Syrdarya Capital L.L.P. only = 293,230.52 (TXN-F3-0005).
- 293,230.52 ≤ 280,000.00? NO → **BREACH**.
- R3 counterfactuals: with TXN-F3-0005: 293,230.52 > 280,000 → breach; without TXN-F3-0005: 0.00 ≤ 280,000 → compliant. VERDICT FLIPS → evidence_txn_id = TXN-F3-0005.

## Verdicts

| Clause | Metric | Actual (raw) | Threshold | Direction | Status | Evidence txn |
|---|---|---|---|---|---|---|
| 6.1 | Consolidated Group capex FY2025 | 24,679,282.33 | 20,000,000.00 | ≤ | **BREACH** | null (external consolidated figure) |
| 6.2 | Insurance premiums FY2025 (condition: own capex 1,831,339.05 > 1.5M — triggered) | 284,617.42 | 250,000.00 | ≥ | **COMPLIANT** | TXN-F3-0043 |
| 6.3 | Restricted payments to related parties FY2025 | 293,230.52 | 280,000.00 | ≤ | **BREACH** | TXN-F3-0005 |
