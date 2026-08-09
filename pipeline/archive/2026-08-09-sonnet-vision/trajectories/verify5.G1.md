# Verify5 — Scenario G1 — Kokshetau Machinery JSC — ACC-7401 — FY2025

Independent blind re-derivation from primary sources only: `pipeline/data/txt/*.txt` (7 docs matched by `grep -l "ACC-7401"`) + `master_ledger_2025.csv` (56 rows, all account_id exactly `ACC-7401`; no sub-account rows, no empty-amount rows).

## Documents

| Doc stem | Type | Verdict | Proving line (verbatim) |
|---|---|---|---|
| 5a4a9e6b5ef7 | Credit agreement, 2025 edition | **ACTIVE** | «заключён 1 января 2025 года … Ковенантного периода с 2025-01-01 по 2025-12-31» — no supersession banner |
| cf05d3e6f346 | Credit agreement, 2024 edition | **STALE** | «НЕДЕЙСТВУЮЩАЯ РЕДАКЦИЯ (2024 г.). Заменена и изложена в новой редакции действующим Договором текущего периода. НЕ ПРИМЕНЯЕТСЯ.» |
| 0d8e3d46bfc3 | KYC dossier, ACC-7401, review date 2025-12-31 | **BINDING (final)** | «Регистрационный номер досье KYC-ACC-7401-2025 · Дата проверки 31 декабря 2025 года» |
| 28c3db3fffac | Audit notes FY2025, Zhetysu Audit & Advisory LLP | **FINAL — binds** | Signed & sealed: «Қайрат Тұрсынов Аудитор, руководитель задания · Statutory Auditors 31 декабря 2025 года»; no draft marker anywhere |
| 025a9e991be7 | Compliance procedure (generic KYC-update methodology) | **Not a client dossier — non-binding** | «Настоящий документ - только процедура; он не является клиентским досье и не содержит определений по конкретному клиенту.» Mentions «Kokshetau Machinery LLP» (name-collision decoy, different legal form) and sub-account ACC-7401-06. |
| 75fa8a342fc7 | Internal project status report | **Irrelevant to covenants** | «затраты по ней учитываются на вспомогательном счёте ACC-7401-05» (affiliate Kokshetau Machinery AG) — no such rows exist in ledger |
| a6f01c8d57bd | Internal project status report | **Irrelevant to covenants** | «затраты по ней учитываются на вспомогательном счёте ACC-7401-04» (affiliate Kokshetau Machinery TOO) — no such rows exist in ledger |

Only the 2025 agreement's Article 6, the KYC dossier 0d8e3d46bfc3, and the final audit notes 28c3db3fffac bind. Period: 2025-01-01..2025-12-31 (per active agreement preamble). All 56 ledger rows are dated inside the period — no cut-off exclusions.

## Covenant terms (active agreement 5a4a9e6b5ef7, Статья 6)

### 6.1 (verbatim)
«Пункт 6.1 Долговая нагрузка с ограничением корректировок EBITDA. Заёмщик, Kokshetau Machinery JSC, обязуется не допускать превышения Коэффициентом чистой долговой нагрузки величины 3.00x за период с 2025-01-01 по 2025-12-31. Для целей настоящего ковенанта Коэффициент рассчитывается как отношение совокупного долга (привлечённые в течение периода Поступления от финансирования) к Скорректированному показателю EBITDA. Скорректированный показатель EBITDA означает Выручку за вычетом Операционных расходов, увеличенную на денежные затраты на реструктуризацию и иные разовые статьи, добавляемые аудиторами Заёмщика обратно к EBITDA для целей ковенантов, при условии, что совокупная сумма таких добавлений не превышает 5% of Revenue; любая часть заявленного добавления сверх указанного предела не учитывается.»

Parsed: ratio = FinancingProceeds(2025) / AdjustedEBITDA; direction ≤; threshold 3.00x.

Term resolutions (R2):
- «Поступления от финансирования» → ledger: genuine financing drawdowns in period → TXN-G1-0038 (Development Bank of Kazakhstan JSC, «Syndicated term loan drawdown 2025», +9,617,432.88). No other genuine drawdowns exist.
- «Выручка» → ledger: TXN-G1-0037 (+8,240,517.36) — see 6.2.
- «Операционные расходы» → ledger genuine opex rows: TXN-G1-0014, TXN-G1-0048, TXN-G1-0020, TXN-G1-0036 (see Ledger selection).
- «разовые статьи, добавляемые аудиторами Заёмщика обратно» → FINAL audit notes 28c3db3fffac, Note 8 table + its materiality prose (see Adjustments).
- 5% of Revenue cap → 0.05 × 8,240,517.36 = 412,025.868 (computed from ledger revenue).

### 6.2 (verbatim)
«Пункт 6.2 Минимальная выручка по категории. Минимальный объём по статье «Выручка». Условием предоставления заёмных средств является то, что совокупные поступления Kokshetau Machinery JSC по указанной статье за период с 2025-01-01 по 2025-12-31 будут не ниже $7,200,000.00. Суммы, переквалифицированные независимым аудитором Заёмщика в состав финансовых или иных неоперационных статей, в счёт исполнения настоящего ковенанта не засчитываются независимо от их первоначального отражения в учёте.»

Parsed: sum of Revenue-category receipts; direction ≥; threshold $7,200,000.00.

Term resolutions:
- «статья «Выручка»» → ledger receipts genuinely constituting product-sales revenue for a machinery manufacturer → TXN-G1-0037 only.
- «Суммы, переквалифицированные независимым аудитором» → final audit notes 28c3db3fffac: no reclassification of any revenue item into financial/non-operating is stated anywhere → nothing excluded on this ground.

### 6.3 (verbatim)
«Пункт 6.3 Максимальные платежи связанным сторонам. Заёмщик обязуется обеспечить, чтобы совокупный размер Ограниченных платежей, совершённых Kokshetau Machinery JSC в пользу любой связанной стороны в период с 2025-01-01 по 2025-12-31, не превышал $240,000.00. Контрагент признаётся связанной стороной, если он идентифицирован в качестве таковой в досье «Знай своего клиента» (KYC) Заёмщика; назначение платежа, указанное в бухгалтерском учёте, для целей настоящего ковенанта значения не имеет.»

Parsed: sum of payments to related parties; direction ≤; threshold $240,000.00 (dollar sum).

Term resolutions:
- «Ограниченные платежи … в пользу любой связанной стороны» → all ledger outflows from ACC-7401 to KYC-identified related parties, regardless of narrative («назначение платежа … значения не имеет»).
- «связанная сторона» → EXCLUSIVELY the KYC dossier 0d8e3d46bfc3 ownership table + its 20.0% threshold (Статья 1: «Связанная сторона» определяется … раскрытиями, содержащимися в комплаенс-досье Заёмщика»).

## Related parties (KYC dossier 0d8e3d46bfc3)

Threshold quote (verbatim): «Организации, в которых Группа владеет 20.0% и более голосующих прав, признаются связанными сторонами для целей Договора.»

Ownership table:

| Организация | Доля голосующих прав |
|---|---|
| Astana Capital Advisers L.L.P. | 33.6% |
| Kokshetau Facility Services LLP | 15.0% |
| Meridian Restructuring Advisers | 19.8% |

R1 table–prose cross-exam: surrounding prose says only «Ниже приведены прямые и косвенные доли участия Группы в организациях-контрагентах по состоянию на дату проверки.» — i.e. the tabled figures are already the direct-and-indirect (effective) shares. **No modifying prose**: no effective/indirect multiplication rule, no computation basis, no materiality floor, no exclusions. Table values are used as-is.

R4 per-counterparty verdicts:
- Astana Capital Advisers L.L.P.: 33.6% ≥ 20.0% → **RELATED PARTY**
- Kokshetau Facility Services LLP: 15.0% < 20.0% → not related
- Meridian Restructuring Advisers: 19.8% < 20.0% → not related (planted near-miss; strict comparison per KYC prose)

## Ledger selection

56 rows, all account_id = ACC-7401 exactly (no sub-accounts → the affiliate-account question is moot), all dated within 2025. Genuine counterparties for this Kazakhstan machinery business (real KZ entities, coherent narratives, dates matching descriptions): Development Bank of Kazakhstan JSC, Kokshetau Facility Services LLP, Astana Capital Advisers LLP, Meridian Restructuring Advisers, Tengiz Industrial Insurance JSC, AgromashHolding KZ JSC. All other counterparties are generic foreign-sounding decoy vendors (Foxridge/Kingsley/Cedarville/Ashford/Hartley/Bridgeport/Dunmore/Glenwood/Eastgate/Ironwood/Trident/Juniper …).

INCLUDED rows:

| txn_id | date | counterparty | description | amount | role |
|---|---|---|---|---|---|
| TXN-G1-0038 | 2025-03-03 | Development Bank of Kazakhstan JSC | Syndicated term loan drawdown 2025 | +9,617,432.88 | 6.1 numerator (financing proceeds) |
| TXN-G1-0037 | 2025-09-22 | AgromashHolding KZ JSC | Wholesale product sales settlement 2025 | +8,240,517.36 | Revenue (6.1 denominator, 6.2) |
| TXN-G1-0014 | 2025-05-14 | Kokshetau Facility Services LLP | Plant maintenance and servicing works 2025 | −4,500,060.59 | Opex |
| TXN-G1-0048 | 2025-06-19 | Astana Capital Advisers LLP | Management advisory retainer | −312,904.17 | Opex; related-party payment (6.3) |
| TXN-G1-0020 | 2025-08-07 | Meridian Restructuring Advisers | Restructuring-related plant repair and line decommissioning | −690,314.22 | Opex; audit one-off (add-back candidate) |
| TXN-G1-0036 | 2025-08-26 | Tengiz Industrial Insurance JSC | Insurance excess settled on the decommissioning claim | −384,617.53 | Opex; audit one-off below floor |

EXCLUDED near-miss / notable rows (one-line reasons):
- TXN-G1-0056 (−161,185,610.24 «Default interest charge») — absurd magnitude, decoy counterparty, and interest is financing not opex.
- TXN-G1-0002 (−137,786,100.76 «Marketing … Q4 2025») — absurd magnitude, decoy vendor Cedarville.
- TXN-G1-0024 (+242,074,862.40 «Payroll agency rebate — April», dated May) — absurd magnitude, month mismatch, decoy; not revenue.
- TXN-G1-0051 (+148,594,167.93 «Interest on escrow balance») — financial income, not «Выручка»; absurd magnitude decoy.
- TXN-G1-0031 (−2,919,906.33 EUR «Revolver interest») — decoy vendor Dunmore; interest ≠ opex/revenue/restricted payment. **The only EUR row; since it enters no metric, no NBK FX conversion is required** (docs' FX note, audit Note 5: «применяются курсы, публикуемые Национальным Банком на соответствующие даты расчётов» — would apply only if an EUR row qualified).
- TXN-G1-0022 (−10,013,614.78 «Bi-weekly payroll» paid to an *insurance* firm) — incoherent counterparty, absurd size.
- TXN-G1-0029, TXN-G1-0003 («Revolver interest … 2024») — wrong year in narrative; interest anyway.
- Description-year decoys (2024/2026 narratives on 2025 dates): 0050, 0023, 0018, 0030, 0013, 0016, 0052, 0017, 0045, 0010, 0054, 0041, 0043.
- Month-mismatch decoys: 0009 (Feb date/«September»), 0001 (Mar/«October»), 0008 (May/«period 02»), 0046 (May/«June»), 0049 (Jul/«December»), 0042 (Jul/«period 02»), 0053 (Jun/«April»), 0011 (Jan/«February»), 0032 (Aug/«September»), 0035 (Nov/«December»).
- Remaining decoy bulk (generic vendors, refunds/deposits/rebates that are neither revenue nor genuine opex): 0019, 0047, 0007, 0005, 0004, 0012, 0033, 0055, 0025, 0026, 0027, 0039, 0015, 0044, 0034, 0028, 0040, 0021, 0006. None involves a KYC-listed related party except none — verified: the only ledger counterparty appearing in the KYC table besides Astana Capital and Kokshetau Facility Services is Meridian Restructuring Advisers (19.8%, not related).

## Adjustments (final audit notes 28c3db3fffac, Note 8)

Table (verbatim values): Meridian Restructuring Advisers $690,314.22 («Реструктуризация и вывод из эксплуатации производственной линии»); Tengiz Industrial Insurance JSC $384,617.53 («Франшиза по страховому возмещению»).

R1 modifying prose (verbatim): «Разовыми для целей ковенантов признаются статьи в сумме не менее $500,000.00; статьи меньшей суммы к EBITDA не прибавляются.»
Effect: only the Meridian item ($690,314.22 ≥ $500,000.00) is an eligible add-back; the Tengiz item ($384,617.53 < $500,000.00) is NOT added back. No off-ledger transactions, no set-amounts, no reclassifications are established by the final audit — the addendum contains only these two one-off items.

## Computation

### 6.1
- FinancingProceeds = 9,617,432.88 (TXN-G1-0038)
- Revenue = 8,240,517.36 (TXN-G1-0037)
- Opex = 4,500,060.59 + 312,904.17 + 690,314.22 + 384,617.53 = 5,887,896.51
- EBITDA = 8,240,517.36 − 5,887,896.51 = 2,352,620.85
- Add-back claimed (audit, ≥$500k floor): 690,314.22. Cap = 5% × 8,240,517.36 = 412,025.868. Allowed add-back = min(690,314.22; 412,025.868) = 412,025.868 («любая часть … сверх указанного предела не учитывается»).
- Adjusted EBITDA = 2,352,620.85 + 412,025.868 = 2,764,646.718
- Ratio = 9,617,432.88 / 2,764,646.718 = **3.478720379…** > 3.00 → **BREACH** (rounded 3.48).

R3 counterfactuals (recompute with each included txn removed):
- with all: 3.4787 → BREACH
- without TXN-G1-0038: 0 / 2,764,646.718 = 0.00 ≤ 3.00 → COMPLIANT — **FLIP**
- without TXN-G1-0037: 9,617,432.88 / (−5,887,896.51) = −1.6334 ≤ 3.00 → flip (degenerate: revenue and cap collapse to 0)
- without TXN-G1-0014: 9,617,432.88 / 7,264,707.31 = 1.3239 ≤ 3.00 → flip
- without TXN-G1-0020: 9,617,432.88 / 3,042,935.07 = 3.1606 → still breach (Tengiz item stays below floor, add-back = 0)
- without TXN-G1-0036: 9,617,432.88 / 3,149,264.25 = 3.0539 → still breach
- without TXN-G1-0048: 9,617,432.88 / 3,077,550.89 = 3.1250 → still breach

Multiple single-txn flips exist; evidence_txn_id = TXN-G1-0038 — it constitutes 100% of the numerator and is the most direct flip (with: 3.4787 breach; without: 0.00 compliant).

### 6.2
- Revenue-category receipts = TXN-G1-0037 = 8,240,517.36. No auditor reclassifications exclude anything.
- 8,240,517.36 ≥ 7,200,000.00 → **COMPLIANT** (rounded 8,240,517.36).
- R3: without TXN-G1-0037: 0.00 < 7,200,000.00 → BREACH — FLIP → evidence = TXN-G1-0037 (with: 8,240,517.36 compliant; without: 0.00 breach). No other row qualifies as revenue, so no other candidate.

### 6.3
- Related parties (KYC, 20.0% threshold): Astana Capital Advisers L.L.P. only.
- Payments from ACC-7401 to Astana Capital Advisers LLP in 2025: TXN-G1-0048 = 312,904.17 (narrative irrelevant per clause). No payments to any other related party; no sub-account rows exist.
- Total = 312,904.17 > 240,000.00 → **BREACH** (rounded 312,904.17).
- R3: without TXN-G1-0048: 0.00 ≤ 240,000.00 → COMPLIANT — FLIP → evidence = TXN-G1-0048 (with: 312,904.17 breach; without: 0.00 compliant).

## Verdicts

| Clause | Metric | Actual (raw) | Rounded | Threshold | Direction | Status | Evidence txn |
|---|---|---|---|---|---|---|---|
| 6.1 | Net leverage ratio | 3.478720379491178 | 3.48 | 3.00x | ≤ | **BREACH** | TXN-G1-0038 |
| 6.2 | Revenue (USD) | 8,240,517.36 | 8,240,517.36 | $7,200,000.00 | ≥ | **COMPLIANT** | TXN-G1-0037 |
| 6.3 | Related-party payments (USD) | 312,904.17 | 312,904.17 | $240,000.00 | ≤ | **BREACH** | TXN-G1-0048 |
