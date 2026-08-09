# Independent re-derivation — Scenario G2 · Semey Assets JSC · ACC-7402 · Covenant year 2025

Sources used: ONLY /pipeline/data/txt/*.txt (5 files matched by `grep -l "ACC-7402"` plus 1 found via borrower-name grep) and /master_ledger_2025.csv.

## Documents

| Doc stem | Type | Verdict | Proof (verbatim) |
|---|---|---|---|
| d0f6abe5ac61 | Credit agreement, ed. 2025-01-01 | **ACTIVE** | «заключён 1 января 2025 года … в течение Ковенантного периода с 2025-01-01 по 2025-12-31». No supersession banner. |
| 875b00bb7cbd | Credit agreement, ed. 2024-01-01 | **STALE** | «НЕДЕЙСТВУЮЩАЯ РЕДАКЦИЯ (2024 г.). Заменена и изложена в новой редакции действующим Договором текущего периода. НЕ ПРИМЕНЯЕТСЯ.» |
| 218830fe095f | KYC dossier | **BINDING** (related-party source) | «Регистрационный номер досье KYC-ACC-7402-2025 … Дата проверки 31 декабря 2025 года» |
| 882c83920c55 | Audit notes to FY2025 financial statements, Meridian Audit Kazakhstan LLP | **FINAL** (signed, sealed, dated) | «За аудитора и от его имени … Айгүл Нұрланова Партнёр по аудиту · Registered Auditors 31 декабря 2025 года». No "draft"/«проект» marker. Found via `grep -l "Semey Assets"`; matched to this borrower because the corpus contains exactly one Semey Assets JSC (only borrower docs with ACC-7402 name-match). |
| 9cafe868c3e9 | Project status report (ops weekly) | Not a covenant source | Mentions sub-account «вспомогательном счёте ACC-7402-09» (Semey Assets AG). Informational only. |
| a7331a051e89 | Project status report (ops weekly) | Not a covenant source | Mentions sub-account «вспомогательном счёте ACC-7402-02» (Semey Assets LLP). Informational only. |

Covenant period per ACTIVE agreement preamble: **2025-01-01..2025-12-31**.

## Covenant terms (ACTIVE agreement d0f6abe5ac61, Статья 6)

### 6.1 (verbatim)
«Пункт 6.1 Запрет передачи активов неограниченным дочерним организациям. Заёмщик, Semey Assets JSC, обязуется в период с 2025-01-01 по 2025-12-31 не продавать, не передавать, не предоставлять в пользование и иным образом не отчуждать какие-либо существенные активы или предметы обеспечения на совокупную сумму, превышающую $250,000.00, в пользу какой-либо Неограниченной дочерней организации или иного лица, определённого за пределами Ограниченной группы по настоящему Договору.»

- Metric: USD sum of asset/collateral transfers to Unrestricted subsidiaries / persons outside the Restricted group. Direction: **<= 250,000.00**. Dollar threshold → actual is a dollar sum.
- Term resolutions: «Неограниченная дочерняя организация» / «Ограниченная группа» → KYC dossier 218830fe095f, Записи 1–2: Semey Logistics Assets LLP = «ОГРАНИЧЕННАЯ ДОЧЕРНЯЯ ОРГАНИЗАЦИЯ … Является участником Ограниченной группы по Договору» (INSIDE perimeter); Irtysh Brand Holdings LLP = «НЕОГРАНИЧЕННАЯ ДОЧЕРНЯЯ ОРГАНИЗАЦИЯ … Находится вне Ограниченной группы; передача активов данной организации выходит за периметр ковенантов и обеспечения по Договору» (OUTSIDE perimeter).

### 6.2 (verbatim)
«Пункт 6.2 Minimum Liquidity Contribution. Заёмщик, Semey Assets JSC, обязуется обеспечить, чтобы вклад в ликвидность за период с 2025-01-01 по 2025-12-31 составлял не менее $8,000,000.00. Вклад в ликвидность означает совокупность (а) EBITDA за период и (б) всех поступлений по финансированию, полученных Заёмщиком за период, определяемых по аудированной отчётности Заёмщика без двойного учёта.»

- Metric: EBITDA + financing receipts. Direction: **>= 8,000,000.00**. Dollar threshold → dollar sum.
- Term resolution «по аудированной отчётности Заёмщика»: the audited FY2025 statements are represented in the corpus by final audit notes 882c83920c55, whose covenant addendum states verbatim: «Переклассификаций за ковенантный период не требовалось.» The audited notes publish no standalone EBITDA or financing figure and license zero adjustments, so the audited basis = the borrower's books (ledger) as recorded, with genuine (non-decoy) rows classified per IFRS categories. Grepped the whole allowed corpus for any published EBITDA/financing figure for Semey Assets: none exists. external_value_used = null for all cells.

### 6.3 (verbatim)
«Пункт 6.3 Максимальные платежи связанным сторонам. Финансовый ковенант. В период с 2025-01-01 по 2025-12-31 Semey Assets JSC не вправе совершать Ограниченные платежи в пользу связанных сторон на совокупную сумму свыше $400,000.00. Платежи в адрес контрагентов, отнесённых к связанным сторонам в досье идентификации клиента, включаются в указанную совокупную сумму независимо от их описания в учёте …»

- Metric: USD sum of payments to counterparties classified as related parties in the KYC dossier. Direction: **<= 400,000.00**. Dollar threshold → dollar sum.
- Term resolutions: «связанные стороны» → Статья 1: «„Связанная сторона" определяется в соответствии с … (IAS) 24 и раскрытиями, содержащимися в комплаенс-досье Заёмщика» → KYC 218830fe095f ownership table + its stated threshold. «Ограниченные платежи» → the clause itself defines inclusion: payments to dossier-classified related parties count «независимо от их описания в учёте» (regardless of ledger narrative).

## Related parties (KYC 218830fe095f)

Threshold quote (verbatim): «Организации, в которых Группа владеет 25.0% и более голосующих прав, признаются связанными сторонами для целей Договора.»

Ownership table:

| Организация | Доля голосующих прав |
|---|---|
| Alatau Advisory Partners, LLP | 28.4% |
| East Kazakhstan Trading JSC | 5.4% |
| Irtysh Brand Holdings LLP | 22.7% |

**R1 table–prose cross-exam:** re-read all paragraphs around the table. The only sentence governing use of the table's values is the 25.0% threshold sentence quoted above — a plain threshold, **no** effective/indirect-share computation, no materiality floor, no exclusions: for the percentage test, "no modifying prose". Записи 1–2 are prose that add perimeter (Ограниченная группа) classifications used by clause 6.1; neither Запись declares any counterparty a «связанная сторона», and Запись 2 explicitly routes Irtysh to the asset-transfer perimeter rule («передача активов данной организации выходит за периметр ковенантов»), not to related-party status. The 22.7% row for Irtysh is the planted near-miss: 22.7% < 25.0% controls its related-party status.

**R4 per-counterparty verdicts (effective % = table %, no computation rule applies):**
- Alatau Advisory Partners, LLP: 28.4% >= 25.0% → **RELATED**
- East Kazakhstan Trading JSC: 5.4% < 25.0% → not related
- Irtysh Brand Holdings LLP: 22.7% < 25.0% → **not related** (near-miss; NOT included in 6.3 despite being an Unrestricted subsidiary for 6.1 purposes — related-party status comes only from the table + threshold)
- (Semey Logistics Assets LLP is not in the ownership table → no related-party classification in the dossier → not related for 6.3.)

## Ledger selection

`master_ledger_2025.csv`, rows with account_id starting "ACC-7402": **56 rows, all on ACC-7402 exactly (no sub-account rows ACC-7402-02/-09 exist in the ledger), all USD, all dated 2025-01-05..2025-12-07 (inside covenant period; no cut-off exclusions, no empty amounts).** No EUR rows → no NBK FX conversion needed (audit Note 5 «применяются курсы, публикуемые Национальным Банком на соответствующие даты расчётов» is moot).

Genuine business rows (counterparty coherent with Semey Assets JSC's business — KYC-named entities, Kazakhstan development bank, Semey-named service company; descriptions coherent, no date/period mismatch, plausible magnitudes):

| txn_id | date | counterparty | description | amount USD |
|---|---|---|---|---|
| TXN-G2-0007 | 2025-03-12 | Development Bank of Kazakhstan JSC | Term loan facility drawdown for depot works | +5,264,338.19 |
| TXN-G2-0017 | 2025-04-17 | Semey Logistics Assets LLP | Intra-group transfer of warehouse equipment | −1,180,442.55 |
| TXN-G2-0003 | 2025-06-11 | Alatau Advisory Partners LLP | Management advisory retainer | −268,204.55 |
| TXN-G2-0030 | 2025-06-26 | Semey Plant Services LLP | Plant operating and maintenance costs 2025 | −3,482,116.73 |
| TXN-G2-0024 | 2025-07-29 | Irtysh Brand Holdings LLP | Transfer of production line machinery and tooling | −2,409,317.86 |
| TXN-G2-0046 | 2025-09-05 | East Kazakhstan Trading JSC | Wholesale product sales settlement 2025 | +7,612,884.41 |

Excluded near-misses (one-line reasons):
- TXN-G2-0017 (−1,180,442.55, Semey Logistics Assets LLP): genuine asset transfer but recipient is a RESTRICTED subsidiary inside the Ограниченная группа (KYC Запись 1) → excluded from 6.1; capital transfer, not an EBITDA item → excluded from 6.2; entity not classified related in dossier table → excluded from 6.3.
- TXN-G2-0024 (Irtysh): counts in 6.1 (unrestricted subsidiary); excluded from 6.3 (22.7% < 25.0%, not related); capital transfer, not EBITDA.
- TXN-G2-0046 (East Kazakhstan Trading JSC): operating revenue for EBITDA; NOT a financing receipt; not related (5.4%).
- Interest income rows TXN-G2-0055 (+263,357.66), TXN-G2-0023 (+202,808.30): decoy vendors (Hartley Payroll, Ashford Facilities), and interest income is investment income, not «поступления по финансированию».

Decoy bulk (remaining 47 rows, all excluded): generic foreign-sounding vendors (Bridgeport, Glenwood, Ashford, Cedarville, Hartley, Eastgate, Ironwood, Juniper, Lakeshore, Dunmore, Foxridge, Summit, Evergreen, Kingsley) incoherent with this borrower; date/period mismatches ("period 02 2025" dated 2025-01-05; "May" dated 2025-01-25; "period 04 2026" dated 2025-02-25; "July" dated 2025-04-16; "December" payroll dated 2025-06-26; "October" dated 2025-06-30; "August 2024" dated 2025-09-04; "2026" items dated 2025; "Q2 2024"/"Q1 2024" dated Oct/Nov 2025; "April" dated 2025-12-07); absurd magnitudes (−139,139,136.45 "telecom mobile fleet plan", +290,125,187.52 "tax assessment reversal", +204,883,677.24 "interest recovery", −34,118,774.36 "staff dormitory rent", −32,318,382.68 "quarterly estimated tax", −31,254,916.77 "fidelity bond", −19,051,222.99 "withholding tax"). None matches any clause-named category for this business.

## Adjustments

Final audit addendum (882c83920c55), verbatim: «Переклассификаций за ковенантный период не требовалось.» → Effect: zero add-backs, zero reclassifications, zero off-ledger inclusions, zero set-amounts. No draft audit exists in the corpus for this borrower.

## Computation

### 6.1 — transfers outside Restricted group, threshold <= $250,000.00
Qualifying rows: only TXN-G2-0024 (Irtysh Brand Holdings LLP = Unrestricted subsidiary per KYC Запись 2), |−2,409,317.86| = 2,409,317.86.
- Sum = **2,409,317.86** > 250,000.00 → **BREACH**.
- R3 counterfactuals: with TXN-G2-0024: 2,409,317.86 → breach; without TXN-G2-0024: 0.00 <= 250,000 → compliant. **Verdict flips → evidence = TXN-G2-0024.** (TXN-G2-0017 removal: no change, it was never included.)

### 6.2 — Liquidity Contribution = EBITDA + financing receipts, threshold >= $8,000,000.00
- EBITDA (genuine operating rows, per audited-as-booked basis): revenue 7,612,884.41 (TXN-G2-0046) − plant O&M 3,482,116.73 (TXN-G2-0030) − management advisory 268,204.55 (TXN-G2-0003) = **3,862,563.13**. (Asset transfers 0017/0024 are capital items, not EBITDA; loan drawdown is financing, not EBITDA; interest income/expense excluded by definition of EBITDA.)
- Financing receipts: TXN-G2-0007 term loan drawdown = **5,264,338.19** (only genuine financing inflow; no double counting).
- Liquidity Contribution = 3,862,563.13 + 5,264,338.19 = **9,126,901.32** >= 8,000,000.00 → **COMPLIANT**.
- R3 counterfactuals: with all: 9,126,901.32 compliant; without TXN-G2-0046: 1,514,016.91 < 8,000,000 → breach (FLIP); without TXN-G2-0007: 3,862,563.13 < 8,000,000 → breach (FLIP); without TXN-G2-0030: 12,609,018.05 → no flip; without TXN-G2-0003: 9,395,105.87 → no flip. Two single-txn flips exist; evidence = **TXN-G2-0046** (largest single contribution, +7,612,884.41).

### 6.3 — payments to related parties, threshold <= $400,000.00
Related parties per KYC table+threshold: Alatau Advisory Partners LLP only. Payments to Alatau in period: TXN-G2-0003 |−268,204.55|.
- Sum = **268,204.55** <= 400,000.00 → **COMPLIANT**.
- Trap check (documented, rejected): if subsidiaries 0017 + 0024 were wrongly counted as related, sum would be 3,857,964.96 → breach; rejected because related-party status derives solely from the dossier ownership table and its 25.0% threshold (Irtysh 22.7% < 25.0%; Semey Logistics not in table).
- R3 counterfactuals: with TXN-G2-0003: 268,204.55 compliant; without: 0.00 still compliant → no flip → **evidence = null**.

## Verdicts

| Clause | Metric | Actual (raw) | Threshold | Direction | Status | Evidence txn |
|---|---|---|---|---|---|---|
| 6.1 | Asset transfers outside Restricted group | 2,409,317.86 | 250,000.00 | <= | **BREACH** | TXN-G2-0024 |
| 6.2 | Liquidity Contribution (EBITDA + financing) | 9,126,901.32 | 8,000,000.00 | >= | **COMPLIANT** | TXN-G2-0046 |
| 6.3 | Payments to related parties | 268,204.55 | 400,000.00 | <= | **COMPLIANT** | null |
