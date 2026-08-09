# Independent re-derivation — Scenario S1 · Tau-Ken Logistics JSC · ACC-7001 · FY2025

Auditor: verify5 (blind derivation from primary sources only: pipeline/data/txt/*.txt + master_ledger_2025.csv)

## Documents

grep -l "ACC-7001" over pipeline/data/txt returned 7 files. All read completely.

| File | Type | Verdict | Proving line (verbatim) |
|---|---|---|---|
| bc1c9e026b22 | Credit agreement, ed. 2025-01-01 | **ACTIVE** | «заключён 1 января 2025 года … в течение Ковенантного периода с 2025-01-01 по 2025-12-31» — no supersession banner |
| c1d24a63d9bc | Credit agreement, ed. 2024-01-01 | **STALE** | «НЕДЕЙСТВУЮЩАЯ РЕДАКЦИЯ (2024 г.). Заменена и изложена в новой редакции действующим Договором текущего периода. НЕ ПРИМЕНЯЕТСЯ.» |
| 1df089217ed2 | KYC dossier KYC-ACC-7001-2025 | **BINDING** (related-party source) | «Досье «Знай своего клиента» (KYC) … Счёт ACC-7001 … Дата проверки 31 декабря 2025 года» |
| 89646871ce18 | Agreed-upon-procedures report AR-2025-0413 | **FINAL audit** | «Приведённые ниже выводы являются окончательной позицией аудитора для целей проверки ковенантов.» and «Настоящий отчёт заменяет любые промежуточные ведомости» |
| 6857725f0496 | Interim classification worksheet AR-2025-4471 | **DRAFT — establishes nothing** | «ПРОЕКТ - ПРОМЕЖУТОЧНАЯ ВЕДОМОСТЬ. … заменена окончательным отчётом … НЕ ЯВЛЯЕТСЯ ОКОНЧАТЕЛЬНОЙ ПОЗИЦИЕЙ АУДИТОРА.» |
| 9d9ce8ebab63 | Auditor's notes to FY2025 financial statements (Sary-Arka Assurance) | **FINAL** (accompanies audited statements; covenant addendum) | «Примечания к финансовой отчётности … За год, закончившийся 31 декабря 2025 года» signed «Гүлнара Сейітқали, Аудитор, руководитель задания … 31 декабря 2025 года» |
| 1c7eee333748 | Treasury memo TRE-ACC-7001-2025 | Internal working doc — used only as the sole source fixing the missing amount of TXN-S1-0029 | «ДЛЯ ВНУТРЕННЕГО ПОЛЬЗОВАНИЯ · КАЗНАЧЕЙСТВО ГРУППЫ - РАБОЧИЙ ДОКУМЕНТ» |

Covenant period per active agreement preamble: 2025-01-01 .. 2025-12-31. Company: Tau-Ken Logistics JSC (matched by account ACC-7001, not by name).

## Covenant terms (active agreement bc1c9e026b22, Статья 6)

**6.1 (verbatim):** «Пункт 6.1 Максимальные расходы по категории. Ограничение расходов по статье «Капитальные затраты». Tau-Ken Logistics JSC обязуется обеспечить, чтобы совокупные расходы по указанной статье, понесённые в период с 2025-01-01 по 2025-12-31, не превышали $2,000,000.00. Любая сумма, которую аудиторы Заёмщика признают подлежащей отражению как «Капитальные затраты», учитывается при расчёте независимо от счёта, на котором она была первоначально отражена.»
- Metric: USD sum of Capex expenses, borrower-level (Tau-Ken Logistics JSC, no "Группы" modifier). Direction: <= $2,000,000.00. Period 2025.
- Term resolutions: «Капитальные затраты» → clause-named narrow category, ledger descriptions + auditor recognition; «аудиторы Заёмщика признают» → FINAL AUP report AR-2025-0413 (89646871ce18), reclassifications binding regardless of original account.

**6.2 (verbatim):** «Пункт 6.2 Минимальная выручка по категории. Совокупный объём поступлений Заёмщика (Tau-Ken Logistics JSC) по статье «Выручка» за период с 2025-01-01 по 2025-12-31 должен быть не ниже $5,750,000.00. Поступления учитываются в соответствии с аудированной финансовой отчётностью Заёмщика и раскрытиями аудитора.»
- Metric: USD sum of Revenue receipts, borrower-level. Direction: >= $5,750,000.00. Period 2025.
- Term resolutions: «Выручка» → IFRS 15 revenue per Note 3 of auditor's notes (9d9ce8ebab63); «аудированной финансовой отчётностью … и раскрытиями аудитора» → FINAL AUP report AR-2025-0413 + notes 9d9ce8ebab63 (drafts excluded per their own status clause).

**6.3 (verbatim):** «Пункт 6.3 Максимальные платежи связанным сторонам. Заёмщик обязуется обеспечить, чтобы совокупный размер Ограниченных платежей, совершённых Tau-Ken Logistics JSC в пользу любой связанной стороны в период с 2025-01-01 по 2025-12-31, не превышал $275,000.00. Контрагент признаётся связанной стороной, если он идентифицирован в качестве таковой в досье «Знай своего клиента» (KYC) Заёмщика; назначение платежа, указанное в бухгалтерском учёте, для целей настоящего ковенанта значения не имеет.»
- Metric: USD sum of Restricted Payments to KYC-identified related parties. Direction: <= $275,000.00. Period 2025.
- Term resolutions: «связанная сторона» → KYC dossier 1df089217ed2 ONLY; «Ограниченные платежи» → KYC Запись 1: «Платежи данному контрагенту признаются Ограниченными платежами для целей ковенантов»; payment narrative explicitly irrelevant per clause.

FX note: Note 5 of 9d9ce8ebab63 — «применяются курсы, публикуемые Национальным Банком на соответствующие даты расчётов». No numeric EUR/USD rate anywhere in the corpus. Not needed: no EUR row qualifies for any clause (TXN-S1-0003 telecom, TXN-S1-0034 insurance, TXN-S1-0051 tax — all out of category), so no conversion performed.

## Related parties (KYC 1df089217ed2)

Threshold quote: this KYC contains **no ownership-percentage table and no percentage threshold**. Related-party status is assigned by direct designation:
«Запись 1. Контрагент «Altyn Capital L.L.P.» классифицирован как АФФИЛИРОВАННОЕ ЛИЦО Заёмщика. Характер связи: Организация под общим контролем с основным акционером Заёмщика. Платежи данному контрагенту признаются Ограниченными платежами для целей ковенантов.»

R1 table–prose cross-exam: the only table in the KYC is entity metadata (name / account / dossier no. / date / prepared-by) — no values used in computation. Modifying prose: the sentence above converts every payment to Altyn Capital into a Restricted Payment regardless of narrative. No other modifying prose.

R4 per-counterparty verdicts (entire KYC register — one row):
- Altyn Capital L.L.P. → RELATED (direct designation «классифицирован как АФФИЛИРОВАННОЕ ЛИЦО»; no percentage computation applies because no percentage/threshold is stated in this KYC).
No other counterparty is named in the KYC → no other counterparty is a related party for 6.3 (clause binds exclusively to KYC identification).

## Ledger selection

54 rows with account_id = ACC-7001 in master_ledger_2025.csv; **0 rows** with sub-account prefix ACC-7001-xx (checked: `awk $3 ~ /^ACC-7001-/` → 0). All rows dated within 2025-01-01..2025-12-31 → no cut-off exclusions among candidates.

**6.1 included (Capex):**
- TXN-S1-0022 · 2025-04-18 · Tselina Materials Handling LLP · «Purchase of warehouse forklift fleet and racking equipment» · −1,750,207.59 USD — genuine capex for a logistics business (forklift fleet + racking = PP&E), coherent local vendor.
- TXN-S1-0015 · 2025-07-02 · Aral Construction Bureau LLP · «Depot roof refurbishment works» · −295,643.24 USD — reclassified Opex→Capex by FINAL audit (see Adjustments).

**6.1 excluded near-misses:**
- TXN-S1-0002 «Capitalised interest charge — Oskemen unit, period 03 2025» −517,811.42: interest/financing charge, not the clause-named «Капитальные затраты» category; not recognized as Capex by the auditors (final report contains no such conclusion); decoy-pattern counterparty (Bridgeport Logistics Corp).

**6.2 included (Revenue):**
- TXN-S1-0029 · 2025-09-30 · KTZ Freight Services JSC · «Freight haulage sales settlement Q3» · amount EMPTY in ledger; fixed at +$6,082,920.03 by treasury memo (see Adjustments). Freight haulage = the borrower's actual business.

**6.2 excluded near-misses (credits, none are IFRS-15 revenue):**
- TXN-S1-0006 +5,812,630.74 insurance claim reimbursement (2024 claim, not revenue)
- TXN-S1-0019 +3,942,445.42 sublet rent received (not freight revenue; decoy counterparty Ironwood Stationery Solutions)
- TXN-S1-0035 +26,098,826.75 payroll accrual reversal (not revenue)
- TXN-S1-0013/0043 rent deposits returned, TXN-S1-0031 utility deposit returned, TXN-S1-0018 tax refund (dated "2026" narrative), TXN-S1-0032 WHT reclaim, TXN-S1-0026/0047 interest income, TXN-S1-0007 unclaimed payroll returned, TXN-S1-0012 rent overpayment refund, TXN-S1-0048 tax assessment reversal — deposits/refunds/reversals/finance income, none is «Выручка».

**6.3 included (Restricted payments to related parties):**
- TXN-S1-0011 · 2025-06-11 · Altyn Capital LLP · «Management retainer fee» · −307,410.14 USD — counterparty = the KYC-designated related party.

**6.3 excluded:** every other counterparty — not identified in the KYC dossier → not related (clause: KYC identification is the sole test). No sub-account (affiliate-account) rows exist.

**Decoy bulk (summarized):** the remaining ~48 rows are planted noise — generic foreign-sounding vendors (Ironwood/Foxridge/Bridgeport/Cedarville/Glenwood/Ashford/Hartley/Eastgate/Dunmore/Harborview/Juniper/Acme…), absurd amounts (e.g. TXN-S1-0033 payroll −216,988,623.56 for "June 2024" dated 2025-08-06; TXN-S1-0046 broadband −39,550,014.70), month/date mismatches (TXN-S1-0010 "August 2025" gas dated 2025-01-29; TXN-S1-0008 "June" mast lease dated 2025-04-05), and narratives referencing 2024/2026 periods. None matches any clause-named category and none touches the three metrics.

## Adjustments

1. **FINAL AUP report AR-2025-0413 (89646871ce18), §4.1:** «Операция TXN-S1-0015, первоначально учтённая как Операционные расходы ($295,643.24), переклассифицирована для целей соблюдения ковенантов как Капитальные затраты.» → +295,643.24 into the 6.1 Capex sum. Corroborated by notes 9d9ce8ebab63 Note 8.1 (defers to AR-2025-0413).
2. **DRAFT worksheet AR-2025-4471 (6857725f0496), §4.1** proposed reclassifying TXN-S1-0029 from Выручка to Поступления от финансирования. **Rejected**: the draft states «полностью заменяется отчётом … Следует руководствоваться исключительно окончательным отчётом», and the FINAL report AR-2025-0413 does not carry this conclusion (its §2: where evidence was inconclusive, «первоначальная классификация сохраняется и в настоящем отчёте не приводится»). Original classification stands: TXN-S1-0029 = Выручка.
3. **Treasury memo TRE-ACC-7001-2025 (1c7eee333748), §4(1):** «Операция TXN-S1-0029 (KTZ Freight Services JSC): сумма не отражена в выгрузке реестра; фактическая сумма операции составляет $6,082,920.03 (поступление).» → sets the empty ledger amount to +6,082,920.03. Same figure recited as the original revenue booking in the draft worksheet («первоначально учтённую как Выручка ($6,082,920.03)»). This memo is the only source in the allowed corpus fixing this amount; noted explicitly that it is an internal treasury document, not audit output — but the amount is uncontradicted and independently recited by the audit workpapers.

## Computation

**6.1 Capex (limit ≤ $2,000,000.00):**
1,750,207.59 (TXN-S1-0022) + 295,643.24 (TXN-S1-0015) = **2,045,850.83**
2,045,850.83 > 2,000,000.00 → **BREACH**.
R3 counterfactuals:
- with all: 2,045,850.83 → breach; without TXN-S1-0015: 1,750,207.59 ≤ 2,000,000 → compliant → **flip**.
- without TXN-S1-0022: 295,643.24 → compliant → flip (also flips).
Two single-txn flips exist; evidence_txn_id = TXN-S1-0015 (the audit-driven reclassification that pushes the sum over the cap; smallest decisive delta).

**6.2 Revenue (floor ≥ $5,750,000.00):**
Sum = 6,082,920.03 (TXN-S1-0029 only) → 6,082,920.03 ≥ 5,750,000.00 → **COMPLIANT**.
R3 counterfactual: with TXN-S1-0029: 6,082,920.03 compliant; without: 0.00 < 5,750,000 → breach → **flip** → evidence_txn_id = TXN-S1-0029.

**6.3 Restricted payments (cap ≤ $275,000.00):**
Sum = 307,410.14 (TXN-S1-0011 only) → 307,410.14 > 275,000.00 → **BREACH**.
R3 counterfactual: with TXN-S1-0011: 307,410.14 breach; without: 0.00 ≤ 275,000 → compliant → **flip** → evidence_txn_id = TXN-S1-0011.

## Verdicts

| Clause | Metric | Threshold | Actual (raw) | Status | Evidence txn |
|---|---|---|---|---|---|
| 6.1 | Capex FY2025 | ≤ $2,000,000.00 | $2,045,850.83 | **BREACH** | TXN-S1-0015 |
| 6.2 | Revenue FY2025 | ≥ $5,750,000.00 | $6,082,920.03 | **COMPLIANT** | TXN-S1-0029 |
| 6.3 | Related-party restricted payments FY2025 | ≤ $275,000.00 | $307,410.14 | **BREACH** | TXN-S1-0011 |
