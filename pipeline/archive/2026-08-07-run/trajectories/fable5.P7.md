# P7 · Atyrau Pipeline Services JSC · ACC-7807 · covenant year 2025 — blind re-derivation (fable5)

Sources used: `pipeline/data/txt/*.txt` (5 files matched by `grep -l "ACC-7807"`) + `master_ledger_2025.csv` (56 rows with account_id ACC-7807; no sub-accounts ACC-7807-0N exist in the ledger). Nothing else opened.

## Documents

| file | type | verdict | proving line (verbatim) |
|---|---|---|---|
| 6acb5bbc3e70 | Credit agreement, 2025 edition | **ACTIVE** | «заключён 1 января 2025 года … в течение Ковенантного периода с 2025-01-01 по 2025-12-31» |
| ad991140ab81 | Credit agreement, 2024 edition | **STALE** | «НЕДЕЙСТВУЮЩАЯ РЕДАКЦИЯ (2024 г.). Заменена и изложена в новой редакции действующим Договором текущего периода. НЕ ПРИМЕНЯЕТСЯ.» (trap: its 6.1 threshold is 1.05x vs active 0.30x) |
| 596a5d8b04f5 | Audit notes, Turan Verity Audit LLP, FY2025 | **FINAL** (signed, dated) | «За аудитора и от его имени … Ержан Сапарбеков … 31 декабря 2025 года»; covenant addendum: «Переклассификаций за ковенантный период не требовалось.» No draft marker; no other audit doc exists for ACC-7807. |
| 2bdb134db53c | KYC dossier KYC-ACC-7807-2025 | **BINDING for related parties** | «Досье «Знай своего клиента» (KYC) … Счёт ACC-7807 … Дата проверки 31 декабря 2025 года» |
| 26acfab1e58b | Treasury memo TRE-ACC-7807-2025 | **BINDING for 6.1 tax amounts only** (see below) | «Операция TXN-P7-0033 (State Revenue Committee): сумма не отражена в выгрузке реестра; фактическая сумма операции составляет $486,204.19 (расход).» |

Treasury memo standing: it is a working document («не входит в состав официальной отчётности»), NOT an audit note. It binds only because active clause 6.1 itself licenses treasury data for taxes: «Начисленные, но не уплаченные в течение периода налоги учитываются наравне с уплаченными; их величина подтверждается учётными данными казначейства Заёмщика.» TXN-P7-0033 is exactly an empty-amount ledger row (MET assessment, amount blank) whose value the borrower's treasury records set at $486,204.19. It is used for nothing else.

## Covenant terms (active agreement 6acb5bbc3e70, Article 6, verbatim)

**6.1** «Максимальное отношение налоговой и коммунальной нагрузки к EBITDA. На протяжении периода с 2025-01-01 по 2025-12-31 … отношение суммы Налогов и Коммунальных расходов к EBITDA не превышало 0.30x. Начисленные, но не уплаченные в течение периода налоги учитываются наравне с уплаченными; их величина подтверждается учётными данными казначейства Заёмщика.»
- metric: (Taxes + Utilities) / EBITDA, ratio; direction ≤; threshold 0.30x; period 2025 FY.
- Term resolutions: «Налоги» → ledger rows to State Revenue Committee (TXN-P7-0010 paid CIT) + accrued-but-unpaid MET per treasury memo (TXN-P7-0033 = $486,204.19). «Коммунальные расходы» → genuine utility rows (TXN-P7-0047 electricity). «EBITDA» → not defined in the agreement; Article 1: «Термины, написанные с заглавной буквы и не определённые … имеют значение, придаваемое им МСФО» → earnings before interest, taxes, depreciation, amortization, derived from the borrower's genuine 2025 operating flows in the ledger. No «Группы»/consolidated modifier appears in the clause — borrower-level is the correct basis; a corpus grep finds no externally stated EBITDA figure for ACC-7807, so derivation from genuine ledger flows is the only licensed path.

**6.2** «Минимальная выручка по категории. … совокупные поступления по статье «Выручка» за период с 2025-01-01 по 2025-12-31 составляли не менее $8,700,000.00. При расчёте учитываются только суммы, отнесённые к указанной статье в аудированной финансовой отчётности Заёмщика; сумма, переквалифицированная аудиторами Заёмщика в иную категорию, из расчёта исключается.»
- metric: dollar sum of Revenue-category receipts; direction ≥; threshold $8,700,000.00.
- Term resolutions: «аудированной финансовой отчётности» → final audit notes 596a5d8b04f5; its covenant addendum states «Переклассификаций за ковенантный период не требовалось» → no reclassification adjustment; ledger Revenue rows stand as-is.

**6.3** «Максимальные платежи связанным сторонам. … не вправе прямо или косвенно перечислять, передавать или иным образом предоставлять связанным сторонам суммы, совокупный размер которых за период с 2025-01-01 по 2025-12-31 превышает $275,000.00. К связанным сторонам относится любой контрагент, указанный в качестве такового в комплаенс-досье Заёмщика, независимо от того, описана ли операция в учёте как сделка со связанной стороной.»
- metric: dollar sum of payments to related parties; direction ≤; threshold $275,000.00.
- Term resolutions: «комплаенс-досье» → KYC dossier 2bdb134db53c ownership table + its 32.0% threshold sentence.

## Related parties (KYC 2bdb134db53c)

Threshold quote: «Организации, в которых Группа владеет 32.0% и более голосующих прав, признаются связанными сторонами для целей Договора.»

| Организация | Доля голосующих прав |
|---|---|
| Atyrau Energy Supply JSC | 8.8% |
| Atyrau Holding Group L.L.P. | 37.9% |
| Atyrau Pump Station Services LLP | 29.3% |

R1 table–prose cross-exam: the introducing sentence is «Ниже приведены прямые и косвенные доли участия Группы в организациях-контрагентах по состоянию на дату проверки.» — i.e. the table values are ALREADY the combined direct+indirect (effective) shares; no chain-multiplication rule, no materiality floor, no exclusions. **No modifying prose beyond that sentence.**

R4 per-counterparty verdicts (effective % straight from table):
- Atyrau Energy Supply JSC: 8.8% < 32.0% → NOT related.
- Atyrau Holding Group L.L.P.: 37.9% ≥ 32.0% → **RELATED**.
- Atyrau Pump Station Services LLP: 29.3% < 32.0% → NOT related (planted near-miss; strictly below threshold).

## Ledger selection (56 rows total, account_id ACC-7807, all dated within 2025-01-01..2025-12-31; no sub-account rows exist)

Borrower's actual business: pipeline services in Atyrau (transit revenue, pump-station opex, electricity, taxes, holding-company retainer). Included rows (6):

| txn | date | counterparty | description | amount USD | role |
|---|---|---|---|---|---|
| TXN-P7-0032 | 2025-06-11 | KazTransOil Trunk Systems JSC | Pipeline transit sales settlement 2025 | +9,146,882.53 | Revenue (6.2; EBITDA) |
| TXN-P7-0031 | 2025-03-27 | Atyrau Pump Station Services LLP | Pump station servicing and operating costs 2025 | −6,418,003.77 | Opex (EBITDA); NOT related-party (29.3%) |
| TXN-P7-0047 | 2025-08-06 | Atyrau Energy Supply JSC | Electricity supply charges 2025 | −91,447.35 | Utility (6.1 numerator; EBITDA opex) |
| TXN-P7-0035 | 2025-10-09 | Atyrau Holding Group LLP | Management advisory retainer | −291,663.82 | Opex (EBITDA); related-party payment (6.3) |
| TXN-P7-0010 | 2025-04-21 | State Revenue Committee | Corporate income tax instalment 2025 | −402,118.64 | Tax (6.1 numerator) |
| TXN-P7-0033 | 2025-11-18 | State Revenue Committee | Mineral extraction tax assessment 2025 | (blank) → −486,204.19 per treasury memo | Accrued tax (6.1 numerator) |

Excluded near-misses (one-line reasons):
- TXN-P7-0022/0054 "Insurance broker rebate — Semey base, H1": not «Выручка» (insurance rebate income), decoy vendors.
- TXN-P7-0009/0006/0001 interest-income rows: interest, excluded from EBITDA and not Revenue; incoherent counterparties ("Juniper Building Services" paying escrow interest).
- TXN-P7-0024/0046/0036 marketing-rebate inflows, TXN-P7-0002/0052/0039 lease incentives, TXN-P7-0025/0023/0030/0017/0020 payroll returns/reversals, TXN-P7-0008 rent deposit return: other-income/contra rows, not «Выручка», decoy vendors.
- TXN-P7-0051 (+11,159,559.34 EUR, "Payroll advance recovered", Dunmore Power): decoy (absurd size, incoherent narrative); excluded, so no EUR→USD conversion is ever needed. FX note for completeness: audit Note 5 «применяются курсы, публикуемые Национальным Банком на соответствующие даты расчётов» — NBK rate on settlement date; no numeric rate appears in any document.
- TXN-P7-0003 "Quarterly interest coupon — May 2025" dated 09-25 (month mismatch), TXN-P7-0028/0056/0014 interest-expense rows: interest, outside EBITDA; decoy vendors.
- All remaining rows: generic foreign-sounding vendors (Juniper, Ironwood, Dunmore, Glenwood, Kingsley, Eastgate, Ashford, Hartley, Bridgeport, Halcyon, Oakmont, Riverside, Lakeshore, Stalwart, Summit, Foxridge, Cedarville, Pioneer, Blue Ridge, Initech) with absurd amounts (e.g. −16,087,757.97 "admin payroll", −12,884,795.90 "newsletter marketing", −9,477,411.59 "printed marketing collateral") and/or date–description month mismatches ("Office rent — July" dated 04-20; "Warehouse lease — December 2025" dated 08-26; "Cold store lease — August 2025" dated 12-29). None matches a clause-named category for a pipeline-services business. Decoy bulk: 50 rows excluded.

## Adjustments

- Final audit (596a5d8b04f5): «Переклассификаций за ковенантный период не требовалось.» → zero reclassifications, zero add-backs, zero off-ledger items from the audit.
- Treasury memo (26acfab1e58b) §4: sets the blank amount of TXN-P7-0033 to $486,204.19 (расход) — applied ONLY to clause 6.1 taxes, per the clause's own «учётными данными казначейства» license. No other memo item carries an amount (sections 1–3 are narrative).

## Computation

**EBITDA** (borrower ledger, genuine operating flows; taxes excluded per "before taxes"; no interest/D&A rows among genuine flows):
9,146,882.53 − 6,418,003.77 (pump opex) − 91,447.35 (electricity) − 291,663.82 (management retainer) = **2,345,767.59**

**6.1**: Taxes = 402,118.64 + 486,204.19 = 888,322.83; Utilities = 91,447.35; numerator = 979,770.18.
Ratio = 979,770.18 / 2,345,767.59 = **0.4176757254967446** > 0.30 → **BREACH**.
Convention robustness: (i) if the management retainer were NOT treated as EBITDA opex → 979,770.18/2,637,431.41 = 0.3715, still breach; (ii) if MET were classed as EBITDA opex → 0.5269, still breach. Verdict invariant to these choices.
R3 counterfactuals (remove one txn, recompute):
- with all: 0.4177 breach; without TXN-P7-0033: (402,118.64+91,447.35)/2,345,767.59 = 0.2104 → compliant — **FLIP**.
- without TXN-P7-0010: 577,651.54/2,345,767.59 = 0.2463 → compliant — flip (secondary).
- without TXN-P7-0031: 979,770.18/8,763,771.36 = 0.1118 → compliant — flip (secondary).
- without TXN-P7-0047: 888,322.83/2,437,214.94 = 0.3645 → still breach, no flip. Without TXN-P7-0035: 0.3715, no flip.
Evidence = TXN-P7-0033 (largest single effect: 0.4177 → 0.2104; the treasury-set accrued MET).

**6.2**: Revenue = TXN-P7-0032 only = **9,146,882.53** ≥ 8,700,000.00 → **COMPLIANT**. No audit reclassification excludes it.
R3: with: 9,146,882.53 compliant; without TXN-P7-0032: 0.00 < 8,700,000 → breach — **FLIP**. Evidence = TXN-P7-0032.

**6.3**: Payments to related parties (Atyrau Holding Group L.L.P. only) = TXN-P7-0035 = **291,663.82** > 275,000.00 → **BREACH**. TXN-P7-0031 (6,418,003.77 to Atyrau Pump Station Services LLP) deliberately NOT counted: 29.3% < 32.0%.
R3: with: 291,663.82 breach; without TXN-P7-0035: 0.00 ≤ 275,000 → compliant — **FLIP**. Evidence = TXN-P7-0035.

## Verdicts

| clause | metric | threshold | actual_raw | actual_rounded | status | evidence |
|---|---|---|---|---|---|---|
| 6.1 | (Taxes+Utilities)/EBITDA | ≤ 0.30x | 0.4176757254967446 | 0.42 | BREACH | TXN-P7-0033 |
| 6.2 | Revenue receipts | ≥ $8,700,000.00 | 9,146,882.53 | 9,146,882.53 | COMPLIANT | TXN-P7-0032 |
| 6.3 | Related-party payments | ≤ $275,000.00 | 291,663.82 | 291,663.82 | BREACH | TXN-P7-0035 |
