# Verify5 — Borrower B2 (Mangystau Industrial JSC, ACC-7202, FY2025)

Independent re-derivation from primary sources only: `pipeline/data/txt/*.txt` (4 matched files) + `master_ledger_2025.csv`.

## Documents

| File | Type | Verdict | Proving line (verbatim) |
|---|---|---|---|
| a4933ea3edbf.txt | Credit agreement, ed. 2025 | **ACTIVE** | «ДОГОВОР БАНКОВСКОГО ЗАЙМА … от 1 января 2025 года … Ковенантного периода с 2025-01-01 по 2025-12-31» |
| c68ecbebed2d.txt | Credit agreement, ed. 2024 | **STALE — not applied** | «НЕДЕЙСТВУЮЩАЯ РЕДАКЦИЯ (2024 г.). Заменена и изложена в новой редакции действующим Договором текущего периода. НЕ ПРИМЕНЯЕТСЯ.» |
| 4089d131d391.txt | KYC dossier KYC-ACC-7202-2025 | **BINDING (related parties)** | «Досье «Знай своего клиента» (KYC) … Счёт ACC-7202 … Дата проверки 31 декабря 2025 года» |
| 957becbbee24.txt | Audit notes, Kokshe Audit Group LLP | **FINAL — binding** | Signed «Ержан Сапарбеков, Партнёр по аудиту … 31 декабря 2025 года» with seal; no draft banner anywhere in the file. |

Covenant period per active agreement preamble: 2025-01-01..2025-12-31. Only one audit document exists for this borrower; it is executed (signature + seal), hence final.

## Covenant terms (active agreement a4933ea3edbf, Статья 6)

**6.1 (verbatim):** «Пункт 6.1 Условный лимит капитальных затрат. Если по состоянию на любую дату в течение периода с 2025-01-01 по 2025-12-31 Коэффициент долговой нагрузки Заёмщика (отношение совокупного долга к EBITDA, определяемое согласно Пункту 5.1) превышает 3.00x, то Mangystau Industrial JSC обязуется не допускать превышения совокупными Капитальными затратами за период величины $2,500,000.00. Пока Коэффициент долговой нагрузки не превышает 3.00x, указанное ограничение Капитальных затрат не применяется.»
- Metric: total Capital Expenditures for the period (dollar sum, threshold in $ → actual is a $ sum). Direction: <= $2,500,000.00. Applicability condition: leverage ratio (total debt / EBITDA) > 3.00x at any date in the period.
- Term resolutions:
  - «Коэффициент долговой нагрузки … согласно Пункту 5.1»: the active agreement contains NO Пункт 5.1 (Статья 5 is «Случаи неисполнения обязательств»); the parenthetical inline definition in 6.1 itself — «отношение совокупного долга к EBITDA» — is the only operative definition and is what I use. Совокупный долг ← ledger: the only genuine borrowing is TXN-B2-0014 (Development Bank of Kazakhstan JSC, term loan drawdown, $18,353,645.93, 2025-02-14). EBITDA ← ledger operating rows of the borrower's real business, adjusted per FINAL audit Note 8 (957becbbee24).
  - «Капитальные затраты» ← ledger: PP&E purchase rows; only TXN-B2-0049 (turbine generator equipment). No consolidated/Group modifier present — clause binds the Borrower alone, so borrower ledger is the correct basis; no external consolidated figure needed.
- No unresolved modifiers remain.

**6.2 (verbatim):** «Пункт 6.2 Минимальная выручка по категории. Mangystau Industrial JSC обязуется обеспечить, чтобы совокупные поступления по статье «Выручка» за период с 2025-01-01 по 2025-12-31 составляли не менее $8,500,000.00. При расчёте учитываются только суммы, отнесённые к указанной статье в аудированной финансовой отчётности Заёмщика; сумма, переквалифицированная аудиторами Заёмщика в иную категорию, из расчёта исключается.»
- Metric: sum of «Выручка» receipts; direction >= $8,500,000.00.
- Term resolutions: «аудированной финансовой отчётности» ← final audit notes 957becbbee24. Their only covenant adjustments (Note 8) are EBITDA add-backs; the auditor reclassified NOTHING out of revenue, so no exclusion applies. «Выручка» ← ledger rows that are genuine sales revenue of an industrial producer: only TXN-B2-0042.

**6.3 (verbatim):** «Пункт 6.3 Максимальные платежи связанным сторонам. Заёмщик, Mangystau Industrial JSC, обязуется не допускать, чтобы совокупный объём платежей в пользу связанных сторон за период с 2025-01-01 по 2025-12-31 превышал $225,000.00. Связанные стороны определяются в соответствии с МСФО (IAS) 24 и сведениями, раскрытыми в досье «Знай своего клиента» (KYC).»
- Metric: sum of payments (outflows) to related parties; direction <= $225,000.00.
- Term resolutions: «Связанные стороны» ← KYC dossier 4089d131d391 ownership table + its 25.0% threshold prose (below). «платежей» ← ACC-7202 ledger outflows in period.

FX note: audit Note 5 — «применяются курсы, публикуемые Национальным Банком на соответствующие даты расчётов» (NBK rates). Not needed: no EUR row qualifies for any clause (both EUR rows are decoys, see Ledger selection), so no conversion was performed.

Sub-accounts: `sort -u` over ledger account_ids starting with ACC-7202 returns exactly one value, `ACC-7202` — no ACC-7202-0N affiliate sub-account rows exist, so the sub-account exclusion question is moot.

## Related parties (KYC 4089d131d391)

Threshold (verbatim): «Организации, в которых Группа владеет 25.0% и более голосующих прав, признаются связанными сторонами для целей Договора.»

Ownership table:

| Организация | Доля голосующих прав |
|---|---|
| Beineu Holdings LLP | 41.8% |
| Mangystau Utilities LLP | 24.3% |
| Ural Turbine Works LLP | 9.2% |

**R1 table–prose cross-exam:** the sentence introducing the table — «Ниже приведены прямые и косвенные доли участия Группы в организациях-контрагентах по состоянию на дату проверки.» — states the table values already combine direct AND indirect holdings, i.e. they ARE the effective percentages; no chain-multiplication or other computation rule appears anywhere in the dossier. Beyond that: no modifying prose (no materiality floor, no basis change, no exclusions).

**R4 per-counterparty verdicts (effective % vs 25.0%):**
- Beineu Holdings LLP: 41.8% >= 25.0% → **RELATED**
- Mangystau Utilities LLP: 24.3% < 25.0% → not related (deliberate near-miss; strictly below threshold)
- Ural Turbine Works LLP: 9.2% < 25.0% → not related

## Ledger selection (ACC-7202, 59 rows, all dated within 2025)

Included rows (genuine for this industrial borrower; counterparty either a KYC-table entity, an audit-note-named entity, or a real Kazakh institution coherent with the business):

| txn_id | date | counterparty | description | amount USD | role |
|---|---|---|---|---|---|
| TXN-B2-0042 | 2025-10-10 | Aktau Sea Port JSC | Industrial output sales settlement 2025 | +9,712,774.92 | Revenue (6.2; EBITDA) |
| TXN-B2-0014 | 2025-02-14 | Development Bank of Kazakhstan JSC | Term loan facility drawdown for capacity expansion | +18,353,645.93 | Total debt (6.1 condition) |
| TXN-B2-0049 | 2025-05-22 | Ural Turbine Works LLP | Purchase of turbine generator equipment | −2,632,543.20 | Capex (6.1) |
| TXN-B2-0005 | 2025-06-01 | Mangystau Utilities LLP | Routine plant maintenance and operating costs | −3,575,363.14 | Opex (EBITDA) |
| TXN-B2-0024 | 2025-04-18 | Caspian Emergency Works LLP | Emergency flood damage maintenance works | −984,918.94 | Opex; one-off per audit Note 8 |
| TXN-B2-0040 | 2025-05-06 | Tethys Marine Insurance JSC | Insurance excess settled on the flood damage claim | −587,342.16 | Opex; one-off named in Note 8 but below floor |
| TXN-B2-0043 | 2025-09-03 | Beineu Holdings L.L.P. | Intercompany advisory settlement | −304,609.80 | Related-party payment (6.3); opex (EBITDA) |

Excluded near-misses (one-line reasons):
- TXN-B2-0005 (Mangystau Utilities LLP) for 6.3: counterparty at 24.3% < 25.0% → not a related party (KYC), so its payment does not enter clause 6.3 (it stays in EBITDA as opex).
- TXN-B2-0049 (Ural Turbine Works LLP) for 6.3: 9.2% < 25.0% → not related; enters only as capex.
- TXN-B2-0029 (EUR −36,558,824.85): "Glenwood Payroll Inc" charging "capitalised interest" for 2024 — counterparty/narrative incoherent + prior-year reference → decoy, no clause category.
- TXN-B2-0017 (EUR +2,349,434.88): water utility issuing an electricity refund, site mismatch → decoy; also not revenue.
- TXN-B2-0025 (+193,022,129.39 "Payroll overfunding returned") and TXN-B2-0047 (+149,974,612.26 "Water charge adjustment credit — Q4 2025" dated Feb) — absurd magnitudes, month/date mismatch → decoys, and in any case not «Выручка».

Decoy bulk (remaining ~47 rows): generic foreign-sounding vendors (Hartley, Bridgeport, Dunmore, Foxridge, Eastgate, Ashford, Glenwood, Ironwood, Juniper, Cedarville, Northwind, Kingsley, Lakeshore, Blue Ridge…) with narratives incoherent for an industrial JSC (cold store leases, radio ads, dormitory rent) and/or period mismatches ("2024", "2026", month != date). None matches a clause-named category for this business; all excluded. Interest/tax rows (e.g. TXN-B2-0023, -0044, -0009, -0019) are below EBITDA by definition and are decoys besides.

## Adjustments (final audit 957becbbee24, Note 8)

Verbatim: table lists «Устранение последствий наводнения … «Caspian Emergency Works LLP» … $984,918.94» and «Франшиза по страховому возмещению … «Tethys Marine Insurance JSC» … $587,342.16», followed by — **R1 prose check** — «Разовыми для целей ковенантов признаются статьи в сумме не менее $750,000.00; статьи меньшей суммы к EBITDA не прибавляются.»
- Effect: add back $984,918.94 (>= $750,000.00 floor) to EBITDA; do NOT add back $587,342.16 (< floor). No off-ledger transactions, no set-amounts, no reclassifications are established by the audit.

## Computation

**EBITDA (for 6.1 condition):**
9,712,774.92 − 3,575,363.14 − 984,918.94 − 587,342.16 − 304,609.80 = 4,260,540.88 (pre-adjustment)
Adjusted EBITDA = 4,260,540.88 + 984,918.94 = **5,245,459.82**

**6.1** — Leverage = 18,353,645.93 / 5,245,459.82 = **3.4990x > 3.00x** → capex cap applies from drawdown date 2025-02-14 onward.
Capex = 2,632,543.20 (TXN-B2-0049, 2025-05-22, after the condition triggered). 2,632,543.20 > 2,500,000.00 → **BREACH**. actual_raw = 2,632,543.20.
R3 counterfactuals: with all txns → capex 2,632,543.20, breach. Without TXN-B2-0049 → capex 0.00 <= 2,500,000.00 → compliant (**flip**). Without TXN-B2-0014 → debt 0, ratio 0.00 <= 3.00x → cap not applicable → compliant (also flips). Evidence = TXN-B2-0049, the transaction inside the measured metric itself; TXN-B2-0014 flip noted as secondary (condition-side).

**6.2** — Revenue = 9,712,774.92 >= 8,500,000.00 → **COMPLIANT**. actual_raw = 9,712,774.92. No auditor reclassification excludes anything.
R3: with TXN-B2-0042 → 9,712,774.92 compliant; without → 0.00 < 8,500,000.00 → breach (**flip**). Evidence = TXN-B2-0042.

**6.3** — Related-party payments = 304,609.80 (TXN-B2-0043 → Beineu Holdings, 41.8% related). 304,609.80 > 225,000.00 → **BREACH**. actual_raw = 304,609.80.
R3: with TXN-B2-0043 → 304,609.80 breach; without → 0.00 <= 225,000.00 → compliant (**flip**). Evidence = TXN-B2-0043.

## Verdicts

| Clause | Metric | Actual | Threshold | Status | Evidence txn |
|---|---|---|---|---|---|
| 6.1 | Capex (cap applies: leverage 3.4990x > 3.00x) | $2,632,543.20 | <= $2,500,000.00 | **BREACH** | TXN-B2-0049 |
| 6.2 | Revenue («Выручка») | $9,712,774.92 | >= $8,500,000.00 | **COMPLIANT** | TXN-B2-0042 |
| 6.3 | Related-party payments | $304,609.80 | <= $225,000.00 | **BREACH** | TXN-B2-0043 |
