# Independent re-derivation — Scenario H3 · Aktobe Rail Logistics JSC · ACC-7503 · CY2025

Sources used: /pipeline/data/txt/*.txt (6 files matched by `grep -l "ACC-7503"`) + /master_ledger_2025.csv. Nothing else.

## Documents

| File | Type | Verdict | Proving line (verbatim) |
|---|---|---|---|
| 3d2f71627be3 | Credit agreement, 2025 edition | **ACTIVE** | «Старший обеспеченный заём г. Алматы · от 1 января 2025 года» … «в течение Ковенантного периода с 2025-01-01 по 2025-12-31» |
| a16e232ee8c7 | Credit agreement, 2024 edition | **STALE** | «НЕДЕЙСТВУЮЩАЯ РЕДАКЦИЯ (2024 г.). Заменена и изложена в новой редакции действующим Договором текущего периода. НЕ ПРИМЕНЯЕТСЯ.» |
| 2e91d97fefe1 | Agreed-upon-procedures audit report AR-2025-0917 | **FINAL, binds** | «Приведённые ниже выводы являются окончательной позицией аудитора для целей проверки ковенантов.» … «Настоящий отчёт заменяет любые промежуточные ведомости» |
| 0e17c7cb10c5 | Interim classification worksheet AR-2025-1456 | **DRAFT, does not bind** | «ПРОЕКТ - ПРОМЕЖУТОЧНАЯ ВЕДОМОСТЬ. … НЕ ЯВЛЯЕТСЯ ОКОНЧАТЕЛЬНОЙ ПОЗИЦИЕЙ АУДИТОРА.» and «соответствующий вывод далее не переносится и первоначальная классификация сохраняется» |
| 44d238ccf3fc | Notes to FS 2025 by auditor | **FINAL** (no amounts of its own) | Note 7.1: «Вывод по данной сумме изложен в отчёте о выполнении согласованных процедур № AR-2025-0917 и в настоящих примечаниях не повторяется.» FX note (Note 5): «применяются курсы, публикуемые Национальным Банком на соответствующие даты расчётов.» |
| bd3405623455 | KYC dossier KYC-ACC-7503-2025 | **ACTIVE** (dated 31.12.2025) | «Регистрационный номер досье KYC-ACC-7503-2025» |

Name-collision files excluded: 1d2e7ee568e8, 28d5ca5bec53, 2ac5b394ab93, 3dda4fcfa080, afa7483e562e mention "Aktobe Rail Logistics JSC" but are internal facilities/admin manuals and building memos with NO account id; matching is by account id, never company name alone. Their KZT lease figure (57 903 400 тенге) is not a ledger transaction, not an audited-statement figure, and is not used.

## Covenant terms (active agreement 3d2f71627be3, Статья 6)

**6.1 (verbatim):** «Заёмщик … обязуется не допускать снижения Коэффициента покрытия постоянных платежей ниже 1.50x за период с 2025-01-01 по 2025-12-31. … Коэффициент покрытия постоянных платежей означает EBITDAR (EBITDA плюс совокупные расходы по аренде), делённую на Постоянные платежи за период, где Постоянные платежи включают Процентные расходы плюс совокупные расходы по аренде, в каждом случае определяемые на основании аудированной отчётности Заёмщика и с учётом любой переклассификации расхода, принятой аудиторами Заёмщика для целей соблюдения ковенантов.»
- Metric: ratio EBITDAR / (Interest + rent). Direction: ≥ 1.50x. Period: 2025 FY.
- Term resolutions:
  - «аудированной отчётности Заёмщика»: the allowed corpus contains NO standalone audited EBITDA/interest/rent figures (44d238ccf3fc has policy prose only; grep for EBITDA across borrower docs hits only the covenant clause itself). Components therefore re-derived from the borrower's primary ledger (genuine rows only) — the only permitted numeric source — with the final-audit reclassification applied.
  - «переклассификации … принятой аудиторами»: FINAL report AR-2025-0917 item 4.1 only ($349,880.63 consulting → interest). The draft's TXN-H3-0040 OpEx→Payroll reclass does not carry (draft self-voids; and payroll is inside EBITDA anyway, so zero effect either way).
  - «совокупные расходы по аренде»: ledger TXN-H3-0019.
  - «Процентные расходы»: ledger TXN-H3-0009 + reclassified TXN-H3-0032.

**6.2 (verbatim):** «Превышение совокупными арендными платежами Заёмщика (Aktobe Rail Logistics JSC) величины $1,000,000.00 за период с 2025-01-01 по 2025-12-31 само по себе не влечёт Случая неисполнения, если страховые премии за тот же период составили не менее $200,000.00. Оба условия проверяются совместно.»
- Metric: dollar sum of rental payments; breach only if rent > $1,000,000 AND insurance premiums < $200,000.
- Term resolutions: rental payments → ledger TXN-H3-0019; insurance premiums → ledger TXN-H3-0045.

**6.3 (verbatim):** «Заёмщик обязуется обеспечить, чтобы совокупный размер Ограниченных платежей, совершённых Aktobe Rail Logistics JSC в пользу любой связанной стороны в период с 2025-01-01 по 2025-12-31, не превышал $400,000.00. Контрагент признаётся связанной стороной, если он идентифицирован в качестве таковой в досье «Знай своего клиента» (KYC) Заёмщика; назначение платежа, указанное в бухгалтерском учёте, для целей настоящего ковенанта значения не имеет.»
- Metric: dollar sum of outflows to KYC-identified related parties. Direction: ≤ $400,000.00.
- Term resolutions: «Ограниченные платежи … в пользу связанной стороны» → outflow ledger rows to KYC related parties; «связанная сторона» → KYC dossier bd3405623455 ownership table + its 30.0% threshold (payment narrative irrelevant per the clause).

## Related parties (KYC bd3405623455)

Threshold (verbatim): «Организации, в которых Группа владеет 30.0% и более голосующих прав, признаются связанными сторонами для целей Договора.»

| Организация | Table share |
|---|---|
| Aktobe Bridge Finance Advisers | 29.2% |
| Aktobe Depot Services LLP | 54.0% |
| Aktobe Terminal Properties LLP | 13.5% |
| Kargaly Holdings LLP | 41.6% |

**R1 table–prose cross-exam:** YES, modifying prose exists — «Доля в Aktobe Depot Services LLP удерживается косвенно через Aktobe Regional Investment Holding LLP; Группе принадлежит 26.5% голосующих прав в Aktobe Regional Investment Holding LLP. Для целей настоящего раздела учитывается эффективная доля Группы.» → the 54.0% table value must be replaced by the effective indirect share 26.5% × 54.0%. No other modifying prose for the remaining rows.

**R4 per-counterparty verdicts:**
- Aktobe Bridge Finance Advisers: 29.2% < 30.0% → NOT related (planted near-miss).
- Aktobe Depot Services LLP: effective share 0.265 × 54.0% = 14.31% < 30.0% → NOT related.
- Aktobe Terminal Properties LLP: 13.5% < 30.0% → NOT related.
- Kargaly Holdings LLP: 41.6% ≥ 30.0% → **RELATED** (only related party).

## Ledger selection (58 rows for ACC-7503; no ACC-7503-* sub-account rows exist in the CSV)

**Included (genuine — counterparty and narrative coherent with an Aktobe rail-logistics business, dated inside 2025):**
| txn | date | counterparty | description | amount USD |
|---|---|---|---|---|
| TXN-H3-0026 | 2025-09-24 | KTZ Freight JSC | Freight haulage sales settlement 2025 | +7,806,442.18 |
| TXN-H3-0040 | 2025-06-12 | Aktobe Depot Services LLP | Depot servicing and operating costs | −4,901,335.72 |
| TXN-H3-0019 | 2025-04-01 | Aktobe Terminal Properties LLP | Terminal warehouse lease payments 2025 | −1,203,558.41 |
| TXN-H3-0045 | 2025-02-13 | Kazakhinstrakh Terminal Cover JSC | Insurance premiums on terminal property 2025 | −236,904.18 |
| TXN-H3-0015 | 2025-08-15 | Kargaly Holdings L.L.P. | Intercompany advisory settlement | −271,455.29 |
| TXN-H3-0009 | 2025-07-20 | Halyk Bank of Kazakhstan JSC | Loan interest payment 2025 | −1,352,006.94 |
| TXN-H3-0032 | 2025-05-09 | Aktobe Bridge Finance Advisers | Advisory engagement on bridge financing | −349,880.63 |

**Excluded near-misses (one-line reasons):**
- TXN-H3-0022 (−472,992.63 heating): narrative period "H1 2026" outside covenant year; generic vendor Ashford Maintenance → decoy.
- TXN-H3-0033 (−415,544.88 excise tax): generic foreign vendor "Bridgeport Consulting Group"; taxes are outside EBITDA anyway → decoy.
- TXN-H3-0028 (−299,139.87 marketing): generic vendor "Dunmore Facilities Associates" → decoy.
- TXN-H3-0002 (−301,068.82 EUR profit tax): generic "Ironclad Security Services" paying tax — incoherent; tax outside EBITDA → decoy.
- TXN-H3-0025 (−235,363.75 payroll to "Kingsley Water Works Solutions"): water-works company running lab payroll — incoherent → decoy.
- TXN-H3-0031 (−730,258.14 "Payroll accrual funding" to "Ashford Realty Ltd"): realty firm funding payroll — incoherent → decoy.

**Decoy bulk (remaining 45 rows, all excluded):** generic foreign-sounding vendors (Hartley, Granger, Ashford, Cedarville, Dunmore, Eastgate, Bridgeport, Glenwood, Juniper, Ironwood, Foxridge, Trident, Sterling, Kingsley, Ironclad) with absurd magnitudes (e.g. TXN-H3-0011 electricity −$162.69M; TXN-H3-0047 marketing credit note +$281.07M; TXN-H3-0050 payroll rebate +€152.25M) and/or narrative months/years (2024, 2026) mismatching a 2025 covenant ledger. None matches any clause-named category for this business. All EUR rows are in this decoy bulk → no NBK FX conversion was ever needed (FX note quoted above from 44d238ccf3fc Note 5 would supply the rate if it had been).

## Adjustments (final audit AR-2025-0917 only)

Item 4.1 (verbatim): «Сумма в размере $349,880.63, выплаченная контрагенту Aktobe Bridge Finance Advisers, первоначально учтённая как Консультационные услуги, переклассифицирована для целей соблюдения ковенантов как Процентные расходы.» → Effect: TXN-H3-0032 moves out of operating expenses (raising EBITDA) and into Процентные расходы (raising Fixed Charges).

Draft AR-2025-1456 item 4.1 (TXN-H3-0040 OpEx → Payroll): NOT applied — draft states «соответствующий вывод далее не переносится и первоначальная классификация сохраняется», and the final report does not repeat it. (Immaterial anyway: payroll and opex are both inside EBITDA.)

No off-ledger transactions and no set-amounts appear in the final report. No empty-amount ledger rows exist for ACC-7503.

## Computation

**6.1** — EBITDA = 7,806,442.18 − 4,901,335.72 (depot opex) − 1,203,558.41 (rent) − 236,904.18 (insurance) − 271,455.29 (Kargaly advisory) = **1,193,188.58** (TXN-H3-0032 excluded from opex per audit reclass; interest and tax excluded by definition).
- EBITDAR = 1,193,188.58 + 1,203,558.41 = **2,396,746.99**
- Процентные расходы = 1,352,006.94 (TXN-H3-0009) + 349,880.63 (reclassed TXN-H3-0032) = 1,701,887.57
- Постоянные платежи = 1,701,887.57 + 1,203,558.41 = **2,905,445.98**
- FCCR = 2,396,746.99 / 2,905,445.98 = **0.8249153509** → 0.82 < 1.50 → **BREACH**.
- R3 counterfactuals: with all → 0.8249 breach; without TXN-H3-0040 → 2.5119 COMPLIANT (**flip**); without TXN-H3-0009 → 1.5429 COMPLIANT (flip); reverting the TXN-H3-0032 reclass → 0.8009 breach (no flip); without TXN-H3-0026 → −1.86 breach; without TXN-H3-0019 → 0.7011 breach; without TXN-H3-0045 → 0.9065 breach; without TXN-H3-0015 → 0.9183 breach. Two single-txn flips exist; evidence = TXN-H3-0040 (largest amount, largest verdict swing: 0.8249 breach → 2.5119 compliant).

**6.2** — Rental payments 2025 = TXN-H3-0019 = **1,203,558.41** > 1,000,000.00 (condition 1 met). Insurance premiums 2025 = TXN-H3-0045 = 236,904.18 ≥ 200,000.00 → proviso satisfied → no Event of Default → **COMPLIANT**.
- R3: with all → compliant; without TXN-H3-0045 → rent 1,203,558.41 > 1M and insurance 0 < 200,000 → BREACH (**flip**); without TXN-H3-0019 → rent 0 ≤ 1M → compliant (no flip). Evidence = TXN-H3-0045.

**6.3** — Related-party outflows 2025 = TXN-H3-0015 to Kargaly Holdings L.L.P. (= KYC "Kargaly Holdings LLP", 41.6%) = **271,455.29** ≤ 400,000.00 → **COMPLIANT**. Payments to Bridge Finance (29.2%), Depot Services (eff. 14.31%), Terminal Properties (13.5%) are NOT restricted payments — below the 30.0% KYC threshold.
- R3: with all → 271,455.29 compliant; without TXN-H3-0015 → 0.00 compliant (no flip). No single txn flips the verdict → evidence = null.

## Verdicts

| Clause | Metric | Threshold | Actual (raw) | Rounded | Status | Evidence txn |
|---|---|---|---|---|---|---|
| 6.1 | FCCR = EBITDAR / (Interest + rent) | ≥ 1.50x | 0.8249153509 | 0.82 | **BREACH** | TXN-H3-0040 |
| 6.2 | Rental payments (w/ insurance proviso) | rent > $1M excused if insurance ≥ $200k | 1,203,558.41 | 1,203,558.41 | **COMPLIANT** | TXN-H3-0045 |
| 6.3 | Restricted payments to related parties | ≤ $400,000.00 | 271,455.29 | 271,455.29 | **COMPLIANT** | null |
