# Trajectory — P5 / ACC-7805 / Ekibastuz Power Services JSC / covenant year 2025

Auditor: Fable 5 (independent re-derivation, primary sources only: pipeline/data/txt/*.txt + master_ledger_2025.csv)

## Documents

grep -l "ACC-7805" data/txt/*.txt → 4 files. Plus one corpus-wide find (R2, clause 6.1 external term).

| File | Type | Verdict | Proof (verbatim) |
|---|---|---|---|
| 1d262694c308 | Credit agreement, 2025 edition | **ACTIVE** | «заключён 1 января 2025 года … Ковенантного периода с 2025-01-01 по 2025-12-31» — no supersession banner |
| c10ebf055fa5 | Credit agreement, 2024 edition | **STALE** | Line 1: «НЕДЕЙСТВУЮЩАЯ РЕДАКЦИЯ (2024 г.). Заменена и изложена в новой редакции действующим Договором текущего периода. НЕ ПРИМЕНЯЕТСЯ.» |
| 89af6ae7964f | KYC dossier KYC-ACC-7805-2025 | binding for related-party status | «Регистрационный номер досье KYC-ACC-7805-2025 … Дата проверки 31 декабря 2025 года» |
| ea8d8bac3e62 | Audit notes, Zhetysu Audit & Advisory LLP, FY2025 | **FINAL** (signed, dated, no draft marker) | «За аудитора и от его имени … Бекзат Аманжолов, Руководитель аудиторской группы · Statutory Auditors 31 декабря 2025 года». Note: signer name collides with borrower CFO's name — a planted collision; document identity is by case number «АУДИТОРСКОЕ ДЕЛО №ACC-7805/2025». |
| a5cc1400b640 | Consolidated FS of Sarybel Energy Holding JSC FY2025 (found via corpus grep for «консолидированн», not via ACC-7805) | binding as ultimate parent's consolidated statements for 6.1 | «Sarybel Energy Holding JSC and its subsidiaries (the 'Group')»; Note 6: «The Group's thermal generation and network services segment is conducted through Ekibastuz Power Services JSC, which operates and maintains generating plant and associated switchyards in the Pavlodar region» |

Name-collision hygiene: many other txt files mention "Ekibastuz Power Services" (HR memos, ops manuals, decoy sibling entities "Ekibastuz Power Services AG/TOO/LLP"). None carries ACC-7805; none is a financial/legal document binding the covenant computation. Ignored.

## Covenant terms (active agreement 1d262694c308, Article 6)

**6.1 (verbatim):** «Пункт 6.1 Максимальное отношение капитальных затрат Группы к EBITDA Заёмщика. На протяжении периода с 2025-01-01 по 2025-12-31 Ekibastuz Power Services JSC обеспечивает, чтобы отношение совокупных капитальных затрат Группы к EBITDA Заёмщика не превышало 9.00x. Капитальные затраты Группы определяются по консолидированной отчётности конечной материнской компании Группы и включают затраты всех участников Группы; EBITDA Заёмщика рассчитывается по его собственной отчётности как Выручка за вычетом Операционных расходов.»
- Metric: Group capex / Borrower EBITDA. Direction: ≤. Threshold: 9.00x. Period: 2025 calendar year.
- Term resolutions:
  - «капитальные затраты Группы … по консолидированной отчётности конечной материнской компании» → doc a5cc1400b640 (Sarybel Energy Holding JSC consolidated FS). Borrower-ledger capex is NOT a substitute. No line item "capex"; Note 7 PP&E roll-forward with prose «There were no disposals of property, plant and equipment during the year» licenses: additions = NBV_end − NBV_begin + depreciation = 154,050,122.81 − 148,028,989.69 + 15,826,229.43 = **$21,847,362.55** (external_value_used).
  - «EBITDA Заёмщика … по его собственной отчётности как Выручка за вычетом Операционных расходов» → borrower ledger (ACC-7805 rows), Revenue and operating-expense categories as below; final audit (ea8d8bac3e62) made zero reclassifications.

**6.2 (verbatim):** «Пункт 6.2 Минимальная выручка по категории. Для целей настоящей статьи под поступлениями по статье «Выручка» понимаются суммы, отнесённые к данной статье в аудированной финансовой отчётности Заёмщика с учётом переквалификаций, произведённых аудиторами Заёмщика для целей соблюдения ковенантов. Ekibastuz Power Services JSC обязуется поддерживать совокупный объём таких поступлений за период с 2025-01-01 по 2025-12-31 на уровне не менее $7,500,000.00.»
- Metric: sum of Revenue-category receipts. Direction: ≥. Threshold: $7,500,000.00. Period: 2025.
- Term resolutions: «аудированной финансовой отчётности … с учётом переквалификаций» → final audit ea8d8bac3e62: «Переклассификаций за ковенантный период не требовалось.» → Revenue = genuine revenue rows in ledger, no adjustments.

**6.3 (verbatim):** «Пункт 6.3 Максимальные платежи связанным сторонам. За период с 2025-01-01 по 2025-12-31 совокупные платежи Заёмщика (Ekibastuz Power Services JSC) в адрес аффилированных и связанных сторон не должны превышать $260,000.00. Принадлежность контрагента к связанным сторонам устанавливается с учётом раскрытий в комплаенс-досье Заёмщика.»
- Metric: sum of outflows to related parties. Direction: ≤. Threshold: $260,000.00. Period: 2025.
- Term resolutions: «комплаенс-досье Заёмщика» → KYC dossier 89af6ae7964f ownership table + its 35.0% threshold.

## Related parties (KYC 89af6ae7964f)

Threshold quote (verbatim): «Организации, в которых Группа владеет 35.0% и более голосующих прав, признаются связанными сторонами для целей Договора.»

Table:
| Организация | Доля голосующих прав |
|---|---|
| Pavlodar Plant Services LLP | 33.8% |
| Sarybel Capital LLP | 41.2% |
| Ural Turbine Works LLP | 9.4% |

R1 table–prose cross-exam: the intro sentence «Ниже приведены прямые и косвенные доли участия Группы в организациях-контрагентах по состоянию на дату проверки» states the table values are ALREADY combined direct+indirect shares — no multiplication/effective-share computation applies. No materiality floor, no exclusions elsewhere in the dossier. Other than these two sentences: no modifying prose.

R4 per-counterparty verdicts (effective % = table % as-is per R1):
- Pavlodar Plant Services LLP: 33.8% < 35.0% → **not related** (planted near-miss).
- Sarybel Capital LLP: 41.2% ≥ 35.0% → **related**.
- Ural Turbine Works LLP: 9.4% < 35.0% → **not related**.

## Ledger selection (54 rows for account_id == ACC-7805; no sub-account ACC-7805-NN rows exist)

Business reality anchor (consolidated FS Note 6): borrower operates/maintains generating plant and switchyards in the **Pavlodar region** under service concessions.

INCLUDED rows:
- **TXN-P5-0013** 2025-08-19, KEGOC Grid Operations JSC, «Generating capacity availability sales settlement 2025», **+8,214,663.28 USD** → Revenue (capacity sales to the grid operator — exactly the borrower's business).
- **TXN-P5-0031** 2025-05-27, Pavlodar Plant Services LLP, «Turbine hall servicing and operating costs 2025», **−5,902,447.13 USD** → Operating expense (turbine-hall servicing, Pavlodar — coherent). Counterparty at 33.8% is NOT related (6.3 excluded), but the expense is genuine opex for 6.1.
- **TXN-P5-0004** 2025-10-02, Sarybel Capital LLP, «Management advisory retainer», **−273,418.66 USD** → Operating expense (G&A-nature advisory) AND related-party payment (41.2% ≥ 35.0%).

EXCLUDED near-misses (one-line reasons):
- TXN-P5-0016 Ural Turbine Works LLP «Purchase of switchyard equipment» −1,703,882.44: genuine business purchase but a CAPITAL expenditure, not an operating expense (IFRS PP&E), so outside borrower EBITDA; counterparty 9.4% → not related, so outside 6.3; 6.1 uses GROUP capex from consolidated FS, not borrower ledger capex.
- TXN-P5-0047 Juniper Logistics Solutions «Utility metering charge — H1 2025» −4,821,170.88 EUR: logistics vendor billing utility metering at «Kostanay centre» — incoherent counterparty + off-region site → decoy; excluded, hence no EUR→USD conversion needed (audit Note 5 would apply NBK settlement-date rates; no numeric rate appears anywhere in the docs — moot because the row is excluded).
- TXN-P5-0019 Hartley Courier Corp «Payroll top-up transfer — Pavlodar block» −377,075.55: Pavlodar site name, but payroll paid to a courier corp → incoherent → decoy.
- TXN-P5-0054 Ashford Maintenance «Marketing volume rebate — March 2025» +7,045,005.71: dated 2025-01-12 vs "March 2025" narrative (month mismatch) and a marketing rebate is not Выручка → decoy.
- TXN-P5-0022 Statewide Tax Authority «Lease deposit released» +13,837,909.93: tax authority releasing a lease deposit → incoherent; deposit release is not revenue → decoy.

Decoy bulk (remaining 46 rows, summarized): generic foreign-sounding vendors (Ashford/Cedarville/Ironwood/Glenwood/Eastgate/Hartley/Juniper/Dunmore/Foxridge/Kingsley/Beacon/Bridgeport/Vanguard/Globex…) with narratives incoherent with a Pavlodar power-services business (marketing sponsorships, vehicle livery, rent deposits, absurd insurance/payroll/tax amounts, interest lines, off-region sites Taraz/Oskemen/Kostanay/Turkistan/Atyrau/…, month-vs-date mismatches). Inflow decoys (refunds/credits/deposit returns/rebates) are not Выручка; outflow decoys are either non-opex by nature (interest, taxes → outside EBITDA by definition) or incoherent with the business. All excluded from every clause.

## Adjustments (final audit ea8d8bac3e62)

Quote: «Переклассификаций за ковенантный период не требовалось.» → Effect: zero add-backs, zero reclassifications, zero off-ledger items, zero set-amounts.

## Computation

**6.1** Group capex (external, a5cc1400b640 Note 7): 154,050,122.81 − 148,028,989.69 + 15,826,229.43 = 21,847,362.55 (no disposals per Note 7 prose).
Borrower EBITDA = Revenue − Opex = 8,214,663.28 − (5,902,447.13 + 273,418.66) = 8,214,663.28 − 6,175,865.79 = 2,038,797.49.
Ratio = 21,847,362.55 / 2,038,797.49 = **10.715808047222973** > 9.00 → **BREACH**.
R3 counterfactuals:
- with all: 10.7158 breach; without TXN-P5-0031: 21,847,362.55 / 7,941,244.62 = 2.7511 ≤ 9.00 → compliant → **FLIP** → evidence.
- without TXN-P5-0004: 21,847,362.55 / 2,312,216.15 = 9.4487 > 9.00 → still breach, no flip.
- without TXN-P5-0013: EBITDA = −6,175,865.79 (negative) → still non-compliant, no flip to compliant.
evidence_txn_id = TXN-P5-0031.

**6.2** Revenue = 8,214,663.28 (sole revenue row TXN-P5-0013). 8,214,663.28 ≥ 7,500,000.00 → **COMPLIANT**.
R3: with TXN-P5-0013: 8,214,663.28 compliant; without: 0.00 < 7,500,000 → breach → **FLIP** → evidence_txn_id = TXN-P5-0013.

**6.3** Related-party payments = payments to Sarybel Capital LLP only = 273,418.66. 273,418.66 > 260,000.00 → **BREACH**.
(Pavlodar Plant Services 5,902,447.13 and Ural Turbine Works 1,703,882.44 excluded — below 35.0% threshold per R4.)
R3: with TXN-P5-0004: 273,418.66 breach; without: 0.00 ≤ 260,000 → compliant → **FLIP** → evidence_txn_id = TXN-P5-0004.

## Verdicts

| Clause | Metric | Threshold | Actual (raw) | Actual (2dp) | Status | Evidence |
|---|---|---|---|---|---|---|
| 6.1 | Group capex / Borrower EBITDA | ≤ 9.00x | 10.715808047222973 | 10.72 | BREACH | TXN-P5-0031 |
| 6.2 | Revenue receipts | ≥ $7,500,000.00 | 8,214,663.28 | 8,214,663.28 | COMPLIANT | TXN-P5-0013 |
| 6.3 | Related-party payments | ≤ $260,000.00 | 273,418.66 | 273,418.66 | BREACH | TXN-P5-0004 |
