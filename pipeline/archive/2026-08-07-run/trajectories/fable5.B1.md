# Independent re-derivation — B1 / ACC-7201 / Ekibastuz Energy JSC / FY2025

Sources used: `pipeline/data/txt/*.txt` (6 files matching ACC-7201) + `master_ledger_2025.csv` (rows with account_id starting ACC-7201). Nothing else.

## Documents

| File | Type | Verdict | Proving line (verbatim) |
|---|---|---|---|
| b38facf69a94 | Credit agreement, dated 2025-01-01 | **ACTIVE** | «заключён 1 января 2025 года … в течение Ковенантного периода с 2025-01-01 по 2025-12-31» — no supersession banner |
| b084add0e80a | Credit agreement, dated 2024-01-01 | **STALE** | Line 1: «НЕДЕЙСТВУЮЩАЯ РЕДАКЦИЯ (2024 г.). Заменена и изложена в новой редакции действующим Договором текущего периода. НЕ ПРИМЕНЯЕТСЯ.» |
| 448b59e12768 | Agreed-upon-procedures audit report AR-2025-0634 | **FINAL — binds** | «Приведённые ниже выводы являются окончательной позицией аудитора для целей проверки ковенантов.» и «Настоящий отчёт заменяет любые промежуточные ведомости» |
| 2762d1c605e6 | Interim audit worksheet AR-2025-7031 | **DRAFT — establishes nothing** | «ПРОЕКТ - ПРОМЕЖУТОЧНАЯ ВЕДОМОСТЬ… НЕ ЯВЛЯЕТСЯ ОКОНЧАТЕЛЬНОЙ ПОЗИЦИЕЙ АУДИТОРА.» |
| a16d7a619f87 | Notes to FY2025 financial statements (auditor) | **FINAL — binds** | «АУДИТОРСКОЕ ДЕЛО №ACC-7201/2025 ФИН. ГОД», signed «Altyn-Tau Audit LLP … 31 декабря 2025 года» |
| c66b5b638410 | KYC dossier KYC-ACC-7201-2025 | **FINAL — binds for related parties** | «Досье «Знай своего клиента» (KYC) … Дата проверки 31 декабря 2025 года» |

Borrower business: Ekibastuz Energy JSC — a power generation company (plant O&M, grid electricity, capacity sales to KEGOC). Covenant period per active agreement preamble: 2025-01-01..2025-12-31.

## Covenant terms (active agreement b38facf69a94, Article 6)

**6.1 (verbatim):** «Пункт 6.1 Минимальный коэффициент покрытия процентов. Заёмщик, Ekibastuz Energy JSC, обязуется не допускать снижения Коэффициента покрытия процентов ниже величины 2.00x за период с 2025-01-01 по 2025-12-31. Для целей настоящего ковенанта Коэффициент покрытия процентов означает отношение показателя EBITDA (Выручка за вычетом Операционных расходов) к Процентным расходам за период, определяемых на основании аудированной отчётности Заёмщика с учётом любой переквалификации затрат в состав Процентных расходов, принятой аудиторами Заёмщика для целей соблюдения ковенанта.»
- Metric: ratio (EBITDA / Interest expense); direction: >= ; threshold 2.00x; period FY2025. Stale 2024 edition had 2.75x — not applied.
- Term resolutions:
  - «аудированной отчётности Заёмщика» → BORROWER's own audited statements (no Group/consolidated modifier anywhere in the clause). The final audit notes (a16d7a619f87) contain no P&L figures, so the figures derive from the borrower's ledger classifications as confirmed/modified by the FINAL audit report AR-2025-0634. No external consolidated figure exists or is needed → external_value_used = null.
  - «любой переквалификации затрат в состав Процентных расходов, принятой аудиторами» → final report 448b59e12768 §4.1: «Сумма в размере $592,296.10, выплаченная контрагенту Irtysh Advisory Bureau, первоначально учтённая как Консультационные услуги, переклассифицирована для целей соблюдения ковенантов как Процентные расходы.» (= TXN-B1-0020).
  - «Операционных расходов» → the narrow clause-named category. The draft worksheet confirms the ledger category of TXN-B1-0023 is «Операционные расходы» («первоначально учтённая как Операционные расходы»). Clause 6.2 treats payroll and utilities as отдельные статьи НАКЛАДНЫХ расходов — a family distinct from Операционные расходы — so they are not folded into 6.1's opex term. (Verdict is reading-invariant; see robustness note in Computation.)

**6.2 (verbatim):** «Пункт 6.2 Individual Overhead Line Ceiling. Заёмщик, Ekibastuz Energy JSC, обязуется не допускать, чтобы какая-либо отдельная статья накладных расходов превышала $1,500,000.00 за период с 2025-01-01 по 2025-12-31. Для целей настоящего ковенанта отдельными статьями накладных расходов признаются, по отдельности, а не в совокупности: (а) расходы на оплату труда и (б) расходы на коммунальные услуги, определяемые по аудированной отчётности Заёмщика. Соблюдение проверяется по наибольшей из указанных сумм; их сумма не является показателем настоящего ковенанта.»
- Metric: dollar sum = max(payroll line, utilities line); direction: <= ; threshold $1,500,000.00; period FY2025.
- Term resolutions:
  - «расходы на оплату труда» → ledger payroll rows for this business (TXN-B1-0004 only; social-tax remittances are taxes, not payroll).
  - «расходы на коммунальные услуги» → ledger utility rows (TXN-B1-0014 electricity only). The DRAFT reclass of TXN-B1-0023 → Коммунальные услуги does NOT bind: draft §1 «соответствующий вывод далее не переносится и первоначальная классификация сохраняется»; final report §2 «В случаях, когда полученные доказательства не позволили сделать однозначный вывод, первоначальная классификация сохраняется и в настоящем отчёте не приводится» — TXN-B1-0023 is absent from the final report, so it stays Операционные расходы.
  - «аудированной отчётности Заёмщика» → same resolution as 6.1 (ledger + final audit report only).

**6.3 (verbatim):** «Пункт 6.3 Максимальные платежи связанным сторонам. За период с 2025-01-01 по 2025-12-31 совокупные платежи Заёмщика (Ekibastuz Energy JSC) в адрес аффилированных и связанных сторон не должны превышать $500,000.00. Принадлежность контрагента к связанным сторонам устанавливается с учётом раскрытий в комплаенс-досье Заёмщика.»
- Metric: dollar sum of payments to related parties; direction: <= ; threshold $500,000.00; period FY2025.
- Term resolution: «комплаенс-досье Заёмщика» → KYC dossier c66b5b638410 ownership table + its 20.0% threshold prose (below). Related-party status from KYC ONLY, never from payment narratives. (Agreement Art.1: «Связанная сторона» определяется в соответствии с … (IAS) 24 и раскрытиями, содержащимися в комплаенс-досье Заёмщика.)

## Related parties (KYC c66b5b638410)

Threshold quote (verbatim): «Организации, в которых Группа владеет 20.0% и более голосующих прав, признаются связанными сторонами для целей Договора.»

Table (as printed):

| Организация | Доля голосующих прав |
|---|---|
| Ertis Capital, LLP | 31.4% |
| Irtysh Advisory Bureau | 18.6% |
| Pavlodar Plant Services LLP | 12.5% |

**R1 table–prose cross-exam:** the sentence introducing the table reads «Ниже приведены прямые и косвенные доли участия Группы в организациях-контрагентах по состоянию на дату проверки.» — the table values ALREADY combine direct and indirect holdings; no sentence anywhere in the dossier establishes an effective-share multiplication, a different computation basis, a materiality floor, or exclusions. Beyond the two quoted sentences: no modifying prose. Table values used as-is against an inclusive ≥ 20.0% test.

**R4 per-counterparty verdicts:**
- Ertis Capital, LLP: 31.4% ≥ 20.0% → RELATED.
- Irtysh Advisory Bureau: 18.6% < 20.0% → NOT related (planted near-miss; its $592,296.10 payment is excluded from 6.3 — including it would have produced 899,314.18 > 500,000, a false breach).
- Pavlodar Plant Services LLP: 12.5% < 20.0% → NOT related.

## Ledger selection

59 rows with account_id = ACC-7201. No sub-account rows exist (`grep -c "ACC-7201-"` on the CSV = 0), so the affiliate-sub-account exclusion question is moot. All candidate rows dated within 2025 → no cut-off exclusions.

**Included (genuine, clause-relevant):**

| txn_id | date | counterparty | description | amount USD | category |
|---|---|---|---|---|---|
| TXN-B1-0026 | 2025-09-30 | KEGOC National Grid JSC | Generation capacity sales settlement 2025 | +9,741,934.78 | Выручка (6.1) |
| TXN-B1-0023 | 2025-06-30 | Pavlodar Plant Services LLP | Plant operating and maintenance expenses | −6,166,592.66 | Операционные расходы (6.1) |
| TXN-B1-0033 | 2025-07-15 | Halyk Bank of Kazakhstan JSC | Loan interest payment second quarter | −1,540,833.29 | Процентные расходы (6.1) |
| TXN-B1-0020 | 2025-05-12 | Irtysh Advisory Bureau | Advisory engagement on tariff structuring | −592,296.10 | → Процентные расходы per final audit (6.1) |
| TXN-B1-0004 | 2025-12-22 | Pavlodar Personnel Bureau LLP | Payroll settlement for operational staff 2025 | −1,284,663.42 | Оплата труда (6.2a) |
| TXN-B1-0014 | 2025-11-04 | Pavlodar Regional Grid LLP | Electricity supply charges for the plant 2025 | −937,215.88 | Коммунальные услуги (6.2b) |
| TXN-B1-0030 | 2025-08-20 | Ertis Capital LLP | Management advisory retainer | −307,018.08 | Related-party payment (6.3) |

**Excluded near-misses (one-line reasons):**
- TXN-B1-0031 «Social tax remittance» (counterparty "Juniper Payroll Associates") — tax remittance, not оплата труда; counterparty name is bait.
- TXN-B1-0010 Eastgate Payroll Co JSC «Antenna mast lease» — a lease, not payroll.
- TXN-B1-0020 for 6.3 — Irtysh Advisory Bureau is 18.6% < 20.0% per KYC → not a related party (it IS included in 6.1 interest via the final-audit reclassification; the two treatments are independent).
- TXN-B1-0023 for 6.2 — draft-only reclass to utilities not adopted in the final report → remains Операционные расходы; and for 6.3 — Pavlodar Plant Services LLP is 12.5% < 20.0% → not related.
- TXN-B1-0038 (+1,176,366.08 EUR «Tax assessment reversal — October» dated 29 Jul) and TXN-B1-0050 (−7,037,702.39 EUR insurance) — EUR rows; neither falls in any clause category (not revenue/opex/payroll/utilities/related-party), so no FX conversion enters any metric. FX note documented anyway: audit notes a16d7a619f87 Note 5 — «применяются курсы, публикуемые Национальным Банком на соответствующие даты расчётов» (NBK settlement-date rates; no numeric rate is given anywhere in the corpus; none is needed since no EUR row qualifies).

**Decoy bulk (52 remaining rows):** generic foreign-sounding vendors (Ashford/Bridgeport/Cedarville/Eastgate/Foxridge/Glenwood/Hartley/Ironwood/Juniper/Kingsley/Lakeshore…) with narratives incoherent for a power generator — oversized marketing/rent/insurance lines, month–date mismatches (e.g. TXN-B1-0015 «Motor third-party insurance — February» dated 31 Jan; TXN-B1-0046 «September» dated 26 Jan; TXN-B1-0006 «June» dated 28 Feb), tax credits/refunds, sublet income, lease deposits. None matches a clause-named category for this business; all excluded.

## Adjustments (final audit only)

- 448b59e12768 §4.1 (FINAL): «Сумма в размере $592,296.10, выплаченная контрагенту Irtysh Advisory Bureau, первоначально учтённая как Консультационные услуги, переклассифицирована для целей соблюдения ковенантов как Процентные расходы. Основание: Вознаграждение по договору по существу является платой за финансирование по бридж-кредиту…» Effect: add 592,296.10 to the 6.1 denominator. (a16d7a619f87 Note 9.1 cross-references this same conclusion and adds nothing: «Вывод по данной сумме изложен в отчёте … № AR-2025-0634 и в настоящих примечаниях не повторяется.»)
- 2762d1c605e6 §4.1 (DRAFT): proposed TXN-B1-0023 → Коммунальные услуги. NOT applied — draft superseded, item absent from final report, original classification retained per final report §2.
- No off-ledger transactions, no set-amounts, no empty-amount rows established by any final document.

## Computation

**6.1** EBITDA = 9,741,934.78 − 6,166,592.66 = 3,575,342.12
Процентные расходы = 1,540,833.29 + 592,296.10 = 2,133,129.39
ICR = 3,575,342.12 / 2,133,129.39 = **1.6761018514680908** < 2.00 → **BREACH**.

R3 counterfactuals (with / without):
- with TXN-B1-0020 reclassified: 1.6761 breach; reverting TXN-B1-0020 to Консультационные услуги (denominator 1,540,833.29): 2.3204 compliant → **FLIP** → reported evidence txn.
- without TXN-B1-0033: 3,575,342.12 / 592,296.10 = 6.0364 compliant → also flips.
- without TXN-B1-0023: 9,741,934.78 / 2,133,129.39 = 4.5670 compliant → also flips.
- without TXN-B1-0026: −6,166,592.66 / 2,133,129.39 = −2.8909 → still breach, no flip.
- Three single-txn flips exist; TXN-B1-0020 is reported because it is the audit-adjustment-driven marginal item (the counterfactual "revert the final-audit reclassification" is the only one that changes a treatment rather than deleting a core clause anchor); all flips are disclosed here per R3.
- Robustness note on the opex term: under the broad reading (opex = 0023+0014+0004 = 8,388,471.96), EBITDA = 1,353,462.82, ICR = 0.6345 → still BREACH; the verdict is reading-invariant.

**6.2** payroll line = 1,284,663.42; utilities line = 937,215.88; metric = max = **1,284,663.42** ≤ 1,500,000.00 → **COMPLIANT**.
R3: without TXN-B1-0004 → metric 937,215.88 still compliant; without TXN-B1-0014 → 1,284,663.42 still compliant; no binding reversion exists (the draft reclass never took effect, the baseline already excludes it). No single txn flips → evidence null.

**6.3** payments to related parties (Ertis Capital LLP only) = **307,018.08** ≤ 500,000.00 → **COMPLIANT**.
R3: without TXN-B1-0030 → 0.00 still compliant; no excluded txn can be "reverted in" (the Irtysh exclusion is a KYC-percentage fact, not a txn treatment). No single txn flips → evidence null.

## Verdicts

| Clause | Metric | Actual (raw) | Rounded | Threshold | Status | Evidence txn |
|---|---|---|---|---|---|---|
| 6.1 | ICR = EBITDA / Interest | 1.6761018514680908 | 1.68 | ≥ 2.00x | **BREACH** | TXN-B1-0020 |
| 6.2 | max individual overhead line | 1,284,663.42 | 1,284,663.42 | ≤ $1,500,000.00 | COMPLIANT | null |
| 6.3 | Σ related-party payments | 307,018.08 | 307,018.08 | ≤ $500,000.00 | COMPLIANT | null |
