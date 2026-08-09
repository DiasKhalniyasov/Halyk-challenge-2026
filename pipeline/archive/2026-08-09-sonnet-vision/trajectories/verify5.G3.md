# verify5 — Scenario G3 · Taraz Trade Finance JSC · ACC-7403 · CY2025

Sources used: /pipeline/data/txt/*.txt (6 matched files) + /master_ledger_2025.csv only.

## Documents

| Stem | Type | Verdict | Proving line (verbatim) |
|---|---|---|---|
| 5f934ef0faa6 | Credit agreement, 1 Jan 2025 | ACTIVE | «Старший обеспеченный заём г . Алматы · от 1 января 2025 года» + «Ковенантного периода с 2025-01-01 по 2025-12-31» |
| eb15bb0eabef | Credit agreement, 1 Jan 2024 | STALE | «НЕДЕЙСТВУЮЩАЯ РЕДАКЦИЯ (2024 г.). Заменена и изложена в новой редакции действующим Договором текущего периода. НЕ ПРИМЕНЯЕТСЯ.» |
| c13c2f8c5515 | Audit notes, Zhetysu Audit & Advisory LLP | FINAL (binding) | Signed «За аудитора и от его имени … Ержан Сапарбеков … 31 декабря 2025 года»; no draft/«проект»/«черновик» marker anywhere (grep confirmed) |
| f1eaee11a42c | KYC dossier | BINDING (related-party source) | «Регистрационный номер досье | KYC-ACC-7403-2025», «Дата проверки | 31 декабря 2025 года» |
| 7fe07a867e72 | Internal project status report | NON-BINDING | Weekly ops update; mentions affiliate Taraz Trade Finance AG costs on sub-account ACC-7403-05; establishes no covenant amounts |
| f091f290b391 | Internal project status report | NON-BINDING | Weekly ops update; mentions affiliate Taraz Trade Finance LLP costs on sub-account ACC-7403-07; establishes no covenant amounts |

Covenant period per ACTIVE agreement preamble: 2025-01-01..2025-12-31. All 54 ledger rows for this borrower carry account_id exactly `ACC-7403`; NO sub-account rows (ACC-7403-0N) exist in the ledger, so the affiliate-sub-account exclusion question is moot.

## Covenant terms (ACTIVE agreement 5f934ef0faa6, Статья 6)

### 6.1 (verbatim)
«Пункт 6.1 Лимит общей разрешённой долговой корзины. Заёмщик, Taraz Trade Finance JSC, обязуется не допускать превышения совокупной суммой основного долга, привлечённого в рамках Общей разрешённой долговой корзины за период с 2025-01-01 по 2025-12-31, величины $2,500,000.00 в любой момент времени. Для этих целей суммируются все процентные заимствования - как отражённые в бухгалтерской книге, так и раскрытые иным образом (включая любой овердрафт, вексельную или краткосрочную кредитную линию), и лимит проверяется против такого совокупного итога.»

Parsed: metric = aggregate principal of ALL interest-bearing borrowings drawn in the period (ledger + otherwise-disclosed, incl. overdraft/promissory-note/short-term lines), tested against the aggregate total. Direction <=, threshold $2,500,000.00 (dollar sum).

Term resolutions:
- «Общая разрешённая долговая корзина» / «все процентные заимствования … отражённые в бухгалтерской книге» → ledger principal drawdowns on ACC-7403.
- «раскрытые иным образом (включая любой овердрафт …)» → FINAL audit note 8.1 (c13c2f8c5515): «Для целей агрегирования по ковенантам an approved overdraft facility в размере $312,480.55 раскрывается и не отражается отдельной операцией в бухгалтерской книге.» → external_value_used = 312,480.55.

### 6.2 (verbatim)
«Пункт 6.2 Минимальная выручка по категории. Совокупный объём поступлений Заёмщика (Taraz Trade Finance JSC) по статье «Выручка» за период с 2025-01-01 по 2025-12-31 должен быть не ниже $7,300,000.00. Поступления учитываются в соответствии с аудированной финансовой отчётностью Заёмщика и раскрытиями аудитора.»

Parsed: metric = sum of receipts in the narrow category «Выручка» (revenue from sales), period 2025. Direction >=, threshold $7,300,000.00 (dollar sum).

Term resolutions:
- «аудированной финансовой отчётностью … и раскрытиями аудитора» → FINAL audit notes c13c2f8c5515. Note 3 defines revenue recognition (IFRS 15); the only covenant-aggregation disclosure is note 8.1 (overdraft — debt, not revenue). No revenue add-back, set-amount or off-ledger revenue is disclosed → revenue = qualifying ledger receipts only.

### 6.3 (verbatim)
«Пункт 6.3 Максимальные платежи связанным сторонам. Финансовый ковенант. В период с 2025-01-01 по 2025-12-31 Taraz Trade Finance JSC не вправе совершать Ограниченные платежи в пользу связанных сторон на совокупную сумму свыше $255,000.00. Платежи в адрес контрагентов, отнесённых к связанным сторонам в досье идентификации клиента, включаются в указанную совокупную сумму независимо от их описания в учёте …»

Parsed: metric = aggregate payments (outflows) to counterparties classified as related parties IN THE KYC DOSSIER, regardless of ledger narrative. Direction <=, threshold $255,000.00 (dollar sum).

Term resolutions:
- «Ограниченные платежи … в пользу связанных сторон» → per clause's own rule, any payment to a KYC-designated related party counts «независимо от их описания в учёте»; no other definition needed.
- «досье идентификации клиента» → KYC dossier f1eaee11a42c ownership table + its 30.0% threshold sentence.
- «Связанная сторона» (Art. 1): «определяется в соответствии с … (IAS) 24 и раскрытиями, содержащимися в комплаенсдосье Заёмщика» → KYC dossier is the operative disclosure.

## Related parties (KYC f1eaee11a42c)

Threshold quote (verbatim): «Организации, в которых Группа владеет 30.0% и более голосующих прав, признаются связанными сторонами для целей Договора.»

Ownership table:
| Организация | Доля голосующих прав |
|---|---|
| "Taraz Holding Advisers" LLP | 44.2% |
| Eurasian Development Bank | 7.3% |
| Zhambyl Commodities JSC | 29.6% |

R1 TABLE–PROSE CROSS-EXAM: the only surrounding sentences are «Ниже приведены прямые и косвенные доли участия Группы в организациях-контрагентах по состоянию на дату проверки.» and the 30.0% threshold sentence. The table already states combined direct+indirect (effective) shares; NO sentence prescribes multiplication, look-through computation, materiality floor or exclusion — no modifying prose. Percentages used as printed.

R4 per-counterparty verdicts (effective % vs threshold):
- "Taraz Holding Advisers" LLP: 44.2% >= 30.0% → RELATED PARTY.
- Eurasian Development Bank: 7.3% < 30.0% → not related.
- Zhambyl Commodities JSC: 29.6% < 30.0% → NOT related (planted near-miss; strict comparison per KYC prose).

## Ledger selection (54 rows, all account_id = ACC-7403, all dated 2025 → no cut-off exclusions)

### 6.1 included (interest-bearing principal drawn)
- TXN-G3-0001 · 2025-02-20 · Halyk Bank of Kazakhstan JSC · «Working-capital term loan drawdown» · +1,340,882.19 USD — loan principal drawn from the Lender.
- TXN-G3-0002 · 2025-05-08 · Eurasian Development Bank · «Promissory note proceeds» · +1,061,447.66 USD — promissory-note borrowing, expressly named in clause («вексельную … линию»).

6.1 excluded near-misses (interest-themed but NOT principal drawn):
- TXN-G3-0007 (−3,151,635.75, «Interest on bilateral facility … period 03») — interest service payment, not principal; generic decoy vendor.
- TXN-G3-0053 (−487,781.74 EUR, «Interest on export credit line … H1 2024») — interest payment, prior-period narrative.
- TXN-G3-0045 (−6,512,763.91, «Interest on senior notes … 2024») — interest payment, 2024 narrative.
- TXN-G3-0038 (−1,946,227.80, «Interest on subordinated notes») — interest payment, not principal.
- TXN-G3-0043 (+704,187.66, «Interest income on treasury bills») / TXN-G3-0050 (+2,171,253.37, «Interest recovery on overpayment») / TXN-G3-0033 (+11,633,796.37, «Interest rebate on early repayment») — interest INCOME/recoveries, not borrowings.

### 6.2 included (statья «Выручка»)
- TXN-G3-0022 · 2025-09-12 · Zhambyl Commodities JSC · «Wholesale product sales settlement 2025» · +6,942,115.28 USD — the only genuine product-sales receipt for this trading business. (Related-party status irrelevant to 6.2; it is a bona fide sales settlement.)

6.2 excluded near-miss inflows (not «Выручка»):
- 0041 (+5,386,787.43 metering correction credit, description dated July 2026), 0006 (+3,661,777.80 water charge adjustment credit), 0011 (+9,469,646.93 electricity overbilling refund), 0021 (+1,880,618.92 electricity refund), 0028 (+2,784,418.36 utility rebate «Q4 2026»), 0014 (+6,436,185.51 rent-free credit), 0005 (+1,900,280.75 unearned insurance premium return), 0046 (+2,231,605.72 insurance deductible recovery 2024), 0037 (+183,591.14 insurance broker rebate), 0039 (+657,238.10 marketing volume rebate), 0049 (+823,496.08 unused ad budget returned), 0032/0019/0048/0009 (payroll returns/sweeps), 0043/0050/0033 (interest income items) — refunds, rebates, returns and credits, none is sales revenue.

### 6.3 included (payments to KYC related parties)
- TXN-G3-0023 · 2025-06-27 · Taraz Holding Advisers LLP · «Management advisory retainer» · −261,905.44 USD — counterparty = related party (44.2%).

6.3 excluded:
- TXN-G3-0022 (Zhambyl Commodities JSC) — inflow, and counterparty NOT related (29.6% < 30.0%).
- TXN-G3-0002 (Eurasian Development Bank) — inflow (borrowing proceeds), and counterparty NOT related (7.3% < 30.0%).
- No other row's counterparty appears in the KYC table.

### Decoy bulk (summarized)
Remaining ~40 rows are planted decoys: generic foreign-sounding vendors (Kingsley/Bridgeport/Eastgate/Hartley/Ironwood/Ashford/Juniper/Glenwood/Foxridge/Dunmore/Summit/Initech/Cedarville/Capital/Cascade), absurd magnitudes (e.g. −24.3M «Land lease», −20.2M «Rent for regional office», −15.4M «Withholding tax», −12.4M «Franchise tax»), and date-incoherent narratives (2024/2026 months on 2025 rows). None matches a clause-named category for this borrower.

### FX note
Audit note 5 (c13c2f8c5515): «применяются курсы, публикуемые Национальным Банком на соответствующие даты расчётов» — NBK rates would govern EUR conversion, but NO EUR row qualifies for any clause (EUR rows 0003, 0053, 0009, 0031 are all decoys/excluded categories), so no rate was needed and none is stated numerically in the docs.

## Adjustments (final audit only)

- Note 8.1 (c13c2f8c5515, FINAL): «Для целей агрегирования по ковенантам an approved overdraft facility в размере $312,480.55 раскрывается и не отражается отдельной операцией в бухгалтерской книге.» → Effect: ADD $312,480.55 off-ledger overdraft to the 6.1 debt-basket aggregate. R1 cross-exam: the surrounding prose («Приведённые ниже раскрытия … исключительно для целей проверки ковенантов») confirms it binds covenant aggregation; no other prose modifies its use. No adjustments touch 6.2 or 6.3. No empty-amount ledger rows exist for this account.

## Computation

### 6.1 — Debt basket vs $2,500,000.00 (<=)
1,340,882.19 (TXN-G3-0001) + 1,061,447.66 (TXN-G3-0002) = 2,402,329.85 (ledger)
2,402,329.85 + 312,480.55 (audit note 8.1 overdraft) = **2,714,810.40**
2,714,810.40 > 2,500,000.00 → **BREACH**.

R3 counterfactuals:
- with all: 2,714,810.40 → breach; without TXN-G3-0001: 1,373,928.21 <= 2.5M → compliant → FLIP.
- without TXN-G3-0002: 1,653,362.74 <= 2.5M → compliant → FLIP.
- without note-8.1 overdraft (not a txn): 2,402,329.85 → compliant — the disclosure is decisive but has no txn_id.
Two single txns flip; evidence_txn_id = TXN-G3-0001 (largest flipping contributor; TXN-G3-0002 equally flips, recorded here).

### 6.2 — Revenue vs $7,300,000.00 (>=)
Sum(«Выручка») = 6,942,115.28 (TXN-G3-0022 only).
6,942,115.28 < 7,300,000.00 → **BREACH** (shortfall 357,884.72).

R3 counterfactuals:
- with TXN-G3-0022: 6,942,115.28 → breach; without: 0.00 → still breach. No single included txn's removal flips the verdict (breach is caused by shortfall, not by any included txn). No excluded row is legitimately revenue, so none can be "reverted in". evidence_txn_id = null.

### 6.3 — Related-party payments vs $255,000.00 (<=)
Sum(payments to related parties) = 261,905.44 (TXN-G3-0023, Taraz Holding Advisers LLP).
261,905.44 > 255,000.00 → **BREACH** (excess 6,905.44).

R3 counterfactuals:
- with TXN-G3-0023: 261,905.44 → breach; without: 0.00 <= 255,000.00 → compliant → FLIP. evidence_txn_id = TXN-G3-0023.

## Verdicts

| Clause | Metric | Threshold | Actual (raw) | Status | Evidence txn |
|---|---|---|---|---|---|
| 6.1 | Debt basket (ledger drawdowns + disclosed overdraft) | <= $2,500,000.00 | 2,714,810.40 | BREACH | TXN-G3-0001 |
| 6.2 | Revenue («Выручка») receipts | >= $7,300,000.00 | 6,942,115.28 | BREACH | null |
| 6.3 | Payments to KYC related parties | <= $255,000.00 | 261,905.44 | BREACH | TXN-G3-0023 |
