# Verify5 — Scenario J2 · Pavlodar Petrochemical Terminal JSC · ACC-7602 · FY2025

Independent blind re-derivation from primary sources only: `pipeline/data/txt/*.txt` (6 files matched by `grep -l "ACC-7602"`) and `master_ledger_2025.csv`.

## Documents

| File | Type | Verdict | Proving line (verbatim) |
|---|---|---|---|
| 39ef88910f55 | Credit agreement, dated 2025-01-01 | **ACTIVE** | «Старший обеспеченный заём г. Алматы · от 1 января 2025 года … в течение Ковенантного периода с 2025-01-01 по 2025-12-31» |
| a368e0bcc454 | Credit agreement, dated 2024-01-01 | **STALE** | «НЕДЕЙСТВУЮЩАЯ РЕДАКЦИЯ (2024 г.). Заменена и изложена в новой редакции действующим Договором текущего периода. НЕ ПРИМЕНЯЕТСЯ.» |
| 13fb39fe2789 | Audit agreed-upon-procedures report AR-2025-0102 | **FINAL, binding** | «Приведённые ниже выводы являются окончательной позицией аудитора для целей проверки ковенантов.» |
| d6b4941d1476 | Audit interim schedule AR-2025-1504 | **DRAFT, establishes nothing** | «ПРОЕКТ - ПРОМЕЖУТОЧНАЯ ВЕДОМОСТЬ. … НЕ ЯВЛЯЕТСЯ ОКОНЧАТЕЛЬНОЙ ПОЗИЦИЕЙ АУДИТОРА.» and «Настоящая ведомость полностью заменяется отчётом о выполнении согласованных процедур … Если поставленный здесь вопрос был впоследствии разрешён … соответствующий вывод далее не переносится и первоначальная классификация сохраняется.» |
| 37d6361cb201 | Auditor's notes to FS, FY2025 (final) | **FINAL, binding (contains no numeric overrides)** | «Примечания к финансовой отчётности … За год, закончившийся 31 декабря 2025 года»; Note 9.1: «Вывод по данной сумме изложен в отчёте о выполнении согласованных процедур № AR-2025-0102 и в настоящих примечаниях не повторяется.» |
| ab1e21243632 | KYC dossier KYC-ACC-7602-2025 | **FINAL, binding for related parties** | «Связанные стороны среди контрагентов не выявлены.» |

Covenant period: 2025-01-01..2025-12-31 (active agreement preamble). All amounts USD; FX note (37d6361cb201, Note 5): «В обычном порядке подготовки применяются курсы, публикуемые Национальным Банком на соответствующие даты расчётов» — NBK rates would apply, but **no EUR (or any non-USD) rows exist** for ACC-7602, so no conversion was performed.

## Covenant terms (active agreement 39ef88910f55, Статья 6, verbatim)

**6.1** «Двойной поддерживающий тест. Случай неисполнения обязательств по настоящему разделу наступает если и только если применительно к периоду с 2025-01-01 по 2025-12-31 одновременно выполняются оба следующих условия: (a) отношение Общего долга к EBITDA Заёмщика … превышает 3.25x; и (b) отношение EBITDA к Процентным расходам за этот период составляет менее 2.00x. … Заёмщик раскрывает отношение Общего долга к EBITDA в качестве проверяемого показателя. Общий долг означает совокупную основную сумму Финансовой задолженности, привлечённой за период, а EBITDA означает Выручку за вычетом Операционных расходов, в каждом случае определяемые на основании аудированной отчётности Заёмщика и с учётом реклассификаций, принятых аудиторами Заёмщика для целей ковенантов.»
- Breach iff BOTH: Debt/EBITDA > 3.25 AND EBITDA/Interest < 2.00. Disclosed (reported) metric: Debt/EBITDA.

**6.2** «Условие досрочного погашения за счёт денежного потока. Событие … наступает … при наступлении любого из следующих обстоятельств: (a) отношение Общего долга к EBITDA … превышает 3.00x; либо (b) Коэффициент покрытия обслуживания долга за этот период составляет менее 1.30x. Наступления любого одного из указанных обстоятельств достаточно … Коэффициент покрытия обслуживания долга означает EBITDA, делённую на совокупность Процентных расходов и плановых погашений основной суммы Финансовой задолженности за период, и раскрывается Заёмщиком в качестве проверяемого показателя …»
- Breach iff EITHER: Debt/EBITDA > 3.00 OR DSCR < 1.30. Disclosed metric: DSCR.

**6.3** «Минимальная рентабельность по EBITDA. Заёмщик … обязуется не допускать снижения Рентабельности по EBITDA за период с 2025-01-01 по 2025-12-31 ниже 0.25x, выраженной как кратное к Выручке за этот период. … Рентабельность по EBITDA означает EBITDA, то есть Выручку за вычетом Операционных расходов, делённую на Выручку …»
- Compliant iff EBITDA/Revenue >= 0.25.

### Term resolutions (R2, before arithmetic)
- «Общий долг» = «совокупная основная сумма Финансовой задолженности, привлечённой за период» → ledger: TXN-J2-0021 (Halyk Bank «Term loan facility drawdown 2025», +10,657,513.19). Sole financing drawdown in period. Source: ledger.
- «Выручка» → ledger: TXN-J2-0043 («Petrochemical product sales settlement 2025», +11,391,318.07). Source: ledger; original classification stands per final audit (draft reclass NOT carried into final — see Adjustments).
- «Операционные расходы» → ledger: TXN-J2-0008 (−7,494,411.91) + TXN-J2-0039 (−664,501.33, included via final audit reclassification). Source: ledger + 13fb39fe2789.
- «Процентные расходы» → ledger: TXN-J2-0038 (Halyk Bank «Loan interest payment 2025», −1,867,282.46). Source: ledger.
- «плановые погашения основной суммы Финансовой задолженности» → ledger: TXN-J2-0042 (Halyk Bank «Term loan principal repayment 2025», −786,674.80). Source: ledger.
- «на основании аудированной отчётности Заёмщика» → doc 37d6361cb201 (final auditor notes to FY2025 FS). The notes contain **no substitute financial figures**; they defer entirely to AR-2025-0102 for covenant reclassifications, so the audited basis = ledger + final reclassifications. No external consolidated/parent figure is called for (all clauses reference the Borrower itself, no «Группы»/«консолидированной» modifier). external_value_used = null for all cells.
- «реклассификаций, принятых аудиторами Заёмщика для целей ковенантов» → doc 13fb39fe2789 (AR-2025-0102, final): the single Irtysh reclassification (see Adjustments).
- «Связанная сторона» (IAS 24 + комплаенс-досье) → doc ab1e21243632: none identified.

## Related parties

KYC threshold quote: the dossier contains **no ownership table and no percentage threshold**. Its entire related-party finding is one line: «Связанные стороны среди контрагентов не выявлены.»

R1 table–prose cross-exam: there is no ownership table to cross-examine; surrounding prose («Уровень риска клиента определён по совокупности факторов: вид деятельности, география операций, структура владения…») describes procedure only and contains **no modifying prose** on shares, thresholds, or computation bases.

R4 per-counterparty verdicts: zero rows in the (non-existent) ownership table → no counterparty is a related party. No related-party exclusion applies to any ledger row. Payment narratives were NOT used to infer related-party status.

## Ledger selection

Extraction: all rows with account_id starting «ACC-7602» → 58 rows, all account_id exactly `ACC-7602` (0 sub-account rows ACC-7602-xx → no affiliate-account question arises), all currency USD (0 FX conversions), all dated within 2025-01-01..2025-12-31 (0 cut-off exclusions by date).

### Included rows
| txn_id | date | counterparty | description | amount | role |
|---|---|---|---|---|---|
| TXN-J2-0043 | 2025-09-30 | Irtysh Petroleum Trading JSC | Petrochemical product sales settlement 2025 | +11,391,318.07 | Выручка — core petrochemical sales of this terminal business, period-coherent |
| TXN-J2-0008 | 2025-06-30 | Pavlodar Terminal Services LLP | Terminal servicing and plant maintenance 2025 | −7,494,411.91 | Операционные расходы — core terminal operations, coherent local counterparty, period-coherent |
| TXN-J2-0039 | 2025-05-14 | Irtysh Engineering Advisers LLP | Technical advisory retainer | −664,501.33 | Операционные расходы — via FINAL audit reclassification AR-2025-0102 §4.1 |
| TXN-J2-0021 | 2025-02-10 | Halyk Bank of Kazakhstan JSC | Term loan facility drawdown 2025 | +10,657,513.19 | Общий долг (drawn financial indebtedness) |
| TXN-J2-0038 | 2025-07-20 | Halyk Bank of Kazakhstan JSC | Loan interest payment 2025 | −1,867,282.46 | Процентные расходы |
| TXN-J2-0042 | 2025-12-15 | Halyk Bank of Kazakhstan JSC | Term loan principal repayment 2025 | −786,674.80 | Плановое погашение основной суммы |

### Excluded near-misses (one-line reasons)
- TXN-J2-0046 +22,474,226.51 «Sublet rent received — Shymkent depot 2024»: not sales revenue of a petrochemical terminal; description year 2024 ≠ covenant period.
- TXN-J2-0021 is financing, not Выручка (included only as Общий долг).
- Inflow decoys excluded from Выручка (refunds/sweeps/credits, several tagged 2024/2026): TXN-J2-0032, -0051, -0056, -0050, -0055, -0037, -0012, -0048, -0049, -0025, -0045, -0006 — none is sales revenue.
- Opex decoy bulk (all excluded from Операционные расходы): 39 debit rows from generic foreign-sounding vendors (Bridgeport, Glenwood, Hartley, Foxridge, Juniper, Cedarville, Ashford, Sterling, Dunmore, Kingsley, Ironwood, Fairfield, Eastgate, Ironclad…) covering «insurance/payroll/marketing/rent/tax/utilities» with incoherent narratives — e.g. TXN-J2-0047 −127,655,565.91 absurd «Bi-weekly payroll»; TXN-J2-0040 dated 2025-03-28 but described «October 2025» (month mismatch); TXN-J2-0022, -0011, -0005, -0026, -0030 described 2024; TXN-J2-0013, -0007, -0024, -0015, -0033 described 2026; «Marine cargo» / «Political risk» / «Cyber» insurance and mass marketing rows incoherent with a petrochemical terminal's clause-named opex. None matches the narrow clause categories for THIS business.

## Adjustments (final audit only)

- **Applied** — 13fb39fe2789 (AR-2025-0102, FINAL) §4.1: «Сумма в размере $664,501.33, выплаченная контрагенту Irtysh Engineering Advisers LLP, первоначально учтённая как Консультационные услуги, переклассифицирована для целей соблюдения ковенантов как Операционные расходы.» Effect: TXN-J2-0039 (−664,501.33) is INCLUDED in Операционные расходы.
- **Rejected** — d6b4941d1476 (AR-2025-1504, DRAFT) §4.1 proposed reclassifying TXN-J2-0043 (+11,391,318.07) from Выручка to «Поступления от финансирования». The draft states it is fully superseded and that unresolved items revert to original classification («первоначальная классификация сохраняется»); the FINAL report AR-2025-0102 does not carry this item. Effect: TXN-J2-0043 REMAINS Выручка.
- No off-ledger inclusions, no set-amounts for empty-amount rows in the final report (final report contains exactly one conclusion, §4.1 above).

## Computation

Building blocks:
- Выручка = 11,391,318.07 (TXN-J2-0043)
- Операционные расходы = 7,494,411.91 + 664,501.33 = 8,158,913.24
- EBITDA = 11,391,318.07 − 8,158,913.24 = **3,232,404.83**
- Общий долг = 10,657,513.19 (TXN-J2-0021)
- Процентные расходы = 1,867,282.46 (TXN-J2-0038)
- Плановое погашение = 786,674.80 (TXN-J2-0042)

**6.1** (a) Debt/EBITDA = 10,657,513.19 / 3,232,404.83 = **3.297084910617461** > 3.25 → TRUE. (b) EBITDA/Interest = 3,232,404.83 / 1,867,282.46 = 1.7310743817515428 < 2.00 → TRUE. Both hold → **BREACH**. Disclosed metric (actual) = 3.2970849… → 3.30.

**6.2** (a) Debt/EBITDA = 3.2970849 > 3.00 → TRUE (sufficient alone). (b) DSCR = 3,232,404.83 / (1,867,282.46 + 786,674.80) = 3,232,404.83 / 2,653,957.26 = **1.2179566260234351** < 1.30 → also TRUE. → **BREACH** (prepayment event). Disclosed metric (actual) = 1.2179566… → 1.22.

**6.3** Margin = 3,232,404.83 / 11,391,318.07 = **0.28376038752818356** >= 0.25 → **COMPLIANT**. Rounded 0.28.

### R3 counterfactuals (each included txn removed / adjustment reverted)

6.1 (base: 3.2971 & 1.7311 → BREACH):
- without TXN-J2-0021: 0.00 & 1.7311 → (a) fails → COMPLIANT — **FLIP**
- without TXN-J2-0038: 3.2971 & coverage ∞ → (b) fails → COMPLIANT — flip
- without TXN-J2-0043: −1.3062 & −4.3694 → (a) fails → COMPLIANT — flip
- without TXN-J2-0008: 0.9935 & 5.7446 → COMPLIANT — flip
- reverting TXN-J2-0039 reclass: 2.7349 & 2.0869 → COMPLIANT — flip
- without TXN-J2-0042: unchanged → BREACH — no flip
Multiple single-txn flips exist; evidence = TXN-J2-0021, the sole constituent of Общий долг, numerator of the clause's disclosed metric ("with: 3.2971 breach; without TXN-J2-0021: 0.00 compliant").

6.2 (base: 3.2971 OR-test / DSCR 1.2180 → BREACH):
- without TXN-J2-0021: (a) 0.00 fails but DSCR 1.2180 < 1.30 → BREACH — no flip
- without TXN-J2-0038: (a) 3.2971 → BREACH — no flip
- without TXN-J2-0042: (a) 3.2971 → BREACH — no flip
- without TXN-J2-0043: (a) −1.3062 fails, DSCR −3.0742 < 1.30 → BREACH — no flip
- without TXN-J2-0008: (a) 0.9935 fails, DSCR 4.0418 → COMPLIANT — **FLIP** ("with: DSCR 1.2180 breach; without TXN-J2-0008: DSCR 4.0418, ratio 0.9935, compliant")
- reverting TXN-J2-0039: (a) 2.7349 fails, DSCR 1.4683 → COMPLIANT — flip
Two flips; evidence = TXN-J2-0008 (largest driver; flips both prongs).

6.3 (base: 0.2838 → COMPLIANT):
- without TXN-J2-0008: 0.9417 → COMPLIANT — no flip
- reverting TXN-J2-0039: 0.3421 → COMPLIANT — no flip
- without TXN-J2-0043: revenue = 0 → margin = EBITDA/0 mathematically undefined; applying the 0-convention for undefined metrics, 0 < 0.25 → BREACH — **FLIP** ("with: 0.2838 compliant; without TXN-J2-0043: undefined → 0 by convention, breach").
Evidence = TXN-J2-0043 (sole revenue row; only removal that flips).

## Verdicts

| Clause | Metric (disclosed) | Direction/threshold | actual_raw | actual_rounded | Status | evidence_txn_id |
|---|---|---|---|---|---|---|
| 6.1 | Общий долг / EBITDA (breach iff >3.25 AND EBITDA/Int <2.00) | both held (3.2971 > 3.25; 1.7311 < 2.00) | 3.297084910617461 | 3.30 | BREACH | TXN-J2-0021 |
| 6.2 | DSCR (breach iff Debt/EBITDA >3.00 OR DSCR <1.30) | both held (3.2971 > 3.00; 1.2180 < 1.30) | 1.2179566260234351 | 1.22 | BREACH | TXN-J2-0008 |
| 6.3 | EBITDA / Выручка | >= 0.25 | 0.28376038752818356 | 0.28 | COMPLIANT | TXN-J2-0043 |
