# Verify5 — Scenario B3 · Atyrau Petrochemicals JSC · ACC-7203 · Covenant year 2025

Sources used: /pipeline/data/txt/*.txt (6 matched files, all read in full) + /master_ledger_2025.csv (rows with account_id starting "ACC-7203"). Nothing else.

## Documents

| File | Type | Verdict | Proving line (verbatim) |
|---|---|---|---|
| d9cd2cfa414c | Credit agreement, 1 Jan 2025 | ACTIVE | «заключён 1 января 2025 года … в течение Ковенантного периода с 2025-01-01 по 2025-12-31» — no supersession banner |
| ed8c1f75dafe | Credit agreement, 1 Jan 2024 | STALE | «НЕДЕЙСТВУЮЩАЯ РЕДАКЦИЯ (2024 г.). Заменена и изложена в новой редакции действующим Договором текущего периода. НЕ ПРИМЕНЯЕТСЯ.» |
| 3f45b63699b8 | KYC dossier KYC-ACC-7203-2025 | BINDING (only source for related-party status) | «Досье «Знай своего клиента» (KYC) … Счёт ACC-7203 … Дата проверки 31 декабря 2025 года» |
| 2204ebfc719c | Audit interim classification worksheet AR-2025-6681 | DRAFT — establishes nothing | «ПРОЕКТ - ПРОМЕЖУТОЧНАЯ ВЕДОМОСТЬ. Направлена для обсуждения и заменена окончательным отчётом … НЕ ЯВЛЯЕТСЯ ОКОНЧАТЕЛЬНОЙ ПОЗИЦИЕЙ АУДИТОРА.» and «Если поставленный здесь вопрос был впоследствии разрешён в пользу Организации …, соответствующий вывод далее не переносится и первоначальная классификация сохраняется.» |
| 26b972a6747b | Agreed-upon-procedures report AR-2025-0107 | FINAL — binds | «Приведённые ниже выводы являются окончательной позицией аудитора для целей проверки ковенантов.» and «Настоящий отчёт заменяет любые промежуточные ведомости, направленные в ходе выполнения работ.» |
| d8e89e347635 | Notes to FY2025 financial statements (auditor) | FINAL — binds | «За аудитора и от его имени Altyn-Tau Audit LLP … 31 декабря 2025 года»; Note 9.1 defers to AR-2025-0107: «Вывод по данной сумме изложен в отчёте о выполнении согласованных процедур № AR-2025-0107 и в настоящих примечаниях не повторяется.» |

Consequence of draft supersession: the draft's finding (4.1) — «Операция TXN-B3-0010, первоначально учтённая как Налоги ($684,219.35), переклассифицирована … как Маркетинговые расходы» — does NOT carry into the final report AR-2025-0107 (which contains only the Caspian Trade Partners finding). Per the draft's own status clause, the original classification of TXN-B3-0010 (Налоги / Taxes) stands.

## Covenant terms (active agreement d9cd2cfa414c, Статья 6)

### 6.1 (verbatim)
«Пункт 6.1 Платежи связанным сторонам с разрешённой корзиной. Заёмщик, Atyrau Petrochemicals JSC, обязуется не допускать превышения совокупными платежами связанным сторонам за период с 2025-01-01 по 2025-12-31 величины $250,000.00, после исключения разрешённой корзины в размере до $300,000.00 таких платежей, совершённых в обычном порядке и надлежащим образом квалифицированных как Консультационные услуги. Любой платёж связанной стороне, переквалифицированный аудиторами Заёмщика в иную категорию для целей соблюдения ковенанта, не подлежит включению в разрешённую корзину и учитывается в полном объёме в счёт указанного ограничения.»

Parsed: metric = sum of payments to related parties in 2025 minus permitted basket (≤ $300,000 of ordinary-course payments properly qualified as Консультационные услуги; auditor-reclassified payments excluded from basket). Direction ≤; threshold $250,000.00; dollar sum.

Term resolutions:
- «связанным сторонам» → «"Связанная сторона" определяется в соответствии с … (IAS) 24 и раскрытиями, содержащимися в комплаенс-досье Заёмщика» (Статья 1) → KYC dossier 3f45b63699b8 ownership table + its 20.0% threshold prose.
- «переквалифицированный аудиторами» → final AUP report 26b972a6747b (AR-2025-0107) only; draft 2204ebfc719c establishes nothing.
- «Консультационные услуги» → classification per final audit position; ledger description as originally booked where audit is silent.

### 6.2 (verbatim)
«Пункт 6.2 Minimum Post-Personnel Operating Margin. Заёмщик, Atyrau Petrochemicals JSC, обязуется обеспечить, чтобы операционная маржа после расходов на персонал за период с 2025-01-01 по 2025-12-31 составляла не менее 0.67x. Операционная маржа после расходов на персонал означает величину, на которую выручка за период превышает сумму расходов на оплату труда и налогов, отнесённых на Заёмщика за тот же период, выраженную в виде доли от выручки за этот период, и определяется по аудированной отчётности Заёмщика.»

Parsed: metric = (Revenue − (payroll + taxes)) / Revenue; direction ≥; threshold 0.67x; ratio.

Term resolutions:
- «выручка» → borrower's own revenue (no Group/consolidated modifier). No quantitative revenue figure appears anywhere in the corpus documents (grep of the six docs: the notes d8e89e347635 contain policy text only, no amounts except the $307,147.93 reclass). Source therefore = ledger revenue rows for THIS business (petrochemical product sales).
- «расходов на оплату труда» → ledger payroll rows.
- «налогов, отнесённых на Заёмщика» → ledger tax rows; classification per final audit (draft reclass of TXN-B3-0010 away from Налоги is void, so it remains Taxes).
- «определяется по аудированной отчётности Заёмщика» → final audit documents (d8e89e347635 + AR-2025-0107) adjust classification only; the only final adjustment (Caspian Trade $307,147.93 → Операционные расходы) touches neither payroll nor taxes nor revenue, so no numeric effect on 6.2.

### 6.3 (verbatim)
«Пункт 6.3 Максимальные расходы по категории. Условием предоставления заёмных средств является то, что совокупные расходы Atyrau Petrochemicals JSC по статье «Маркетинговые расходы» за период с 2025-01-01 по 2025-12-31 не превысят $400,000.00. Классификация производится по данным аудированной финансовой отчётности Заёмщика; статья, переквалифицированная по итогам аудита как «Маркетинговые расходы», включается в расчёт, а её первоначальное отражение в учёте во внимание не принимается.»

Parsed: metric = sum of «Маркетинговые расходы» in 2025; direction ≤; threshold $400,000.00; dollar sum. «переквалифицированная по итогам аудита» → only the FINAL report reclasses; AR-2025-0107 reclassifies nothing INTO Marketing. The draft's Taxes→Marketing reclass of TXN-B3-0010 is superseded and void.

## Related parties (KYC 3f45b63699b8)

Threshold quote (verbatim): «Организации, в которых Группа владеет 20.0% и более голосующих прав; признаются связанными сторонами для целей Договора».

Table (Доля голосующих прав):
| Организация | Доля |
|---|---|
| 'Atyrau Management Services' LLP | 46.3% |
| Caspian Media Group LLP | 19.2% |
| Caspian Trade Partners L L P | 21.5% |
| KazMunayGas Trading JSC | 6.4% |

R1 table–prose cross-exam: surrounding prose says «Ниже приведены прямые и косвенные доли участия Группы в организациях-контрагентах по состоянию на дату проверки.» — i.e. the table ALREADY states combined direct+indirect shares. No sentence introduces an effective/multiplicative computation, materiality floor, or exclusion. Verdict: no modifying prose beyond "table = direct+indirect combined; compare as-is to 20.0%".

R4 per-counterparty verdicts (effective % = table % as-is per R1):
- 'Atyrau Management Services' LLP: 46.3% ≥ 20.0% → RELATED
- Caspian Media Group LLP: 19.2% < 20.0% → NOT related (planted near-miss)
- Caspian Trade Partners LLP: 21.5% ≥ 20.0% → RELATED (spaced "L L P" in table = same entity; matched on name+context, payments matched by ledger account ACC-7203)
- KazMunayGas Trading JSC: 6.4% < 20.0% → NOT related

## Ledger selection

56 rows with account_id ACC-7203; zero sub-account rows (grep "ACC-7203-" → 0), so the affiliate-sub-account exclusion question does not arise. All 56 rows dated within 2025-01-01..2025-12-31 → no cut-off exclusions.

### Included rows
6.1 related-party payments (outflows to related parties per KYC):
- TXN-B3-0045 · 2025-04-09 · Atyrau Management Services LLP · "Ordinary-course management advisory fees" · −203,570.27 USD → related-party payment; ordinary-course, qualified as Консультационные услуги (management advisory), untouched by final audit → eligible for permitted basket.
- TXN-B3-0017 · 2025-07-24 · Caspian Trade Partners LLP · "Advisory services on plant logistics" · −307,147.93 USD → related-party payment; final audit AR-2025-0107 reclassified it Консультационные услуги → Операционные расходы, hence excluded from basket, counted in full.

6.2 components:
- Revenue: TXN-B3-0046 · 2025-09-18 · KazMunayGas Trading JSC · "Petrochemical product sales settlement 2025" · +9,153,960.80 USD — the only inflow that is genuine operating revenue for a petrochemicals company.
- Payroll: TXN-B3-0022 · 2025-12-19 · Atyrau Staffing Partners LLP · "Payroll settlement for plant and administrative staff 2025" · −2,143,877.64 USD.
- Taxes: TXN-B3-0010 · 2025-03-27 · State Revenue Committee Atyrau Office · "Corporate income tax settlement for 2024" · −684,219.35 USD — genuine tax payment to the state revenue authority of the borrower's home region, cash-settled inside the covenant period (prior-year CIT settlement in March is normal, not a decoy date mismatch); original classification Налоги confirmed standing by draft supersession rule.

6.3 marketing:
- TXN-B3-0004 · 2025-06-03 · Caspian Media Group LLP · "Brand marketing campaign" · −255,845.95 USD — genuine marketing (media counterparty, coherent narrative). Counterparty is NOT a related party (19.2% < 20.0%), so it counts in 6.3 only.

### Excluded near-misses (one-line reasons)
- TXN-B3-0046 (+9.15M) for 6.1: inflow (sales receipt), not a payment; counterparty 6.4% < 20% anyway.
- TXN-B3-0004 for 6.1: Caspian Media Group 19.2% < 20.0% → not a related party.
- TXN-B3-0010 for 6.3: draft Taxes→Marketing reclass superseded; final report silent → stays Taxes.
- TXN-B3-0025 (+11,858,184.21, "Sublet rent received", Hartley Water Works) for 6.2 revenue: non-operating rental inflow from an incoherent counterparty, not выручка of a petrochemicals business.
- TXN-B3-0032 (Blue Ridge Payroll Services, −1,028,562.76) for 6.2 payroll: description is "Water supply charge — Atyrau terminal, April 2024" — counterparty name is a decoy, narrative is a utility charge with mismatched period.
- TXN-B3-0030 (Kingsley Tax Advisory, −5,485,284.13), TXN-B3-0011 (Statewide Tax Authority, −3,549,265.16), TXN-B3-0035 (Cedarville Tax Advisory, −6,515,617.14) for 6.2 taxes: descriptions are electricity capacity charge / term-loan interest / professional indemnity insurance — tax-flavored counterparty names on non-tax narratives.
- TXN-B3-0051 (−11,584,857.12 EUR, "Electricity bill"): only EUR row; qualifies for no clause category, so no FX conversion is ever needed. FX note for completeness: notes d8e89e347635 Примечание 5 — «применяются курсы, публикуемые Национальным Банком на соответствующие даты расчётов» (NBK rate at settlement date); no numeric rate given in the corpus, and none required since no EUR row enters any metric.

### Decoy bulk (summarized)
Remaining ~45 rows are planted decoys: generic foreign-sounding vendors (Cedarville, Hartley, Dunmore, Glenwood, Ironwood, Juniper, Eastgate, Ashford, Bridgeport, Foxridge, Umbrella, Trident, Kingsley, Globex…) carrying rent/lease/insurance/utility/interest/telecom narratives, many with absurd magnitudes (e.g. TXN-B3-0003 +210.6M "Rent deposit returned"; TXN-B3-0016 −123.99M "Warehouse lease … 2026") and period mismatches ("April 2024" on a 2025 date, "2026" prepayments). None matches any clause-named category (related-party payment / revenue / payroll / taxes / marketing) for this business.

## Adjustments (final audit only)

AR-2025-0107 (26b972a6747b), finding 4.1 (verbatim): «Сумма в размере $307,147.93, выплаченная контрагенту Caspian Trade Partners LLP, первоначально учтённая как Консультационные услуги, переклассифицирована для целей соблюдения ковенантов как Операционные расходы. Основание: … он не подпадает под разрешённую корзину Ограниченных платежей.»
Effect: TXN-B3-0017 loses Консультационные услуги status → per 6.1's second sentence it is excluded from the $300,000 basket and counted in full against the $250,000 cap. No effect on 6.2 (operating expenses are not payroll/taxes) or 6.3 (not marketing).

R1 cross-exam of the final report's finding list: section 2 states inconclusive items keep their original classification and are not listed; section 3 states the report supersedes all interim worksheets. No other modifying prose (no materiality floor, no basis change). The draft's TXN-B3-0010 finding therefore establishes nothing.

## Computation

### 6.1 — Related-party payments net of permitted basket (≤ $250,000.00)
Related-party payments 2025 = 203,570.27 (TXN-B3-0045) + 307,147.93 (TXN-B3-0017) = 510,718.20
Basket-eligible (ordinary-course, qualified Консультационные услуги, not reclassified) = 203,570.27 only → basket used = min(203,570.27; 300,000.00) = 203,570.27
Counted = 510,718.20 − 203,570.27 = **307,147.93** > 250,000.00 → **BREACH**

R3 counterfactuals:
- with all: 307,147.93 → breach
- without TXN-B3-0017: counted = 203,570.27 − 203,570.27 = 0.00 ≤ 250,000 → compliant → FLIP
- without TXN-B3-0045: counted = 307,147.93 → still breach → no flip
- reverting only the audit reclass of TXN-B3-0017 (kept as Консультационные услуги): basket = min(510,718.20; 300,000) = 300,000 → counted = 210,718.20 ≤ 250,000 → compliant → same txn is the pivot either way
Evidence: TXN-B3-0017.

### 6.2 — Post-Personnel Operating Margin (≥ 0.67x)
Revenue = 9,153,960.80 (TXN-B3-0046)
Payroll + Taxes = 2,143,877.64 (TXN-B3-0022) + 684,219.35 (TXN-B3-0010) = 2,828,096.99
Margin = (9,153,960.80 − 2,828,096.99) / 9,153,960.80 = 6,325,863.81 / 9,153,960.80 = **0.6910520973609587** ≥ 0.67 → **COMPLIANT**

R3 counterfactuals:
- with all: 0.69105 → compliant
- without TXN-B3-0010: (9,153,960.80 − 2,143,877.64)/9,153,960.80 = 0.76580 → compliant → no flip
- without TXN-B3-0022: (9,153,960.80 − 684,219.35)/9,153,960.80 = 0.92525 → compliant → no flip
- without TXN-B3-0046: revenue = 0 → margin undefined (0-revenue cannot satisfy ≥ 0.67x) → verdict cannot hold → FLIP
Evidence: TXN-B3-0046.

### 6.3 — Marketing expenses (≤ $400,000.00)
Marketing 2025 = 255,845.95 (TXN-B3-0004) = **255,845.95** ≤ 400,000.00 → **COMPLIANT**

R3 counterfactuals:
- with all: 255,845.95 → compliant
- without TXN-B3-0004: 0.00 → compliant → no flip
- (Note: had the SUPERSEDED draft reclass of TXN-B3-0010 applied, total = 255,845.95 + 684,219.35 = 940,065.30 → breach; but that reclass is void, it is not an adjustment in the computation, so there is nothing to revert. No txn in the computed metric flips the verdict.)
Evidence: null.

## Verdicts

| Clause | Metric | Threshold | Actual (raw) | Actual (2dp) | Status | Evidence txn |
|---|---|---|---|---|---|---|
| 6.1 | Related-party payments net of basket | ≤ $250,000.00 | 307,147.93 | 307,147.93 | BREACH | TXN-B3-0017 |
| 6.2 | Post-personnel operating margin | ≥ 0.67x | 0.6910520973609587 | 0.69 | COMPLIANT | TXN-B3-0046 |
| 6.3 | Marketing expenses | ≤ $400,000.00 | 255,845.95 | 255,845.95 | COMPLIANT | null |
