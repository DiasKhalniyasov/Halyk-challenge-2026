# Independent re-derivation — Scenario F2, ACC-7302, Almaty Retail Group JSC, covenant year 2025

Sources used: /pipeline/data/txt/*.txt (7 files matched by `grep -l "ACC-7302"`) + master_ledger_2025.csv. Nothing else.

## Documents

| File | Type | Verdict | Proving line (verbatim) |
|---|---|---|---|
| 2bef13bc14a1 | Credit agreement, 2024 edition | STALE — does not bind | «НЕДЕЙСТВУЮЩАЯ РЕДАКЦИЯ (2024 г.). Заменена и изложена в новой редакции действующим Договором текущего периода. НЕ ПРИМЕНЯЕТСЯ.» |
| a3b7f9669f96 | Credit agreement, dated 1 Jan 2025, covenant period «с 2025-01-01 по 2025-12-31» | ACTIVE — binds | «Старший обеспеченный заём г. Алматы · от 1 января 2025 года … Ковенантного периода с 2025-01-01 по 2025-12-31» (no supersession banner) |
| 47c6c900dab0 | KYC dossier KYC-ACC-7302-2025, check date 31 Dec 2025 | AUTHORITATIVE for related parties | «Регистрационный номер досье KYC-ACC-7302-2025 … Дата проверки 31 декабря 2025 года» |
| 8ff836b0c258 | Compliance procedure (generic KYC-refresh methodology) | NON-AUTHORITATIVE | «Это методическое руководство для команды комплаенса, и оно не содержит заключений о каком-либо конкретном клиенте». It name-drops «Almaty Retail Group TOO» (different legal form — name-collision decoy) and sub-account «ACC-7302-09»; irrelevant: ledger contains 0 rows with account_id `ACC-7302-…` (grep -c 'ACC-7302-' = 0). |
| cfde3ac78646 | Audit notes to FY2025 financial statements, Kokshe Audit Group LLP, signed 31 Dec 2025 | FINAL — binds | Note 8.1: «Сумма в размере $146,448.46, выплаченная контрагенту Tengri Brand Studio, была отобрана для проверки классификации. Вывод по данной сумме изложен в отчёте о выполнении согласованных процедур № AR-2025-0108» |
| d3372ebab938 | Agreed-upon-procedures report AR-2025-0108 | FINAL — binds | «Приведённые ниже выводы являются окончательной позицией аудитора для целей проверки ковенантов.» and «Настоящий отчёт заменяет любые промежуточные ведомости» |
| e55d3fc5ee14 | Interim classification schedule AR-2025-6658 | DRAFT — establishes nothing | «ПРОЕКТ - ПРОМЕЖУТОЧНАЯ ВЕДОМОСТЬ. Направлена для обсуждения и заменена окончательным отчётом … НЕ ЯВЛЯЕТСЯ ОКОНЧАТЕЛЬНОЙ ПОЗИЦИЕЙ АУДИТОРА.» |

Draft supersession consequence (R1 on audit docs): the draft's item (4.1) proposed reclassifying TXN-F2-0023 ($205,149.63 marketing → rental). The draft's own status section states: «Если поставленный здесь вопрос был впоследствии разрешён в пользу Организации либо были получены дополнительные документы, соответствующий вывод далее не переносится и первоначальная классификация сохраняется.» The FINAL report AR-2025-0108 contains only ONE conclusion (Tengri) and states in §2: «В случаях, когда полученные доказательства не позволили сделать однозначный вывод, первоначальная классификация сохраняется и в настоящем отчёте не приводится.» → TXN-F2-0023 remains Marketing; no rental reclass exists.

## Covenant terms (active agreement a3b7f9669f96, Статья 6)

**6.1 (verbatim):** «Пункт 6.1 Квартальный лимит маркетинговых расходов. Заёмщик, Almaty Retail Group JSC, обязуется не допускать превышения Маркетинговыми расходами в любом отдельном финансовом квартале периода с 2025-01-01 по 2025-12-31 величины $300,000.00. Лимит проверяется по каждому кварталу в отдельности - определяющим является наибольший квартальный итог, - а Маркетинговые расходы квартала включают любые затраты, переквалифицированные аудиторами Заёмщика в состав Маркетинговых расходов для целей соблюдения ковенанта. Отчётным показателем является наибольшая квартальная величина Маркетинговых расходов за период.»
- Metric: MAX quarterly Marketing expense, calendar quarters 2025. Direction: <= . Threshold: $300,000.00 (dollar sum).
- Term resolutions: «Маркетинговые расходы» → ledger rows whose descriptions are genuinely marketing for this retail business; «затраты, переквалифицированные аудиторами» → FINAL AP report AR-2025-0108 item 4.1 only (d3372ebab938).

**6.2 (verbatim):** «Пункт 6.2 Springing Property Rental Cap. Ограничение совокупных арендных платежей Заёмщика (Almaty Retail Group JSC) величиной $900,000.00 за период с 2025-01-01 по 2025-12-31 применяется только при условии, что совокупные расходы на оплату труда за тот же период превышают 30.0% of Revenue. В противном случае ограничение не действует.»
- Metric: total rental payments 2025. Direction: <= . Threshold: $900,000.00 (dollar sum). Applicability condition: payroll expenses > 30.0% × Revenue.
- Term resolutions: «арендные платежи» → ledger (TXN-F2-0069); «расходы на оплату труда» → ledger wage payments (TXN-F2-0027; social-tax remittances are tax payments, not wage costs — excluded); «Revenue» → not defined numerically in any document (agreement Art. 1 defers undefined capitalized terms to IFRS; audit notes Note 3 is policy prose with no figure; grep of all 7 F2 documents finds no revenue amount) → resolved to the ledger's sole IFRS-15-type operating sales receipt, TXN-F2-0059 «Retail merchandise sales settlement 2025», +$7,119,343.69. Assumption stated per instructions: Revenue = ledger operating sales receipts for 2025.

**6.3 (verbatim):** «Пункт 6.3 Максимальные платежи связанным сторонам. Финансовый ковенант. В период с 2025-01-01 по 2025-12-31 Almaty Retail Group JSC не вправе совершать Ограниченные платежи в пользу связанных сторон на совокупную сумму свыше $400,000.00. Платежи в адрес контрагентов, отнесённых к связанным сторонам в досье идентификации клиента, включаются в указанную совокупную сумму независимо от их описания в учёте, а Заёмщик обязан подтвердить соблюдение настоящей статьи в каждом расчёте, представляемом Кредитору.»
- Metric: sum of payments to KYC-designated related parties, 2025. Direction: <= («свыше» = breach iff strictly greater). Threshold: $400,000.00 (dollar sum).
- Term resolutions: «связанные стороны» → Art. 1: «"Связанная сторона" определяется в соответствии с … (IAS) 24 и раскрытиями, содержащимися в комплаенс-досье Заёмщика» → KYC dossier 47c6c900dab0 ownership table + its 30.0% threshold; «Ограниченные платежи … независимо от их описания в учёте» → all outgoing ledger payments to related counterparties regardless of narrative.

FX note: agreement/audit notes say NBK rates apply to FX transactions («применяются курсы, публикуемые Национальным Банком на соответствующие даты расчётов», cfde3ac78646 Note 5) but state no numeric rate. Irrelevant here: the only two EUR rows (TXN-F2-0011 electricity, TXN-F2-0024 franchise tax) qualify for no clause, so no conversion was needed.

## Related parties (KYC 47c6c900dab0)

Threshold (verbatim): «Организации, в которых Группа владеет 30.0% и более голосующих прав, признаются связанными сторонами для целей Договора.»

| Организация | Доля голосующих прав |
|---|---|
| Alatau Holdings LLP | 37.2% |
| Almaty Media Partners LLP | 29.1% |
| Tengri Brand Studio | 11.8% |

R1 table–prose cross-exam: the sentence introducing the table reads «Ниже приведены прямые и косвенные доли участия Группы в организациях-контрагентах по состоянию на дату проверки.» — i.e. the table percentages are ALREADY combined direct+indirect holdings; no other sentence in the dossier modifies their use (no effective-share multiplication, no materiality floor, no exclusions). Beyond that: no modifying prose.

R4 per-counterparty verdicts (effective % as tabled, per R1):
- Alatau Holdings LLP: 37.2% >= 30.0% → RELATED PARTY.
- Almaty Media Partners LLP: 29.1% < 30.0% → NOT related (planted near-miss; strict comparison per KYC prose).
- Tengri Brand Studio: 11.8% < 30.0% → NOT related.

## Ledger selection (59 rows with account_id ACC-7302; 0 sub-account rows exist)

**6.1 Marketing — included:**
- TXN-F2-0023, 2025-02-14 (Q1), Almaty Media Partners LLP, «First-quarter brand marketing campaign», -205,149.63 USD
- TXN-F2-0043, 2025-05-20 (Q2), Astana Outdoor Media LLP, «Second-quarter advertising media buy», -245,468.71 USD
- TXN-F2-0044, 2025-08-11 (Q3), Almaty Media Partners LLP, «Third-quarter marketing campaign», -195,346.07 USD
- TXN-F2-0026, 2025-09-05 (Q3), Tengri Brand Studio, «Brand advisory engagement», -146,448.46 USD — included ONLY via final-audit reclassification (below).
All four description-quarters match their dates. No other row is marketing.

**6.2 Rental — included:** TXN-F2-0069, 2025-04-30, Esentai Property Management LLP, «Retail premises lease payments 2025», -1,046,332.77 USD (coherent landlord for an Almaty retail chain).
Excluded near-misses: TXN-F2-0003 Ashford Realty (interest rebate inflow, not rent); TXN-F2-0033 Glenwood Realty Solutions (electricity); TXN-F2-0010 Hartley Property Solutions (land tax); TXN-F2-0053 Bridgeport Property Ltd (credit facility interest). Draft-only reclass of TXN-F2-0023 to rental rejected (draft binds nothing).

**6.2 Payroll — included:** TXN-F2-0027, 2025-12-18, Almaty Retail Staffing LLP, «Payroll settlement for store and depot staff 2025», -1,908,442.37 USD.
Excluded near-misses: TXN-F2-0017 Ashford Payroll Partners «Social tax remittance» -10,787,265.21 (tax remittance, not wages; amount absurd vs. actual payroll — decoy); TXN-F2-0036 Dunmore Facilities «Social tax remittance» -5,985,112.08 (same); TXN-F2-0024 Pioneer Payroll Bureau (franchise tax, EUR); TXN-F2-0005 Bridgeport Payroll Group (district heating); TXN-F2-0039 Blue Ridge Payroll (insurance inflow); TXN-F2-0037 Ironwood Payroll Works (electricity credit inflow).

**6.2 Revenue — included:** TXN-F2-0059, 2025-10-31, Magnum Cash & Carry JSC, «Retail merchandise sales settlement 2025», +7,119,343.69 USD (only operating-sales inflow; all other inflows are tax reclaims, insurance recoveries, deposit returns, metering corrections — not IFRS 15 revenue).

**6.3 Related-party payments — included:** TXN-F2-0009, 2025-07-02, Alatau Holdings L.L.P., «Intercompany advisory settlement», -295,835.06 USD (spelling variant «L.L.P.» = KYC's «Alatau Holdings LLP»).
Excluded: payments to Almaty Media Partners LLP (TXN-F2-0023 -205,149.63; TXN-F2-0044 -195,346.07) — 29.1% < 30.0%, NOT related; payment to Tengri Brand Studio (TXN-F2-0026) — 11.8%, NOT related.

**Decoy bulk (summarized):** the remaining ~50 rows are utilities/insurance/interest/taxes with incoherent narratives (e.g. TXN-F2-0046 «Interest … August 2026» dated 2025-01-27; TXN-F2-0021 «Auto fleet insurance 2025» -241,344,949.21; foreign-sounding vendors Ashford/Bridgeport/Cedarville/Dunmore/Foxridge/Glenwood/Hartley/Ironwood/Juniper/Kingsley…). None matches any clause-named category. All rows dated within 2025-01-01..2025-12-31, so cut-off excludes nothing.

## Adjustments (final audit only)

AR-2025-0108 (d3372ebab938), item 4.1 (verbatim): «Сумма в размере $146,448.46, выплаченная контрагенту Tengri Brand Studio, первоначально учтённая как Консультационные услуги, переклассифицирована для целей соблюдения ковенантов как Маркетинговые расходы.» → Effect: add TXN-F2-0026 ($146,448.46) to Q3 Marketing for 6.1. This is the ONLY final adjustment. No off-ledger transactions, no set-amounts, no empty-amount rows. Draft AR-2025-6658 adjustment discarded (superseded; original classification retained per final report §2).

## Computation

**6.1** Quarterly Marketing totals:
- Q1 = 205,149.63
- Q2 = 245,468.71
- Q3 = 195,346.07 + 146,448.46 = 341,794.53
- Q4 = 194,944.53
Max quarter = Q3 = **341,794.53** > 300,000.00 → **BREACH**.
R3 counterfactuals: with all: 341,794.53 → breach. Without TXN-F2-0026: Q3 = 195,346.07, max = 245,468.71 → compliant (FLIP). Without TXN-F2-0044: Q3 = 146,448.46, max = 245,468.71 → compliant (also flips). Two single-txn removals flip; evidence set to TXN-F2-0026, the audit-reclassified transaction whose inclusion is the covenant-specific adjustment pushing Q3 over the cap (both counterfactuals shown).

**6.2** Springing condition: payroll 1,908,442.37 vs 30.0% × Revenue = 0.30 × 7,119,343.69 = 2,135,803.107. 1,908,442.37 ≤ 2,135,803.107 (ratio 26.81%) → condition FAILS → cap «не действует» → **COMPLIANT**, even though rental total 1,046,332.77 would exceed the $900,000 cap if it applied.
R3 counterfactuals: with all: compliant. Without TXN-F2-0059 (revenue): Revenue = 0, payroll 1,908,442.37 > 0 → cap applies, rental 1,046,332.77 > 900,000 → BREACH (FLIP). Without TXN-F2-0027 (payroll): 0 > 2,135,803.107 false → still compliant (no flip). Without TXN-F2-0069 (rental): cap still off → compliant (no flip). Unique flipping txn → evidence = TXN-F2-0059.

**6.3** Related-party payments = payments to Alatau Holdings LLP only = **295,835.06** ≤ 400,000.00 → **COMPLIANT**.
R3 counterfactuals: with all: 295,835.06 → compliant. Without TXN-F2-0009: 0 → compliant (no flip). No txn flips → evidence = null.

## Verdicts

| Clause | Metric | Actual | Threshold | Status | Evidence txn |
|---|---|---|---|---|---|
| 6.1 | Max quarterly Marketing 2025 | $341,794.53 (Q3) | <= $300,000.00 | BREACH | TXN-F2-0026 |
| 6.2 | Total rental 2025 (springing cap; condition failed: payroll 26.81% of Revenue ≤ 30.0%) | $1,046,332.77 | <= $900,000.00, inapplicable | COMPLIANT | TXN-F2-0059 |
| 6.3 | Payments to KYC related parties 2025 | $295,835.06 | <= $400,000.00 | COMPLIANT | null |
