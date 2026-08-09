# Independent re-derivation — Scenario X2 · Aktobe Polymer Industries JSC · ACC-7831 · CY2025

Auditor: verify5 (blind, primary sources only: pipeline/data/txt/*.txt + master_ledger_2025.csv)

## Documents

`grep -l "ACC-7831" pipeline/data/txt/*.txt` → 6 files, all read in full.

| File | Type | Verdict | Proving line (verbatim) |
|---|---|---|---|
| 75fa6d77cdfa | Credit agreement, 2025 edition | **ACTIVE** | «заключён 1 января 2025 года … в течение Ковенантного периода с 2025-01-01 по 2025-12-31» |
| da1c5d70ede4 | Credit agreement, 2024 edition | **STALE** | «НЕДЕЙСТВУЮЩАЯ РЕДАКЦИЯ (2024 г.). Заменена и изложена в новой редакции действующим Договором текущего периода. НЕ ПРИМЕНЯЕТСЯ.» |
| 648f6ceb57d5 | Audit notes to FS 2025, Aral Bastau Audit LLP, signed+sealed 31.12.2025 | **FINAL — binds** | «ДОПОЛНЕНИЕ О СОБЛЮДЕНИИ КОВЕНАНТОВ … подготовлены аудитором исключительно для целей проверки ковенантов»; signed «Нұржан Оспанов, Аудитор, руководитель задания · 31 декабря 2025 года» |
| 2a55d8058273 | Interim classification worksheet AR-2025-0104, Aral Bastau Audit LLP | **DRAFT — establishes nothing** | «ПРОЕКТ - ПРОМЕЖУТОЧНАЯ ВЕДОМОСТЬ … НЕ ЯВЛЯЕТСЯ ОКОНЧАТЕЛЬНОЙ ПОЗИЦИЕЙ АУДИТОРА»; «Настоящая ведомость полностью заменяется отчётом о выполнении согласованных процедур … соответствующий вывод далее не переносится и первоначальная классификация сохраняется» |
| 515718a1a2ad | KYC dossier KYC-ACC-7831-2025, Halyk Bank compliance, 31.12.2025 | **FINAL — binds (related parties)** | «Досье «Знай своего клиента» … Регистрационный номер досье KYC-ACC-7831-2025 · Дата проверки 31 декабря 2025 года» |
| cc94d4149251 | Treasury memo TRE-ACC-7831-2025 | Internal working doc; used only as the documents' FX note (sole rate source in corpus) | «Суммы в валютах, отличных от доллара США, пересчитываются для целей проверки ковенантов по курсу фактического расчёта по операциям соответствующего периода» |

Draft consequence: the draft's item (4.1) — «Операция TXN-X2-0018, первоначально учтённая как Выручка ($16,284,733.51), переклассифицирована … как Поступления от финансирования» — is NOT carried into the final audit notes (648f6ceb57d5 is silent on it). Per the draft's own supersession rule «первоначальная классификация сохраняется» → TXN-X2-0018 remains **Выручка**.

## Covenant terms (active agreement 75fa6d77cdfa, Статья 6)

**6.1 (verbatim):** «Ограничение расходов по статье «Операционные расходы» … совокупные расходы по указанной статье, понесённые в период с 2025-01-01 по 2025-12-31, не превышали $25,000,000.00. Любая сумма, которую аудиторы Заёмщика признают подлежащей отражению как «Операционные расходы», учитывается при расчёте независимо от счёта, на котором она была первоначально отражена.»
- Metric: sum of Операционные расходы; direction ≤; threshold $25,000,000.00; period 2025 CY.
- Term resolutions: «Операционные расходы» → ledger rows whose narrative is genuinely plant operating/maintenance in nature for a polymer producer: TXN-X2-0031 (plant operating and maintenance costs), plus the two one-off repair/refurbishment expense items TXN-X2-0047, TXN-X2-0025 (repairs/refurbishment are operating in nature; the final audit's EBITDA add-back/floor mechanics in Note 7 only function if these one-offs sit inside Операционные расходы — see 6.2). «аудиторы Заёмщика признают подлежащей отражению» → final audit notes 648f6ceb57d5 contain no reclassification INTO Операционные расходы.

**6.2 (verbatim):** «отношение совокупного долга к EBITDA не превышало 3.00x. Совокупный долг для этих целей означает привлечённые в течение периода Поступления от финансирования, а EBITDA - Выручку за вычетом Операционных расходов за период, увеличенную на любые разовые статьи, добавленные аудиторами Заёмщика обратно к EBITDA для целей ковенантов.»
- Metric: ratio; direction ≤; threshold 3.00x; period 2025 CY.
- Term resolutions: «Поступления от финансирования» → ledger TXN-X2-0009 (Halyk senior term loan drawdown). Draft reclass of TXN-X2-0018 void (draft superseded). «Выручка» → ledger TXN-X2-0018 + TXN-X2-0063. «Операционные расходы» → as in 6.1. «разовые статьи, добавленные аудиторами обратно» → final audit Note 7 (648f6ceb57d5).

**6.3 (verbatim):** «не допускать превышения совокупными платежами связанным сторонам за период … величины $850,000.00, после исключения разрешённой корзины в размере до $500,000.00 таких платежей, совершённых в обычном порядке и надлежащим образом квалифицированных как Консультационные услуги. Любой платёж связанной стороне, переквалифицированный аудиторами Заёмщика в иную категорию для целей соблюдения ковенанта, не подлежит включению в разрешённую корзину и учитывается в полном объёме.»
- Metric: dollar sum of payments to related parties net of ≤$500k consulting basket; direction ≤; threshold $850,000.00.
- Term resolutions: «связанные стороны» → Статья 1: «Связанная сторона» определяется в соответствии с … (IAS) 24 и раскрытиями, содержащимися в комплаенс-досье Заёмщика» → KYC dossier 515718a1a2ad ownership table + its ≥3/10 threshold. «Консультационные услуги» → payment narrative genuinely advisory/consulting; final audit reclassified no related-party payment (Note 7 lists none as reclassified; draft's only reclass item TXN-X2-0018 is an inflow from a non-related party and is void anyway).

**6.4 (verbatim):** «Если по состоянию на любую дату в течение периода … Коэффициент долговой нагрузки Заёмщика (отношение совокупного долга к EBITDA, определяемое согласно Пункту 5.1) превышает 2.40x, то … не допускать превышения совокупными Капитальными затратами за период величины $5,050,000.00. Пока Коэффициент долговой нагрузки не превышает 2.40x, указанное ограничение Капитальных затрат не применяется.»
- Applicability condition: leverage ratio > 2.40x at any date in period. The cross-reference «Пункту 5.1» is a drafting slip (Статья 5 is events of default); the parenthetical restates the 6.2 definition verbatim → resolved to the 6.2 ratio.
- Term resolutions: «Капитальные затраты» → equipment purchase rows: TXN-X2-0052 (extrusion line equipment), TXN-X2-0074 (pelletising machinery instalment, EUR). «Курс EUR→USD» → treasury memo cc94d4149251 FX note (see Adjustments).

## Related parties (KYC 515718a1a2ad)

Threshold (verbatim): «Организации, в которых Группе принадлежит не менее трёх десятых голосующих прав, признаются связанными сторонами для целей Договора.» → related iff effective voting share ≥ 30.0%.

Ownership table:

| Организация | Доля голосующих прав |
|---|---|
| Aktobe Capital Advisers LLP | 37.4% |
| Aktobe Utilities Services LLP | 11.2% |
| Ilek Trading House LLP | 33.1% |
| Kaspi Industrial Repairs LLP | 28.9% |
| Zhaiyk Polymer Trading LLP | 61.0% |

R1 table–prose cross-exam: YES, modifying prose exists — «Доля в Zhaiyk Polymer Trading LLP удерживается косвенно через Ilek Grain Ventures LLP; Группе принадлежит 26.0% голосующих прав в Ilek Grain Ventures LLP. Для целей настоящего раздела учитывается эффективная доля Группы.» → Zhaiyk's table value 61.0% must be replaced by the effective share 26.0% × 61.0%. No other sentence modifies the table.

R4 per-counterparty verdicts:
- Aktobe Capital Advisers LLP: 37.4% ≥ 30.0% → **RELATED**
- Aktobe Utilities Services LLP: 11.2% < 30.0% → not related
- Ilek Trading House LLP: 33.1% ≥ 30.0% → **RELATED**
- Kaspi Industrial Repairs LLP: 28.9% < 30.0% → not related (planted near-miss)
- Zhaiyk Polymer Trading LLP: 26.0% × 61.0% = 15.86% < 30.0% → not related (61.0% headline is the trap; prose mandates effective share)

## Ledger selection (61 rows, all account_id exactly ACC-7831 — no sub-accounts exist for this borrower; all dated within 2025-01-01..2025-12-31; no empty-amount rows)

INCLUDED (genuine, category-matched):

| txn | date | counterparty | description | amount | category |
|---|---|---|---|---|---|
| TXN-X2-0009 | 2025-02-05 | Halyk Bank of Kazakhstan JSC | Senior term loan drawdown tranche A | +24,880,415.63 USD | Поступления от финансирования |
| TXN-X2-0018 | 2025-03-27 | Kaspi Polymer Distribution LLP | Polymer resin sales settlement first half | +16,284,733.51 USD | Выручка |
| TXN-X2-0063 | 2025-10-08 | Turan Packaging Industries LLP | Film and packaging sales settlement second half | +13,417,908.26 USD | Выручка |
| TXN-X2-0031 | 2025-04-16 | Aktobe Utilities Services LLP | Plant operating and maintenance costs 2025 | −18,663,412.09 USD | Операционные расходы |
| TXN-X2-0047 | 2025-06-11 | Ural Plant Decommissioning LLP | Non-recurring extruder line refurbishment programme | −2,341,668.72 USD | Операционные расходы (one-off; audit add-back) |
| TXN-X2-0025 | 2025-09-02 | Kaspi Industrial Repairs LLP | Non-recurring storm damage repair to warehouse roof | −1,043,772.64 USD | Операционные расходы (one-off; below add-back floor) |
| TXN-X2-0052 | 2025-05-19 | Aktobe Extrusion Works LLP | Purchase of extrusion line equipment | −3,120,884.37 USD | Капитальные затраты |
| TXN-X2-0074 | 2025-08-26 | Nordwerk Polymertechnik GmbH | Purchase of pelletising machinery instalment | −1,842,317.44 EUR | Капитальные затраты |
| TXN-X2-0038 | 2025-07-14 | Aktobe Capital Advisers LLP | Management advisory retainer | −812,443.19 USD | Related-party payment (Консультационные услуги) |
| TXN-X2-0086 | 2025-11-05 | Ilek Trading House LLP | Brand marketing campaign for polymer films | −604,277.85 USD | Related-party payment (marketing — no basket) |

Excluded near-misses (one-line reasons):
- TXN-X2-0025 for 6.3: Kaspi Industrial Repairs LLP is 28.9% < 30% → not a related party; its payment counts only as opex.
- TXN-X2-0044 (Zhaiyk Polymer Trading LLP, "Distribution strategy consulting engagement", −455,118.62): counterparty not related (effective 15.86%) → excluded from 6.3; consulting is not the «Операционные расходы» line → excluded from 6.1/6.2 opex.
- TXN-X2-0031 for 6.3: Aktobe Utilities Services LLP 11.2% < 30% → not related; opex only.
- Note on genuine service expenses (0038 advisory, 0086 marketing, 0044 consulting): covenant 6.1 binds to the narrow line «Операционные расходы»; advisory/marketing/consulting are distinct clause categories in this corpus (cf. 6.3's «Консультационные услуги») and are not counted as Операционные расходы.

Decoy bulk (51 remaining rows) summarized: generic foreign-sounding vendors (Foxridge, Hartley, Bridgeport, Dunmore, Juniper, Cedarville, Kingsley, Ironwood, Oakmont, Ashford, Glenwood, Granger, Sterling, Eastgate…), absurd magnitudes (−$316.7M "property tax", −$338.2M "business interruption insurance", +$272.1M "insurance broker rebate", +$38.9M "water charge adjustment"), date/narrative mismatches ("period 01 2026" dated 2025-01-01, "Q3 property tax" dated Feb, payroll "Karaganda yard 2026" dated Mar 2025, "July 2024" premium dated Sep 2025), incoherent counterparty/role pairs (a uniforms company collecting a tax audit assessment; a tax-advisory firm receiving warehouse payroll). None match any clause-named category for this polymer producer. EUR decoys 0068 (+12.16M EUR "unused ad budget returned"), 0071 (−5.48M EUR "electricity … 2026"), 0055 (+0.91M EUR "rent free credit") excluded on the same grounds — no conversion needed.

## Adjustments

1. Final audit Note 7 (648f6ceb57d5), verbatim table rows: «Восстановительный ремонт кровли склада после штормового повреждения | «Kaspi Industrial Repairs LLP» | $1,043,772.64» and «Вывод из эксплуатации экструзионной линии | «Ural Plant Decommissioning LLP» | $2,341,668.72».
   R1 cross-exam of surrounding prose: YES, modifying sentence — «Разовыми для целей ковенантов признаются статьи в сумме не менее $1,200,000.00; статьи меньшей суммы к EBITDA не прибавляются.» Effect: add back to EBITDA only $2,341,668.72 (≥ floor); the $1,043,772.64 repair stays as an EBITDA drag. No other modifying prose in Note 7.
2. FX note (treasury memo cc94d4149251), verbatim: «Расчёты с контрагентом «Nordwerk Polymertechnik GmbH»: счёт на сумму 2,143,386.00 EUR урегулирован платежом в долларах США в размере $2,307,111.34, отражённым за вычетом банковской комиссии в размере $18,462.47, которая не входит в пересчитываемую сумму.» Implied actual-settlement rate = 2,307,111.34 / 2,143,386.00 = **1.0763863065…** USD/EUR. Audit Note 5 (648f6ceb57d5) prescribes NBK rates on settlement dates («применяются курсы, публикуемые Национальным Банком на соответствующие даты расчётов») but no numeric NBK rate appears anywhere in the corpus; ASSUMPTION stated: the Nordwerk actual-settlement rate from the treasury memo is used as the documents' only concrete EUR/USD rate. Bank fee $18,462.47 excluded from the converted amount per the memo.
3. Draft worksheet reclass of TXN-X2-0018 (Выручка → Поступления от финансирования): NOT applied — draft superseded, final silent, original classification stands (quotes in Documents section).

## Computation

**6.1 Операционные расходы** = 18,663,412.09 (0031) + 2,341,668.72 (0047) + 1,043,772.64 (0025) = **22,048,853.45** ≤ 25,000,000.00 → COMPLIANT.
R3: metric is a sum of expenses vs a ceiling and it is under the ceiling; removing any txn only lowers it; no adjustment reversal raises it above 25M (even adding 0038+0044+0086 would give 23,920,693.11 ≤ 25M). No single txn flips → evidence null.

**6.2 Debt/EBITDA**: Debt = 24,880,415.63 (0009). Revenue = 16,284,733.51 + 13,417,908.26 = 29,702,641.77. EBITDA = 29,702,641.77 − 22,048,853.45 + 2,341,668.72 = 9,995,457.04. Ratio = 24,880,415.63 / 9,995,457.04 = **2.4891723841** ≤ 3.00 → COMPLIANT.
R3 counterfactuals (flip requires EBITDA ∈ (0; 8,293,471.88)): without 0018 → EBITDA −6,289,276.47 (negative, ratio not >3.00x); without 0063 → EBITDA −3,422,451.22 (negative); without 0009 → debt 0, ratio 0; without 0031 → EBITDA 28,658,869.13, ratio 0.87; without 0047 → EBITDA unchanged 9,995,457.04 (expense and add-back cancel); without 0025 → EBITDA 11,039,229.68, ratio 2.25. No single txn flips → evidence null. (Cross-check: had the superseded draft reclass of 0018 been applied, Debt = 41,165,149.14, EBITDA = −6,289,276.47 — the draft is void, not applied.)
Alt-reading note: if the two one-offs were excluded from opex, ratio = 1.8594; rejected because Note 7's add-back floor is then inoperative (an add-back of an amount never deducted double-counts, and the sub-floor item's exclusion would have no effect), contradicting the final audit's express mechanics.

**6.3 Related-party payments**: payments to related parties = 812,443.19 (0038, Aktobe Capital Advisers) + 604,277.85 (0086, Ilek Trading House) = 1,416,721.04. Basket: 0038 "Management advisory retainer" is ordinary-course consulting (Консультационные услуги), never reclassified by the final auditors → basket absorbs up to its $500,000.00 cap; 0086 is marketing → no basket. Counted = 1,416,721.04 − 500,000.00 = **916,721.04** > 850,000.00 → BREACH.
R3: with all: 916,721.04 breach; without 0086: 812,443.19 − 500,000 = 312,443.19 compliant (flip); without 0038: 604,277.85 − 0 = 604,277.85 compliant (flip). Both flip; evidence = TXN-X2-0086 — the larger counted contribution (604,277.85 vs 312,443.19) and chronologically the transaction that crossed the limit (running total was compliant until 2025-11-05).

**6.4 Conditional capex limit**: trigger — period ratio 2.4892 > 2.40 (a fortiori at any date from 2025-02-05, when the full drawdown was outstanding against part-year EBITDA) → the $5,050,000.00 limit APPLIES. Capex = 3,120,884.37 (0052) + 1,842,317.44 EUR × 1.0763863065 = 3,120,884.37 + 1,983,045.26 = **5,103,929.63** > 5,050,000.00 → BREACH (excess ≈ $53,929.63).
R3: with both: 5,103,929.63 breach; without 0074: 3,120,884.37 compliant (flip); without 0052: 1,983,045.26 compliant (flip); (also without 0009 the trigger dies — ratio 0 ≤ 2.40 → limit inapplicable — flip). Evidence = TXN-X2-0074: chronologically the qualifying transaction that carried cumulative capex over the limit (through 2025-05-19 capex stood at 3,120,884.37, under the limit).

## Verdicts

| Clause | Metric | Actual (raw) | Threshold | Direction | Status | Evidence txn |
|---|---|---|---|---|---|---|
| 6.1 | Операционные расходы, $ | 22,048,853.45 | 25,000,000.00 | ≤ | COMPLIANT | — |
| 6.2 | Debt/EBITDA, x | 2.4891723841 | 3.00x | ≤ | COMPLIANT | — |
| 6.3 | Related-party payments net of basket, $ | 916,721.04 | 850,000.00 | ≤ | BREACH | TXN-X2-0086 |
| 6.4 | Capex (limit active: ratio 2.4892 > 2.40x), $ | 5,103,929.63 | 5,050,000.00 | ≤ | BREACH | TXN-X2-0074 |
