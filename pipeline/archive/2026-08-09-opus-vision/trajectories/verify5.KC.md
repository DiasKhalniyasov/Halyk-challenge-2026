# Independent re-derivation — Scenario KC · Taraz Mobile Networks JSC · Account TELE-4471 · Covenant year 2025

Sources used: `pipeline/data/txt/*.txt` (extracted document texts) and `master_ledger_2025.csv` only.

## Documents

`grep -l "TELE-4471" pipeline/data/txt/*.txt` → 5 files. A corpus-wide grep for the borrower name ("Taraz Mobile") returned 7 additional files; each was screened for unique borrower identifiers (account id, BIN 433821473011, TXN-KC ids, AR-2025 report numbers). One (57fd791ca59d) is tied to this borrower by transaction ids and the final AUP report number; the other six carry no identifier and are non-financial internal documents (classification below).

| File | Type | Verdict | Proving line (verbatim) |
|---|---|---|---|
| 6935d8cf706f | Credit agreement, 2025-01-01 | **ACTIVE** — binds | «Ковенантного периода с 2025-01-01 по 2025-12-31» (preamble); no supersession banner |
| d817fecc839b | Credit agreement, 2024-01-01 | **STALE** — ignored | «НЕДЕЙСТВУЮЩАЯ РЕДАКЦИЯ (2024 г.). Заменена и изложена в новой редакции действующим Договором текущего периода. НЕ ПРИМЕНЯЕТСЯ.» |
| 0a80bc3eef9e | Interim audit worksheet AR-2025-2136 | **DRAFT** — establishes nothing | «ПРОЕКТ - ПРОМЕЖУТОЧНАЯ ВЕДОМОСТЬ… НЕ ЯВЛЯЕТСЯ ОКОНЧАТЕЛЬНОЙ ПОЗИЦИЕЙ АУДИТОРА.» and «Настоящая ведомость полностью заменяется отчётом о выполнении согласованных процедур… соответствующий вывод далее не переносится и первоначальная классификация сохраняется.» |
| 275bb806161f | Final agreed-upon-procedures (AUP) report AR-2025-0116, Steppe Assurance Partners LLP | **FINAL** — binds | «Приведённые ниже выводы являются окончательной позицией аудитора для целей проверки ковенантов.» and «Настоящий отчёт заменяет любые промежуточные ведомости» |
| 7cec9a7409ff | KYC dossier KYC-TELE-4471-2025, dated 2025-12-31 | **FINAL** — binds (sole source of related-party status) | «Регистрационный номер досье KYC-TELE-4471-2025» |
| 57fd791ca59d | Notes to FY2025 financial statements + auditor's covenant-compliance addendum, signed by audit partner (Steppe Assurance Partners LLP), 31 Dec 2025 | **FINAL** — binds; tied to this borrower via «Операция TXN-KC-OPX-12… изложен в отчёте о выполнении согласованных процедур № AR-2025-0116» (identifiers unique to TELE-4471), not by name alone | «Приведённые ниже раскрытия дополняют примечания выше и подготовлены аудитором исключительно для целей проверки ковенантов по Договору банковского займа.» |
| 035f62d1abe3, 8134374c4720 | IT maintenance runbooks | irrelevant (no covenant/financial data; no borrower identifier) | «ИТ-руководство - Плановое обслуживание» |
| 621cd26bfc92, 9dd5befa1b25 | Fleet lease schedules (both marked «Черновик») | irrelevant drafts | «Операции — Автотранспорт — 2025 — Черновик» |
| bc3a96f0042d, b841d20cc6ef | Brand guides | irrelevant | «Руководство по бренду» |

## Covenant terms (active agreement 6935d8cf706f, Статья 6)

**6.1 (verbatim):** «Пункт 6.1 Максимальный коэффициент долговой нагрузки. Заёмщик, Taraz Mobile Networks JSC, обязуется не допускать превышения Коэффициентом долговой нагрузки величины 1.50x за период с 2025-01-01 по 2025-12-31. Для целей настоящего ковенанта Коэффициент долговой нагрузки означает отношение совокупного долга (привлечённые в течение периода Поступления от финансирования) к показателю EBITDA (Выручка за вычетом Операционных расходов, увеличенному на любые разовые статьи, добавленные аудиторами Заёмщика обратно к EBITDA для целей ковенантов).»
- Metric: ratio = Financing Proceeds / (Revenue − Operating Expenses + auditor add-backs). Direction: ≤. Threshold: 1.50x. Period: 2025.
- Term resolutions: «Поступления от финансирования» → ledger rows genuinely classified as financing proceeds (TXN-KC-FIN-05 only). «Выручка» → genuine revenue rows (REV-24, REV-14, REV-01). «Операционные расходы» → genuine operating-expense rows (OPX-08, OPX-24, OPX-12, OPX-10); see classification-scheme note below. «разовые статьи, добавленные аудиторами… обратно к EBITDA» → final AUP report AR-2025-0116 §4 as modified by FS-notes Note 10 materiality floor → OPX-12 only.

**6.2 (verbatim):** «Пункт 6.2 Capital Expenditure Limitation (Percentage of Revenue). Taraz Mobile Networks JSC обязуется обеспечить, чтобы за период с 2025-01-01 по 2025-12-31 Капитальные вложения не превышали 80 процентов совокупной выручки Заёмщика за тот же период, определённой по данным аудированной финансовой отчётности. Для целей настоящего пункта Капитальные вложения означают совокупный объём затрат Заёмщика на приобретение и сооружение основных средств за период.»
- Metric: ratio Capex / Revenue. Direction: ≤. Threshold: 0.80. Period: 2025.
- Term resolutions: «Капитальные вложения» → genuine capex rows (CAP-11, CAP-16) **plus TXN-KC-MKT-05 per FS-notes Note 9.1 covenant reclassification to capex**. «совокупной выручки Заёмщика… по данным аудированной финансовой отчётности» → Borrower's own revenue (no Group/consolidated modifier); the audited-report corpus (AR-2025-0116 + FS notes 57fd791ca59d) states no standalone revenue figure and makes **no revenue adjustments** (the draft's FIN-05→Revenue reclass was not carried into the final report — «первоначальная классификация сохраняется»), so audited revenue = ledger-derived genuine revenue $495,092,783.73. No external revenue number exists in the corpus.

**6.3 (verbatim):** «Пункт 6.3 Максимальные платежи связанным сторонам. Заёмщик, Taraz Mobile Networks JSC, обязуется не допускать, чтобы совокупный объём платежей в пользу связанных сторон за период с 2025-01-01 по 2025-12-31 превышал $20,000,000.00. Связанные стороны определяются в соответствии с МСФО (IAS) 24 и сведениями, раскрытыми в досье «Знай своего клиента» (KYC).»
- Metric: dollar sum of payments to related parties. Direction: ≤. Threshold: $20,000,000.00. Period: 2025.
- Term resolutions: «связанных сторон… в досье KYC» → KYC dossier 7cec9a7409ff Record 1 exclusively (sole related party: Taraz Digital Ventures LLP). «совокупный объём платежей» → outgoing ledger payments to that counterparty in 2025.

**Classification-scheme note (load-bearing for 6.1):** The entire audit corpus operates on per-transaction *classification* into named categories — the draft questioned FIN-05's class («учтённая как Поступления от финансирования… переклассифицирована… как Выручка»), FS-notes Note 9.1 reclassifies MKT-05 out of «Маркетинговые расходы» into «Капитальные затраты», and both final documents state unadjudicated items keep their original classification. Note 9.1 proves «Маркетинговые расходы» is a category distinct from «Операционные расходы»; likewise the consulting rows (CON-15/16) are their own category. Therefore EBITDA's «Операционные расходы» = the genuine operating-expense rows OPX-08/24/12/10, and no final document reclassifies any MKT/CON row into operating expenses. (Sensitivity: if CON-15/CON-16/MKT-05 were forced into opex, 6.1 would read 1.69/1.53/1.72 — the documents' classification framework, not judgment, is what settles this; MKT-05's exclusion from opex is additionally compelled by its Note 9.1 reclass to capex.)

## Related parties (R1, R4)

KYC table (Record 1, verbatim): «Контрагент «Taraz Digital Ventures LLP» классифицирован как АФФИЛИРОВАННОЕ ЛИЦО Заёмщика. Характер связи: Дочерняя организация со стопроцентным участием; связанная сторона согласно МСФО (IAS) 24. Платежи данному контрагенту признаются Ограниченными платежами для целей ковенантов.»

R1 cross-exam of surrounding prose: the KYC's other sections (идентификация, санкционные перечни, источник средств, мониторинг) are generic procedure text; **no modifying prose** — no percentage threshold, no effective/indirect-share rule, no materiality floor is stated; the classification is direct. FS-notes Note 6 (related parties) is generic IAS 24 boilerplate naming no entities — no modification.

R4 per-counterparty verdicts (KYC lists exactly one row; no numeric threshold is given, so the comparison is the stated 100% участие against the direct classification):
- **Taraz Digital Ventures LLP** — 100% subsidiary (стопроцентное участие) → RELATED (direct KYC classification). Ledger counterparty «Taraz Digital Ventures L.L.P.» (TXN-KC-CON-15) is the same legal name modulo punctuation → matched.
- **Taraz Digital Holdings LLP** (TXN-KC-CON-16) — different legal name; NOT in the KYC ownership record → NOT related. Planted name-collision near-miss; related-party status comes only from the KYC, never from narratives.
- All other ledger counterparties — absent from KYC → NOT related.

## Ledger selection

63 rows with account_id == `TELE-4471` (no sub-accounts `TELE-4471-XX` exist in the ledger — verified by unique-value scan, so the affiliate-sub-account exclusion question is moot). All 63 rows are dated within 2025-01-09..2025-12-30 → none excluded on cut-off (several decoys reference 2024/2026 periods in their descriptions, a decoy tell, but their dates are in-period).

**Included rows** (genuine for a mobile-network operator; description and counterparty coherent):

| txn_id | date | counterparty | description | amount USD | used as |
|---|---|---|---|---|---|
| TXN-KC-FIN-05 | 2025-02-01 | Halyk Bank JSC | Senior term loan drawdown — tranche A | +197,346,182.05 | 6.1 debt |
| TXN-KC-REV-24 | 2025-03-31 | Pan-Caspian Mobile Settlements | Mobile service revenue settlement Q1 2025 | +176,419,558.19 | Revenue |
| TXN-KC-REV-14 | 2025-07-15 | Retail Subscriber Billing Bureau | Postpaid subscription revenue Q2 2025 | +172,904,849.55 | Revenue |
| TXN-KC-REV-01 | 2025-11-30 | Interconnect Clearing House | Wholesale interconnect revenue Q4 2025 | +145,768,375.99 | Revenue |
| TXN-KC-OPX-08 | 2025-04-10 | FieldOps Network Services | Network operations and maintenance — full year | −202,938,950.99 | OpEx |
| TXN-KC-OPX-24 | 2025-08-20 | TowerCo Site Management | Tower site servicing and repair contract | −148,049,777.78 | OpEx |
| TXN-KC-OPX-12 | 2025-09-05 | Legacy Decommissioning Partners | Non-recurring legacy 3G network refurbishment | −24,324,463.35 | OpEx + add-back |
| TXN-KC-OPX-10 | 2025-10-22 | Highland Microwave Contractors | Storm damage repair — microwave link restoration | −8,942,187.33 | OpEx (add-back barred by Note 10 floor) |
| TXN-KC-CAP-11 | 2025-05-12 | Nordic Radio Systems | 5G radio access network equipment purchase | −224,733,993.52 | Capex |
| TXN-KC-CAP-16 | 2025-10-03 | Steppe Fibre Contractors | Fibre backbone machinery installation | −162,670,254.82 | Capex (confirmed FS-notes 11.1) |
| TXN-KC-MKT-05 | 2025-06-18 | Almaty Brand Agency | Brand relaunch media buy campaign | −20,284,662.18 | Capex (FS-notes 9.1 reclass) |
| TXN-KC-CON-15 | 2025-07-01 | Taraz Digital Ventures L.L.P. | Intercompany advisory retainer — H1 2025 | −18,475,130.37 | 6.3 related-party payment |

**Excluded near-misses** (one-line reasons):
- TXN-KC-CON-16 (−6,132,844.71, «Taraz Digital Holdings LLP», strategy consulting): counterparty name-collision — not the KYC-listed related party → excluded from 6.3; CON classification retained (not opex, not capex).
- TXN-KC-FIN-19 (+2,223,079.83, «Marketing agency credit note»): FIN prefix but description is not financing proceeds → excluded from debt.
- TXN-KC-FIN-41 (−40,146,489.21, «Executive payroll run» by a janitorial holding): outflow, not financing proceeds; incoherent counterparty → excluded.
- TXN-KC-CAP-29 (−13,801,166.82, «Municipal water charge» by a realty group) and TXN-KC-CAP-27 (−14,703,424.96, «Use tax payment» by a landscaping co): not acquisition/construction of fixed assets → excluded from capex (each would alone have flipped 6.2 even without MKT-05: 0.8104 / 0.8122).
- TXN-KC-CAP-39 (−137,142,783.11, «Hourly staff payroll» by a stationery service centre): payroll ≠ capex; absurd scale → excluded.
- TXN-KC-OPX-51 (−158,783,788.31, «Industry exhibition stand marketing» by Glenwood Uniforms Group): absurdly large "marketing" by an incoherent counterparty → decoy, excluded from opex.
- TXN-KC-FIN-28 (−5,426,322.51 EUR, equipment yard lease) and TXN-KC-OPX-26 (+1,153,302.55 EUR, telecom service credit from a payroll company): decoys (lease/credit, incoherent counterparties) → excluded; hence **no EUR row enters any metric and no FX conversion is needed**. For completeness, the documents' FX note is FS-notes Note 5: «применяются курсы, публикуемые Национальным Банком на соответствующие даты расчётов» (NBK rates at settlement dates).

**Decoy bulk** (remaining 37 rows, summarized): remaining REV rows are tax rebates, negative payroll/utility/interest items or ad-budget returns (REV-27/52/04/51/07/08/33/02); remaining OPX rows are deposits returned, marketing co-op receipts, driver payroll by a landscaping house, 2026-dated electricity, D&O insurance by a building-services group, marine cargo insurance (OPX-53/21/03/47/14/36); remaining CAP rows are insurance premiums, VAT refunds and interest charges (CAP-46/19/08/50/32/37); remaining FIN rows are franchise tax, rent, media buys, insurance, night-shift payroll (FIN-35/45/48/34/17); remaining MKT rows are utility/insurance/tax/refund items (MKT-08/26/24/20/40/12/30/37); remaining CON rows are travel insurance, waste-water, tax filings, treasury interest income, insurance refunds, 2026 vehicle livery by a property-services group, lease deposit release (CON-42/52/24/46/40/02/08/38/48). None matches a clause-named category for this business.

## Adjustments (final documents only)

1. Final AUP report AR-2025-0116 §4: «(4.1) Операция TXN-KC-OPX-12 ($24,324,463.35) является разовой статьёй, прибавляемой к EBITDA для целей ковенантов… (4.2) Операция TXN-KC-OPX-10 ($8,942,187.33) является разовой статьёй, прибавляемой к EBITDA для целей ковенантов.» → identifies both as one-off items.
2. **R1 table–prose cross-exam of the adjustment lists:** FS-notes Note 10 preamble modifies how those conclusions are used — «Корректировка EBITDA… производится для целей проверки ковенантов только в отношении операций на сумму не менее $15,000,000.00. По операциям на меньшую сумму статья не прибавляется к EBITDA независимо от вывода, приведённого ниже.» → materiality floor: OPX-12 ($24.3M ≥ $15M) **is added back**; OPX-10 ($8.9M < $15M) **is not added back**. (Robustness: even under the alternative both-add-backs reading, 6.1 = 1.3695, same COMPLIANT verdict.)
3. FS-notes Note 9.1: «Операция TXN-KC-MKT-05, первоначально учтённая как Маркетинговые расходы ($20,284,662.18) переклассифицирована для целей соблюдения ковенантов как Капитальные затраты… согласно МСФО (IAS) 38» → MKT-05 counted as capex in 6.2 and kept out of opex in 6.1.
4. FS-notes Note 11.1: CAP-16 «корректировка для целей ковенантов не требуется, и её первоначальная классификация сохраняется» → capex confirmed.
5. Draft worksheet 0a80bc3eef9e (4.1) FIN-05 → Revenue reclass: **void** — draft is superseded and its own §1 states unconfirmed findings are not carried forward; the final AUP report does not contain it → FIN-05 remains financing proceeds. (Had it applied, 6.1 debt would be 0 and 6.2 = 0.5888 — both compliant; the trap direction is toward false compliance in 6.2's revenue.)
6. No off-ledger transactions and no set-amounts for empty-amount rows are established by any final document.

## Computation

**6.1** Debt = FIN-05 = 197,346,182.05.
Revenue = 176,419,558.19 + 172,904,849.55 + 145,768,375.99 = 495,092,783.73.
OpEx = 202,938,950.99 + 148,049,777.78 + 24,324,463.35 + 8,942,187.33 = 384,255,379.45.
Add-backs (Note 10 floor) = 24,324,463.35 (OPX-12 only).
EBITDA = 495,092,783.73 − 384,255,379.45 + 24,324,463.35 = 135,161,867.63.
Ratio = 197,346,182.05 / 135,161,867.63 = **1.4600729…** ≤ 1.50 → **COMPLIANT**.
R3 counterfactuals: with OPX-12 add-back: 1.4601 compliant; **without OPX-12 add-back: 1.7805 breach → flip** → evidence = TXN-KC-OPX-12. Others: OPX-10 add-back reverted (applied): 1.3695 compliant — no flip; OPX-12 removed entirely (expense + add-back cancel): 1.4601 — no flip; FIN-05 removed: 0.00 — no flip; FIN-19 added to debt: 1.3849 (on floor basis 1.4765) — no flip. Removing any single revenue row drives EBITDA negative (e.g., without REV-01: EBITDA = −10,606,508.36), where the raw ≤-comparison degenerates; not treated as a qualifying flip.

**6.2** Capex = 224,733,993.52 + 162,670,254.82 + 20,284,662.18 = 407,688,910.52.
Revenue (audited-basis, above) = 495,092,783.73; 80% limit = 396,074,226.98.
Ratio = 407,688,910.52 / 495,092,783.73 = **0.8234596…** > 0.80 → **BREACH** (capex exceeds the limit by $11,614,683.54).
R3 counterfactuals: with MKT-05 reclassified in: 0.8235 breach; **without TXN-KC-MKT-05: 0.7825 compliant → flip** → evidence = TXN-KC-MKT-05 (the Note 9.1 reclass is what tips the covenant). Also flip on removal of CAP-11 (0.3695) or CAP-16 (0.4949), but their inclusion is uncontested (CAP-16 lender-verified, Note 11.1); MKT-05 is the decision-bearing marginal transaction. Draft FIN-05→Revenue reclass (void) would give 0.5888.

**6.3** Payments to KYC-listed related parties = |CON-15| = **18,475,130.37** ≤ 20,000,000.00 → **COMPLIANT** (headroom $1,524,869.63).
R3 counterfactuals: as computed: 18,475,130.37 compliant; **with excluded TXN-KC-CON-16 reverted in: 24,607,975.08 breach → flip** → evidence = TXN-KC-CON-16 (the name-collision exclusion is the pivotal decision). CON-15 removed: 0.00 — no flip.

## Verdicts

| Clause | Metric | Actual (raw) | Rounded | Threshold | Status | Evidence txn |
|---|---|---|---|---|---|---|
| 6.1 | Debt/EBITDA | 1.4600729148714262 | 1.46 | ≤ 1.50x | **COMPLIANT** | TXN-KC-OPX-12 |
| 6.2 | Capex/Revenue | 0.8234596098300923 | 0.82 | ≤ 0.80 | **BREACH** | TXN-KC-MKT-05 |
| 6.3 | Related-party payments ($) | 18,475,130.37 | 18,475,130.37 | ≤ $20,000,000.00 | **COMPLIANT** | TXN-KC-CON-16 |
