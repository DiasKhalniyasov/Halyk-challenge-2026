# Independent re-derivation — Scenario P8 · Kyzylorda Drilling Services JSC · ACC-7808 · FY2025

Sources used: /pipeline/data/txt/{22c1707dad45,6387d5cd9c00,61dfc54675dc,bf9b7bffc514,edfab0e95f79}.txt and /master_ledger_2025.csv only.

## Documents

| File | Type | Verdict | Proving line (verbatim) |
|---|---|---|---|
| 61dfc54675dc | Credit agreement, ed. 2025-01-01 | ACTIVE | «Старший обеспеченный заём г. Алматы · от 1 января 2025 года … Ковенантного периода с 2025-01-01 по 2025-12-31» — no supersession banner |
| edfab0e95f79 | Credit agreement, ed. 2024-01-01 | STALE | «НЕДЕЙСТВУЮЩАЯ РЕДАКЦИЯ (2024 г.). Заменена и изложена в новой редакции действующим Договором текущего периода. НЕ ПРИМЕНЯЕТСЯ.» |
| 22c1707dad45 | KYC dossier KYC-ACC-7808-2025 | BINDING (related-party policy) | «Регистрационный номер досье | KYC-ACC-7808-2025 … Дата проверки 31 декабря 2025 года» |
| bf9b7bffc514 | Audit notes to FY2025 FS, Turan Verity Audit LLP | FINAL, BINDING | Signed «Нұржан Оспанов … 31 декабря 2025 года»; no draft banner; contains «ДОПОЛНЕНИЕ О СОБЛЮДЕНИИ КОВЕНАНТОВ» |
| 6387d5cd9c00 | Interim audit worksheet AR-2025-6894 | DRAFT — establishes nothing | «ПРОЕКТ - ПРОМЕЖУТОЧНАЯ ВЕДОМОСТЬ … НЕ ЯВЛЯЕТСЯ ОКОНЧАТЕЛЬНОЙ ПОЗИЦИЕЙ АУДИТОРА.» and «Настоящая ведомость полностью заменяется отчётом … соответствующий вывод далее не переносится и первоначальная классификация сохраняется.» |

Covenant period: 2025-01-01..2025-12-31 (active agreement preamble). All 57 ACC-7808 ledger rows are dated inside the period; no cut-off exclusions. No sub-account rows exist (`grep -c "ACC-7808-"` = 0), so no affiliate-account question arises.

## Covenant terms (active agreement, Article 6, verbatim + resolutions)

**6.1** «Заёмщик … обязуется не допускать, чтобы Совокупные обязательства по персоналу по состоянию на 2025-12-31 превышали $4,000,000.00. … Совокупные обязательства по персоналу означают сумму (а) всех расходов на оплату труда, понесённых Заёмщиком за период с 2025-01-01 по 2025-12-31, независимо от того, отражены ли соответствующие суммы в его операционных записях, и (б) совокупного обязательства Заёмщика по любой программе выходных пособий, сокращения или удержания персонала, действующей на 2025-12-31, как раскрыто в примечаниях к отчётности Заёмщика, независимо от наступления срока платежа по такой программе.»
- Metric: dollar sum; direction: <= $4,000,000.00; period 2025.
- Term resolutions: «расходы на оплату труда» → ledger debits whose description is payroll for this drilling business; «независимо от того, отражены ли … в операционных записях» → final audit note 8.1 (set-amount for empty ledger row); «как раскрыто в примечаниях к отчётности» → final audit note 7.1 (off-ledger severance liability $918,447.52).

**6.2** «…не допускать, чтобы совокупный объём расходов по статье «Капитальные затраты» за период с 2025-01-01 по 2025-12-31 превышал $2,100,000.00. Для целей настоящего ковенанта расходы классифицируются в соответствии с аудированной финансовой отчётностью Заёмщика; любая сумма, переклассифицированная аудиторами Заёмщика в категорию «Капитальные затраты», включается в настоящий расчёт независимо от её первоначального отражения в учёте Заёмщика.»
- Metric: dollar sum; direction: <= $2,100,000.00; period 2025.
- Term resolutions: «аудированной финансовой отчётностью» → bf9b7bffc514 (final notes). It contains NO reclassification into «Капитальные затраты» (its only adjustments are 7.1 severance and 8.1 payroll set-amount), so classification falls back to ledger descriptions. Draft 6387d5cd9c00 contains no capex reclass either (its only item is consultancy→payroll) and would be void regardless.

**6.3** «…не допускать, чтобы совокупные Ограниченные платежи в пользу аффилированных лиц за период с 2025-01-01 по 2025-12-31 превышали 0.04x от выручки за тот же период. Отнесение контрагента к аффилированным лицам определяется в соответствии с политикой в отношении связанных сторон, зафиксированной в досье Заёмщика по идентификации клиента, а не назначением платежа.»
- Metric: ratio; direction: <= 0.04; period 2025.
- Term resolutions: «аффилированные лица» → KYC dossier 22c1707dad45 ownership table + its ≥38.0% rule (below); «Ограниченные платежи» → debit outflows from ACC-7808 to counterparties the KYC classifies as related (payment narrative irrelevant per clause); «выручка» → agreement Art. 1 defers undefined capitalized terms to IFRS; audit Note 3 confirms IFRS 15 revenue = consideration from contracts with customers in ordinary activity. For this drilling-services borrower the sole ledger revenue row is TXN-P8-0015 (drilling services sales settlement, KazMunayGas Exploration JSC, +$7,884,663.19). Non-revenue credits excluded: interest income/credits (0012, 0020, 0049), deposit returns (0038, 0045, 0051), refunds/rebates/credit notes (0013, 0023, 0022, 0054, 0029, 0009, 0047), insurance recoveries/returns (0052, 0036, 0010), sublet rent (0037), «Marketing co-operative funding received» (0007 — not drilling revenue).

## Related parties (KYC 22c1707dad45)

Threshold quote: «Организации, в которых Группа владеет 38.0% и более голосующих прав, признаются связанными сторонами для целей Договора.»

Table (Доля голосующих прав): Kyzylorda Drilling Personnel LLP 36.2% · Syrdarya Capital Holding, LLP 44.6% · Ural Rig Manufacturing LLP 10.7%.

R1 table–prose cross-exam: the only modifying sentence is «Ниже приведены прямые и косвенные доли участия Группы в организациях-контрагентах по состоянию на дату проверки.» — i.e. the table values ALREADY combine direct and indirect holdings; no effective-share multiplication, no materiality floor, no other computation basis anywhere in the dossier. Otherwise: no modifying prose.

R4 per-counterparty verdicts (table % used as-is per R1):
- Kyzylorda Drilling Personnel LLP: 36.2% < 38.0% → NOT related (deliberate near-miss; its payroll payments stay out of 6.3).
- Syrdarya Capital Holding, LLP: 44.6% >= 38.0% → RELATED.
- Ural Rig Manufacturing LLP: 10.7% < 38.0% → NOT related (its rig purchase stays out of 6.3).

## Ledger selection (57 rows, all account_id exactly ACC-7808, all dated 2025)

Included:
- 6.1(a) payroll: TXN-P8-0005 2025-02-06 Kyzylorda Drilling Personnel LLP «Field crew payroll disbursement 2025» −$2,418,663.27; TXN-P8-0031 2025-12-04 Kyzylorda Drilling Personnel LLP «Rotational staff payroll settlement Q4 2025» amount empty → set to $884,204.16 by final audit 8.1.
- 6.2 capex: TXN-P8-0030 2025-07-30 Ural Rig Manufacturing LLP «Purchase of drilling rig equipment» −$1,918,204.36.
- 6.3 numerator: TXN-P8-0016 2025-09-17 Syrdarya Capital Holding LLP «Management advisory retainer» −$342,118.65 (related solely via KYC ownership, not narrative).
- 6.3 denominator: TXN-P8-0015 2025-05-14 KazMunayGas Exploration JSC «Drilling services sales settlement 2025» +$7,884,663.19.

Excluded near-misses (one-line reasons):
- TXN-P8-0016 as payroll for 6.1: draft-only reclassification; the draft itself states the conclusion «далее не переносится и первоначальная классификация сохраняется» and the FINAL notes do not carry it → stays consultancy, out of 6.1 (it is still counted in 6.3 as a related-party payment, which does not depend on classification).
- Counterparties named «Payroll» with non-payroll descriptions: TXN-P8-0038 (rent deposit returned, credit), TXN-P8-0014 (construction insurance), TXN-P8-0027 (antenna mast lease), TXN-P8-0052 (insurance premium return) — category binds to description, not counterparty name.
- Lease/rent instalments (0001, 0055, 0026, 0027, 0044) are opex, not «Капитальные затраты».
- Payments to Kyzylorda Drilling Personnel LLP (0005, 0031) excluded from 6.3: 36.2% < 38.0% → not related. TXN-P8-0030 (Ural Rig, 10.7%) likewise excluded from 6.3.
- EUR rows TXN-P8-0041 (telecom leased line) and TXN-P8-0025 (interest on working capital line) fall in no covenant category, so no FX conversion is required (documents' FX note: audit Note 5 — NBK rates on transaction dates — would apply if it were).

Decoy bulk: the remaining ~45 rows are marketing/rent/utilities/taxes/insurance/interest lines with generic foreign-sounding vendors and month/date mismatches; none match any clause-named category (payroll, capex, related-party payment, drilling revenue). Summarized, not itemized.

## Adjustments (final audit bf9b7bffc514 only)

- 7.1: «совокупное обязательство по программе выходных пособий в размере $918,447.52 раскрывается и не отражается отдельной операцией в бухгалтерской книге.» → add $918,447.52 to 6.1 component (b), off-ledger.
- 8.1: «Операция TXN-P8-0031 … сумма не отражена в выгрузке реестра; фактическая сумма операции составляет $884,204.16 (расход).» → set-amount for the empty ledger row, included in 6.1(a).
- Draft 6387d5cd9c00 item 4.1 (TXN-P8-0016 → payroll): VOID, not carried into final; original classification stands.

## Computation

**6.1** = 2,418,663.27 (TXN-P8-0005) + 884,204.16 (TXN-P8-0031 per 8.1) + 918,447.52 (severance per 7.1) = **4,221,314.95** > 4,000,000.00 → **BREACH** (excess 221,314.95).
R3 counterfactuals: with all: 4,221,314.95 breach; without TXN-P8-0005: 1,802,651.68 compliant (flip); without TXN-P8-0031: 3,337,110.79 compliant (flip); severance 7.1 is a note disclosure, not a txn. Two txns individually flip; the largest flipping contributor TXN-P8-0005 is reported as evidence (TXN-P8-0031 also flips — recorded here). Rejected draft-reclass variant would have been 4,563,433.60 (breach either way).

**6.2** = 1,918,204.36 (TXN-P8-0030) ≤ 2,100,000.00 → **COMPLIANT** (headroom 181,795.64).
R3: removing the only included txn lowers the sum (0 → still compliant); no reverted candidate raises it above threshold → no single-txn flip → evidence null.

**6.3** = 342,118.65 (TXN-P8-0016) / 7,884,663.19 (TXN-P8-0015) = **0.0433903949675…** > 0.04 → **BREACH** (0.04 × revenue = 315,386.53 allowed vs 342,118.65 paid).
R3: with TXN-P8-0016: 0.043390 breach; without: 0/7,884,663.19 = 0 compliant → flip → evidence TXN-P8-0016. (Removing revenue row TXN-P8-0015 does not produce compliance.)

## Verdicts

| Clause | Metric | Threshold | Actual (raw) | Actual (2dp) | Status | Evidence txn |
|---|---|---|---|---|---|---|
| 6.1 | Total personnel obligations, USD | <= 4,000,000.00 | 4,221,314.95 | 4,221,314.95 | BREACH | TXN-P8-0005 (TXN-P8-0031 also flips) |
| 6.2 | «Капитальные затраты», USD | <= 2,100,000.00 | 1,918,204.36 | 1,918,204.36 | COMPLIANT | — |
| 6.3 | Related-party payments / revenue | <= 0.04x | 0.04339039496752429 | 0.04 | BREACH | TXN-P8-0016 |
