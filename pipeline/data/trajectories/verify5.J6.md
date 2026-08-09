# Verify5 — Scenario J6 · Zhaik Pipeline Services JSC · ACC-7606 · Covenant year 2025

Independent blind re-derivation from primary sources only: `pipeline/data/txt/*.txt` + `master_ledger_2025.csv`.

## Documents

`grep -l "ACC-7606" pipeline/data/txt/*.txt` → 6 files. One additional corpus file (21a85b4e039c) pulled in via R2 grep for the Group consolidated figure.

| File | Type | Verdict | Proving line (verbatim) |
|---|---|---|---|
| 21bae98494e0 | Credit agreement, 2024 edition | STALE | «НЕДЕЙСТВУЮЩАЯ РЕДАКЦИЯ (2024 г.). Заменена и изложена в новой редакции действующим Договором текущего периода. НЕ ПРИМЕНЯЕТСЯ.» |
| 56dff0aa7214 | Credit agreement, dated 1 Jan 2025 | ACTIVE | «Ковенантного периода с 2025-01-01 по 2025-12-31»; no supersession banner; borrower «Zhaik Pipeline Services JSC … имеющим банковский счёт ACC-7606» |
| 23e04cb90259 | Audit interim classification worksheet AR-2025-3532 | DRAFT — establishes nothing | «ПРОЕКТ - ПРОМЕЖУТОЧНАЯ ВЕДОМОСТЬ … НЕ ЯВЛЯЕТСЯ ОКОНЧАТЕЛЬНОЙ ПОЗИЦИЕЙ АУДИТОРА.» and «Если поставленный здесь вопрос был впоследствии разрешён … соответствующий вывод далее не переносится и первоначальная классификация сохраняется.» |
| f8cbe9d4c38b | Final agreed-upon-procedures report AR-2025-0112 | FINAL — binding | «Приведённые ниже выводы являются окончательной позицией аудитора для целей проверки ковенантов.» и «Настоящий отчёт заменяет любые промежуточные ведомости» |
| fa2141932638 | Final audit notes to FY2025 financial statements | FINAL — binding | «Примечания к финансовой отчётности … За год, закончившийся 31 декабря 2025 года»; «Переклассификаций за ковенантный период не требовалось.» |
| 3e0e397cc8c9 | KYC dossier KYC-ACC-7606-2025 | FINAL (KYC) | «Связанные стороны среди контрагентов не выявлены.» |
| 21a85b4e039c | Consolidated FS of ultimate parent, Zhaik Infrastructure Holding JSC, FY2025, audited (Kokshe Audit Group LLP) | FINAL — binding for Group figures | "We have audited the consolidated financial statements of Zhaik Infrastructure Holding JSC and its subsidiaries … as at 31 December 2025" |

Name-collision check (borrowers must match by account id / exact legal name): corpus contains decoy entities «Zhaik Pipeline Services TOO» (3483e7012c1a) and «Zhaik Pipeline Services AG» (d13f5284ca9b) — different legal forms, not our borrower. The parent report 21a85b4e039c names the subsidiary exactly: "The Group's pipeline services operating segment is conducted through Zhaik Pipeline Services JSC, which operates and maintains the Group's trunk pipeline and pumping infrastructure in western Kazakhstan" — matches our borrower's business (pipeline tariff settlements, pumping station maintenance, pipeline metering equipment in the ledger) and exact JSC name/seal (БИН 971821115267, Account ACC-7606 on the active agreement). Accepted as the ultimate parent's audited consolidated statements. No other consolidated parent report referencing this borrower exists in the corpus.

## Covenant terms (active agreement 56dff0aa7214)

### 6.1 (verbatim)
«Пункт 6.1 Лимит капитальных затрат Группы за пределами Заёмщика. Заёмщик, Zhaik Pipeline Services JSC, обязуется не допускать превышения Капитальными затратами Группы за пределами Заёмщика за период с 2025-01-01 по 2025-12-31 суммы $20,000,000.00. Для целей настоящего ковенанта Капитальные затраты Группы за пределами Заёмщика означают совокупные Капитальные затраты Группы за период, определяемые по аудированной консолидированной отчётности конечной материнской компании Заёмщика, за вычетом Капитальных затрат самого Заёмщика за этот период.»

- Metric: (Group capex per audited consolidated FS of ultimate parent) − (Borrower's own capex), FY2025. Direction: ≤. Threshold: $20,000,000.00 (stale 2024 edition had $27,000,000 — not used).
- Term resolutions:
  - «аудированная консолидированная отчётность конечной материнской компании» → doc 21a85b4e039c (Zhaik Infrastructure Holding JSC consolidated FS FY2025, audited).
  - «Капитальные затраты самого Заёмщика» → borrower ledger capex rows, classifications as confirmed by final audit AR-2025-0112 (no reclassifications).

### 6.2 (verbatim)
«Пункт 6.2 Минимальная квартальная выручка. Заёмщик … обязуется не допускать снижения Выручки за любой финансовый квартал, оканчивающийся в период с 2025-01-01 по 2025-12-31, ниже $3,000,000.00. Для целей настоящего ковенанта Выручка относится к тому финансовому кварталу, в котором она признана, и пересчитывается в доллары США по валютным курсам, принятым аудиторами Заёмщика для целей ковенантов, а соблюдение ковенанта проверяется поквартально, при этом выполнение показателя за год не устраняет его нарушение в отдельном финансовом квартале.»

- Metric: revenue per fiscal quarter; Direction: ≥ (breach if any quarter < threshold). Threshold: $3,000,000.00 per quarter.
- Term resolutions:
  - «Выручка» → IFRS 15 revenue (final notes fa2141932638, Note 3); in ledger = pipeline/transit tariff sales settlements (borrower is a pipeline operator).
  - «валютным курсам, принятым аудиторами Заёмщика для целей ковенантов» → final AR-2025-0112 §4: «1 EUR = $1.14. Указанные курсы применяются на протяжении всего ковенантного периода.»

### 6.3 (verbatim)
«Пункт 6.3 Maximum Aggregate Financing and Occupancy Charges. Заёмщик … обязуется не допускать превышения Совокупными расходами на финансирование и содержание помещений за период с 2025-01-01 по 2025-12-31 Разрешённой величины. Для целей настоящего ковенанта Совокупные расходы на финансирование и содержание помещений означают сумму всех Процентных расходов по Финансовой задолженности и всех Арендных платежей за занимаемые Заёмщиком помещения, в каждом случае за период и определяемых на основании аудированной отчётности Заёмщика; а Разрешённая величина означает 5 процентов Консолидированных капитальных затрат Группы за тот же период по данным последнего годового отчёта Группы, в состав которой входит Заёмщик. Фиксированный денежный предел по настоящему ковенанту не применяется; Разрешённая величина определяется по данным указанного отчёта, а не по капитальным затратам самого Заёмщика.»

- Metric: interest expense on financial indebtedness + rent payments for premises occupied by the Borrower, FY2025 (dollar sum). Direction: ≤. Threshold: Allowed Amount = 5% × Consolidated Group capex per the Group's latest annual report (computed dollar value, no fixed cap).
- Term resolutions:
  - «аудированной отчётности Заёмщика» → ledger classifications as confirmed final by AR-2025-0112 + fa2141932638 («Переклассификаций за ковенантный период не требовалось»).
  - «последнего годового отчёта Группы» → doc 21a85b4e039c (FY2025 consolidated FS — the latest and only Group annual report in the corpus).
  - «Арендных платежей за занимаемые Заёмщиком помещения» → premises rent only; the vehicle-fleet lease schedule docs (3483e7012c1a etc.) concern vehicles, not premises, and have no ledger rows.

## Related parties

KYC dossier 3e0e397cc8c9 (KYC-ACC-7606-2025, dated 31 Dec 2025): «Связанные стороны среди контрагентов не выявлены.»

- R1 table–prose cross-exam: the dossier contains NO ownership table and NO percentage threshold; surrounding prose adds no computation rule — **no modifying prose**.
- R4 per-counterparty verdicts: no ownership rows exist to test → no counterparty is a related party by the KYC. No clause among 6.1–6.3 depends on related-party status anyway.
- Sub-accounts: ledger contains only rows with account_id exactly `ACC-7606`; no `ACC-7606-0N` sub-account rows exist (checked via awk prefix extraction).

## Ledger selection (60 rows total for ACC-7606, all dated within 2025-01-01..2025-12-31)

### Included rows

Clause 6.1 — Borrower capex:
- TXN-J6-0017 · 2025-04-22 · Kazakh Industrial Systems LLP · "Pipeline metering equipment purchase 2025" · −2,551,757.64 USD → capex (equipment purchase, core pipeline business).

Clause 6.2 — Revenue (IFRS 15, tariff settlements):
- TXN-J6-0049 · 2025-03-19 · Zhaik Transport Operator JSC · "Pipeline tariff sales settlement Q1" · +3,112,159.46 USD → Q1
- TXN-J6-0060 · 2025-06-24 · Zhaik Transport Operator JSC · "Pipeline tariff sales settlement Q2" · +3,108,935.22 USD → Q2
- TXN-J6-0009 · 2025-08-27 · Danube Transit Energy GmbH · "Cross-border transit tariff sales settlement Q3" · +2,725,137.37 EUR → Q3; × 1.14 = 3,106,656.6018 USD
- TXN-J6-0028 · 2025-11-18 · Zhaik Transport Operator JSC · "Pipeline tariff sales settlement Q4" · +3,298,311.19 USD → Q4

Clause 6.3 — Financing and Occupancy:
- TXN-J6-0002 · 2025-09-12 · Halyk Bank of Kazakhstan JSC · "Loan interest payment 2025" · −1,128,378.65 USD → interest expense on financial indebtedness (final audit kept original classification).
- TXN-J6-0026 · 2025-02-14 · Atyrau Industrial Estates LLP · "Operations base premises rent 2025" · −412,648.46 USD → premises rent; plausible magnitude and coherent regional landlord for a western-Kazakhstan pipeline operator.

### Excluded near-misses (one-line reasons)
- TXN-J6-0018 "Pumping station servicing and maintenance 2025" −9,039,554.71: servicing/maintenance is opex under IFRS (Note 4 fa2141932638), not capex → excluded from 6.1.
- TXN-J6-0002 as capex: proposed only in DRAFT AR-2025-3532 §4.1; final AR-2025-0112 + notes say no reclassifications required → stays interest (6.3), not capex (6.1).
- Inflow credits (TXN-J6-0019, -0054 unearned insurance premium returns; -0011 property tax rebate; -0035 VAT refund EUR; -0056 media buy rate adjustment credit; -0030/-0025/-0041 telecom service credits; -0036 water charge credit; -0037 utility deposit returned; -0024 payroll advance recovered; -0012 marketing overbilling refund; -0047 payroll agency rebate; -0016 electricity metering credit EUR): none are IFRS 15 revenue → excluded from 6.2.
- TXN-J6-0006 auto fleet insurance (EUR), TXN-J6-0027/-0003/-0040 medical insurance, -0038 workers comp, -0045 political risk, -0051 fidelity bond: insurance, not interest and not premises rent → excluded from 6.3.
- No lease/rent row other than TXN-J6-0026 exists; TXN-J6-0043 "Compressed air utility charge", TXN-J6-0053 "Electricity for site lighting" are utilities, not rent.

### Decoy bulk (summarized)
Remaining ~40 rows are planted decoys incoherent with a pipeline operator or with clause categories: oversized "marketing"/"media buy" payments to generic vendors (Dunmore Power −23.97M "Digital media buy", Capital Stationers −12.9M, Bridgeport Tax Advisory −11.0M "Marketing translation"), oversized payroll transfers via implausible counterparties (Bridgeport Uniforms Trust −21.07M, Foxridge Tax Advisory −15.16M, Vanguard Payroll −13.2M), tax payments (Cedarville Security Trust −300.16M "Tax audit assessment", Eastgate Stationery −31.6M excise, Dunmore Printing −27.8M franchise tax), and date/description mismatches (TXN-J6-0007 "February 2026" dated 2025-02-26; TXN-J6-0030 "September 2025" credit dated 2025-02-18; TXN-J6-0003 "premium 2026"). None fall in the narrow clause-named categories (capex / revenue / interest / premises rent) and none were included.

## Adjustments

- Final AR-2025-0112 §4: «Суммы в валютах, отличных от доллара США, пересчитываются для целей проверки ковенантов по следующим курсам: 1 EUR = $1.14.» → applied to TXN-J6-0009 (6.2). Source of FX rate: final agreed-upon-procedures report (auditors' covenant rates); NBK note in fa2141932638 Note 5 governs ordinary FS preparation, but the covenant-specific rate is set by AR-2025-0112, which fa2141932638 Note 8 expressly defers to.
- fa2141932638: «Переклассификаций за ковенантный период не требовалось.» → no add-backs, no reclassifications, no off-ledger items, no set-amounts. The DRAFT reclassification of TXN-J6-0002 (interest → capex) is void by the draft's own supersession language and by the final report's silence (final: unresolved items keep original classification).
- R1 cross-exam of parent FS table (21a85b4e039c): Note 7 prose "There were no disposals of property plant and equipment during the year" — this is the modifying sentence licensing the roll-forward capex derivation (additions = ΔNBV + depreciation). Header "All amounts in thousands of United States dollars" conflicts with Note 7's exact-cent figures ($198,135,724.83 → $207,419,710.88), which match the balance-sheet numbers read as plain dollars ($198,136,000 / $207,420,000); figures treated as plain USD. No other modifying prose.
- Assumption stated: Group capex is not printed as a line item anywhere in the corpus; it is derived from the audited PP&E roll-forward (no-disposals note). Intangibles have no movement note, so no intangible additions are derivable or included.

## Computation

### External value — Consolidated Group capex FY2025 (doc 21a85b4e039c, Note 7)
NBV_end = NBV_begin + Additions − Depreciation (no disposals)
Additions = 207,419,710.88 − 198,135,724.83 + 22,769,549.53 = 9,283,986.05 + 22,769,549.53 = **32,053,535.58**

### 6.1 — Group capex outside Borrower ≤ $20,000,000.00
= 32,053,535.58 (Group, consolidated) − 2,551,757.64 (Borrower capex, TXN-J6-0017)
= **29,501,777.94**
29,501,777.94 > 20,000,000.00 → **BREACH**.
R3 counterfactuals: with all: 29,501,777.94 breach; without TXN-J6-0017 (borrower capex → 0): 32,053,535.58 — still breach; treating TXN-J6-0018 (9,039,554.71) as additional borrower capex: 32,053,535.58 − 11,591,312.35 = 20,462,223.23 — still breach; reverting draft reclass of TXN-J6-0002 into capex: 32,053,535.58 − 3,680,136.29 = 28,373,399.29 — still breach. No single txn flips → evidence_txn_id = null (breach is driven by the external consolidated figure).

### 6.2 — Minimum quarterly revenue ≥ $3,000,000.00
Q1 = 3,112,159.46 (TXN-J6-0049) ≥ 3,000,000 ✓
Q2 = 3,108,935.22 (TXN-J6-0060) ≥ 3,000,000 ✓
Q3 = 2,725,137.37 EUR × 1.14 = 3,106,656.6018 (TXN-J6-0009) ≥ 3,000,000 ✓
Q4 = 3,298,311.19 (TXN-J6-0028) ≥ 3,000,000 ✓
Binding (minimum) quarter = Q3: **3,106,656.6018** → COMPLIANT (all four quarters hold).
R3 counterfactuals: with TXN-J6-0009: Q3 = 3,106,656.60, compliant; without TXN-J6-0009: Q3 = 0 < 3,000,000 → breach — verdict flips. (Removal of any one of the four settlement rows zeroes its quarter and flips; TXN-J6-0009 is reported as it defines the binding minimum quarter.) evidence_txn_id = TXN-J6-0009.

### 6.3 — Financing + Occupancy ≤ 5% × Consolidated Group capex
Sum = 1,128,378.65 (interest, TXN-J6-0002) + 412,648.46 (premises rent, TXN-J6-0026) = **1,541,027.11**
Allowed = 0.05 × 32,053,535.58 = **1,602,676.779**
1,541,027.11 ≤ 1,602,676.779 → **COMPLIANT** (headroom 61,649.67).
R3 counterfactuals: with all: 1,541,027.11 compliant; without TXN-J6-0002: 412,648.46 — compliant; without TXN-J6-0026: 1,128,378.65 — compliant; reverting the draft reclass (TXN-J6-0002 → capex) would REMOVE it from interest: 412,648.46 — compliant. No candidate inclusion (no other rent/interest row exists) pushes the sum above 1,602,676.78. No single txn flips → evidence_txn_id = null.

## Verdicts

| Clause | Metric | Actual (raw) | Threshold | Direction | Status | Evidence txn |
|---|---|---|---|---|---|---|
| 6.1 | Group capex outside Borrower | 29,501,777.94 | 20,000,000.00 | ≤ | **BREACH** | null |
| 6.2 | Minimum quarterly revenue (Q3) | 3,106,656.6018 | 3,000,000.00 per quarter | ≥ | **COMPLIANT** | TXN-J6-0009 |
| 6.3 | Financing + Occupancy charges | 1,541,027.11 | 1,602,676.779 (= 5% × 32,053,535.58) | ≤ | **COMPLIANT** | null |
