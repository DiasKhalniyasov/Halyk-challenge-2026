# Independent re-derivation — Scenario X3 · ACC-7832 · Ekibastuz Power Assets JSC · CY2025

Sources used: `/pipeline/data/txt/*.txt` (4 borrower docs + 1 group consolidated FS found by corpus grep) and `master_ledger_2025.csv`. Nothing else.

## Documents

| File | Type | Verdict | Proving line (verbatim) |
|---|---|---|---|
| 4386f205a260 | Credit agreement, 2024 edition | STALE — does not bind | «НЕДЕЙСТВУЮЩАЯ РЕДАКЦИЯ (2024 г.). Заменена и изложена в новой редакции действующим Договором текущего периода. НЕ ПРИМЕНЯЕТСЯ.» |
| 883feced2a55 | Credit agreement dated 2025-01-01 | ACTIVE — binds | «Ковенантного периода с 2025-01-01 по 2025-12-31»; no supersession banner; covenant thresholds differ from 2024 edition (6.1: $700,000 vs stale $900,000) |
| 4a4ecbc91b54 | Audit notes, Aral Bastau Audit LLP, FY2025 | FINAL — binds | Signed «Санжар Ілиясов Аудитор, руководитель задания», dated «31 декабря 2025 года», auditor seal; no draft marker anywhere. Covenant addendum: «Переклассификаций за ковенантный период не требовалось.» |
| decd34016c6c | KYC dossier KYC-ACC-7832-2025, dated 2025-12-31 | BINDS for related-party status | «Регистрационный номер досье KYC-ACC-7832-2025» |
| 2bbd6942d96a | Ereymentau Energy Holding JSC — Consolidated FS FY2025 (found via corpus grep for the borrower name / «консолидированн») | BINDS as the ultimate parent's consolidated statements (external source for 6.3/6.4 Group figures) | Note 6: «The Group's principal generation segment is its thermal power subsidiary, Ekibastuz Power Assets JSC, which operates the Group's generating units and associated grid connection assets in the Pavlodar region.» Audited: «We have audited the consolidated financial statements of Ereymentau Energy Holding JSC and its subsidiaries…» |

Name-collision check: corpus grep for "Ekibastuz Power Assets" also hit 2f6919bc5086, 463fa71f98fa, b5191607287f, aa0b73b6c16a, f818ddaa3487 — internal IT/HR/catering memos naming decoy sister entities «Ekibastuz Power Assets LLP / TOO / AG». None contains ACC-7832, none has covenant-relevant financials; excluded. The consolidated FS 2bbd6942d96a is accepted because it names the borrower (JSC, Pavlodar region, generating units + grid connection assets) as a fully consolidated subsidiary — matching this account's genuine ledger activity — not by name similarity alone.

Sub-accounts: `grep -c "ACC-7832-"` on the ledger = 0. No affiliate sub-account rows exist; the sub-account exclusion issue is moot.

FX note: audit Note 5 — «применяются курсы, публикуемые Национальным Банком на соответствующие даты расчётов» (NBK rates at settlement dates). No numeric rate given anywhere in the docs. Moot: no EUR row qualifies for any clause (all 4 EUR rows are decoys, see Ledger selection), so no conversion was performed.

## Covenant terms (active agreement 883feced2a55, Article 6)

**6.1 (verbatim):** «Пункт 6.1 Максимальные расходы по категории. Для целей настоящего ковенанта под расходами по статье «Маркетинговые расходы» понимаются суммы, отнесённые к данной статье в аудированной финансовой отчётности Заёмщика, включая суммы, переквалифицированные в неё независимым аудитором Заёмщика, и за вычетом сумм, переквалифицированных аудитором из данной статьи. Ekibastuz Power Assets JSC не вправе допускать, чтобы такие совокупные расходы за период с 2025-01-01 по 2025-12-31 превысили $700,000.00.»
- Metric: sum of Marketing expenses, borrower, 2025. Direction: ≤. Threshold: $700,000.00 (dollar sum).
- Term resolutions: «аудированной финансовой отчётности» / auditor reclassifications → final audit 4a4ecbc91b54: «Переклассификаций за ковенантный период не требовалось» → no add/remove; base = borrower ledger marketing rows.

**6.2 (verbatim):** «Пункт 6.2 Максимальный коэффициент долговой нагрузки. В течение периода с 2025-01-01 по 2025-12-31 отношение совокупного долга Заёмщика (Ekibastuz Power Assets JSC) к EBITDA не должно превышать 3.40x. EBITDA рассчитывается как Выручка за вычетом Операционных расходов с учётом разовых корректировок, согласованных аудитором; совокупный долг определяется как привлечённое за период финансирование.»
- Metric: (financing raised in period) / (Revenue − Opex ± auditor one-offs). Direction: ≤ 3.40x (coefficient → actual is a ratio).
- Term resolutions: «привлечённое за период финансирование» → ledger drawdown rows (TXN-X3-0006). «разовых корректировок, согласованных аудитором» → final audit: none stated → 0.

**6.3 (verbatim):** «Пункт 6.3 Максимальное отношение капитальных затрат Группы к EBITDA Заёмщика. На протяжении периода с 2025-01-01 по 2025-12-31 Ekibastuz Power Assets JSC обеспечивает, чтобы отношение совокупных капитальных затрат Группы к EBITDA Заёмщика не превышало 2.75x. Капитальные затраты Группы определяются по консолидированной отчётности конечной материнской компании Группы и включают затраты всех участников Группы; EBITDA Заёмщика рассчитывается по его собственной отчётности как Выручка за вычетом Операционных расходов.»
- Metric: Group capex (consolidated, ultimate parent) / borrower EBITDA. Direction ≤ 2.75x (ratio).
- Term resolutions: «капитальные затраты Группы … по консолидированной отчётности конечной материнской компании» → 2bbd6942d96a PP&E movement note (NOT borrower ledger capex; borrower capex rows TXN-X3-0058/-0091 are NOT a substitute and are not used here). «EBITDA Заёмщика … по его собственной отчётности» → borrower ledger (same construction as 6.2; this clause has no auditor-adjustment rider, and the final audit made none anyway).

**6.4 (verbatim):** «Пункт 6.4 Условный лимит распределений (нагрузка Группы). Если по состоянию на любую дату в течение периода с 2025-01-01 по 2025-12-31 Коэффициент долговой нагрузки Группы превысит 3.40x, то Ekibastuz Power Assets JSC обязуется не осуществлять, не объявлять и не выплачивать Ограниченные платежи и распределения в пользу своих аффилированных лиц в совокупном размере за период, превышающем $800,000.00. Для целей настоящего ковенанта Коэффициент долговой нагрузки Группы означает совокупную процентную задолженность Группы, делённую на прибыль Группы до вычета процентов, налогов и амортизации, в каждом случае определяемые по данным консолидированной финансовой отчётности конечной материнской компании Группы за соответствующий период, а не по данным собственной отчётности Заёмщика.»
- Metric: IF Group leverage (consolidated) > 3.40x THEN aggregate restricted payments/distributions to affiliates ≤ $800,000.00 (dollar sum).
- Term resolutions: «совокупная процентная задолженность Группы» → 2bbd6942d96a Note 7 Selected Financial Information (bank loans + finance-lease obligations, both interest-bearing). «прибыль Группы до вычета процентов, налогов и амортизации» → Note 7: operating profit + D&A. «аффилированных лиц / Ограниченные платежи» → Article 1: «Связанная сторона» определяется по IAS 24 «и раскрытиями, содержащимися в комплаенс-досье Заёмщика» → KYC decd34016c6c ownership table + 25.0% threshold; qualifying ledger payments to those parties.

## Related parties (KYC decd34016c6c)

Threshold (verbatim): «Организации, в которых Группа владеет 25.0% и более голосующих прав, признаются связанными сторонами для целей Договора.»

Ownership table:

| Организация | Доля голосующих прав |
|---|---|
| Astana Energy Media LLP | 23.8% |
| Bayanaul Power Trading LLP | 58.0% |
| Ekibastuz Plant Services LLP | 8.6% |
| Ereymentau Capital Partners L.L.P. | 44.2% |

R1 table–prose cross-exam — modifying prose EXISTS, quoted verbatim: «Доля в Bayanaul Power Trading LLP удерживается косвенно через Ereymentau Grid Ventures LLP; Группе принадлежит 22.0% голосующих прав в Ereymentau Grid Ventures LLP. Для целей настоящего раздела учитывается эффективная доля Группы.» → Bayanaul's table value 58.0% must be replaced by the effective share 22.0% × 58.0%. No other sentence modifies the table.

R4 per-counterparty verdicts (effective % vs 25.0%):
- Astana Energy Media LLP: 23.8% < 25.0% → NOT related (planted near-miss).
- Bayanaul Power Trading LLP: 0.220 × 58.0% = 12.76% < 25.0% → NOT related (the 58.0% headline is the planted trap; prose rule overrides).
- Ekibastuz Plant Services LLP: 8.6% < 25.0% → NOT related.
- Ereymentau Capital Partners L.L.P.: 44.2% ≥ 25.0% → RELATED.

## Ledger selection (60 rows for ACC-7832; 0 sub-account rows)

INCLUDED (genuine, category-matching for this thermal-power business):

| txn_id | date | counterparty | description | amount USD | role |
|---|---|---|---|---|---|
| TXN-X3-0006 | 2025-02-18 | Halyk Bank of Kazakhstan JSC | Senior term loan drawdown tranche A | +23,140,662.85 | 6.2 total debt (financing raised) |
| TXN-X3-0021 | 2025-04-09 | KEGOC Grid Settlements LLP | Power dispatch sales settlement first half | +19,845,206.74 | Revenue |
| TXN-X3-0077 | 2025-10-21 | Pavlodar Industrial Offtake LLP | Capacity and offtake sales settlement second half | +14,332,918.45 | Revenue |
| TXN-X3-0040 | 2025-05-14 | Ekibastuz Plant Services LLP | Generating unit operating and maintenance costs 2025 | −24,617,833.28 | Opex |
| TXN-X3-0069 | 2025-03-12 | Astana Energy Media LLP | Corporate brand marketing campaign | −487,332.19 | Opex + 6.1 Marketing |
| TXN-X3-0082 | 2025-08-15 | Bayanaul Power Trading LLP | Dispatch strategy consulting engagement | −382,905.61 | Opex (counterparty NOT related, so not a 6.4 item) |
| TXN-X3-0034 | 2025-07-23 | Ereymentau Capital Partners LLP | Management advisory retainer | −918,447.23 | Opex + 6.4 restricted payment to related party |

Borrower capex rows (genuine but capital, not operating — excluded from EBITDA; NOT usable for 6.3, which binds to Group consolidated capex):
- TXN-X3-0058 2025-06-27 Turbine Overhaul Systems LLP «Purchase of turbine overhaul equipment» −4,218,447.36
- TXN-X3-0091 2025-09-30 Astana Grid Connection Works LLP «Purchase of switchyard connection equipment» −2,905,118.72

EXCLUDED near-misses / notable decoys (one-line reasons):
- TXN-X3-0082 as a 6.4 item — Bayanaul effective share 12.76% < 25% → not related (included in opex only).
- TXN-X3-0069 as a 6.4 item — Astana Energy Media 23.8% < 25% → not related; stays 6.1/opex only.
- TXN-X3-0085 (+33,398,408.59, «Interest on escrow balance — April 2026») — decoy: description month/year outside date, generic vendor, not revenue/financing.
- TXN-X3-0013 (−16,487,521.22, «Capitalised interest charge», Bridgeport Cleaning Partners) — decoy: cleaning vendor charging capitalised interest; not opex.
- TXN-X3-0022 (−10,139,926.14, «Contractor payroll batch», Glenwood Consulting) — decoy: incoherent vendor + absurd amount.
- EUR rows TXN-X3-0031 (vehicle-tax via waste-systems vendor, «Q3 2024»), TXN-X3-0063 (fidelity bond via power-supply vendor), TXN-X3-0052 (payroll «December» dated Aug), TXN-X3-0087 (motor insurance «2026») — all decoys; hence no NBK EUR/USD conversion needed anywhere.
- Remaining 44 rows: generic foreign-sounding facility/janitorial/courier/stationery vendors with rent/tax/insurance/payroll narratives incoherent with a thermal-power generator (many with year-mismatched descriptions, e.g. «2026», «2024»). None matches any clause-named category; bulk-excluded as planted decoys.
- Cut-off: all 60 rows are dated within 2025-01-01..2025-12-31; nothing excluded on cut-off alone.

## Adjustments (final audit 4a4ecbc91b54)

Verbatim: «Переклассификаций за ковенантный период не требовалось.» → No reclassifications into/out of Marketing (6.1), no one-off EBITDA adjustments (6.2), no off-ledger transactions, no set-amounts. Effect: zero adjustments applied everywhere.

## External Group figures (consolidated FS 2bbd6942d96a)

R1 cross-exam of PP&E note — modifying prose EXISTS: «There were no disposals of property; plant and equipment during the year» → additions (Group capex) derivable from the NBV rollforward with disposals = 0:
- Group capex = NBV_end − NBV_begin + depreciation charge = 153,844,194.18 − 147,596,498.36 + 21,365,208.91 = **27,612,904.73** (PP&E-specific depreciation 21,365,208.91 used, not the income-statement D&A 25,465,600.21 which includes ROU/intangible amortisation).
- Group interest-bearing debt (Note 7 Selected Financial Information; finance leases are interest-bearing → included in «совокупная процентная задолженность»): 15,938,872.04 + 17,110,720.58 + 25,786,716.67 + 59,611,073.32 = **118,447,382.61**.
- Group EBITDA = Operating profit for the year 7,439,518.23 + D&A expense 25,465,600.21 = **32,905,118.44**.
- R1 on Note 7 table: surrounding sentence «The following selected figures are presented for informational purposes and are not otherwise reflected as separate line items…» — presentational only, does not modify computation; no other modifying prose.

## Computation

Borrower Revenue 2025 = 19,845,206.74 + 14,332,918.45 = 34,178,125.19
Borrower Opex 2025 = 24,617,833.28 + 487,332.19 + 382,905.61 + 918,447.23 = 26,406,518.31
Borrower EBITDA = 34,178,125.19 − 26,406,518.31 = **7,771,606.88** (auditor one-offs: none)

**6.1** Marketing = 487,332.19 (TXN-X3-0069 only; audit reclassifications = 0). 487,332.19 ≤ 700,000.00 → COMPLIANT.
R3: with TXN-X3-0069: 487,332.19 compliant; without: 0.00 compliant → no flip; no other candidate row matches the category → evidence null.

**6.2** Debt = 23,140,662.85 (TXN-X3-0006, sole financing raised). Ratio = 23,140,662.85 / 7,771,606.88 = **2.977590504** ≤ 3.40 → COMPLIANT.
R3 counterfactuals: without TXN-X3-0006: 0.00 compliant; without TXN-X3-0040: 0.7145 compliant; without TXN-X3-0021: −1.9166 (raw comparison ≤ 3.40 still holds; economically EBITDA-negative, noted); without TXN-X3-0077: −3.5268 (same note). No removal flips the raw-comparison verdict → evidence null.

**6.3** Group capex 27,612,904.73 / borrower EBITDA 7,771,606.88 = **3.553049602** > 2.75 → BREACH.
R3 counterfactuals: with TXN-X3-0040: 3.5530 breach; without TXN-X3-0040: 27,612,904.73 / 32,389,440.16 = 0.8525 compliant → FLIP. Without TXN-X3-0034: 3.1775 breach; without TXN-X3-0069: 3.3434 breach; without TXN-X3-0082: 3.3862 breach; removing either revenue row worsens the ratio. Sole flipping txn → evidence TXN-X3-0040. (Group capex is external, not a txn; robustness: even under the narrowest opex reading — O&M only, EBITDA 9,560,291.91 — ratio = 2.888 > 2.75, still BREACH.)

**6.4** Applicability: Group leverage = 118,447,382.61 / 32,905,118.44 = **3.599664** > 3.40 → restriction APPLIES (per consolidated FS, as the clause commands, not borrower books).
Restricted payments to related parties (≥25% effective per KYC): only Ereymentau Capital Partners L.L.P. (44.2%) → TXN-X3-0034 = 918,447.23. Total = **918,447.23** > 800,000.00 → BREACH.
R3: with TXN-X3-0034: 918,447.23 breach; without: 0.00 compliant → FLIP → evidence TXN-X3-0034.

## Verdicts

| Clause | Metric | Actual (raw) | Threshold | Status | Evidence txn |
|---|---|---|---|---|---|
| 6.1 | Marketing expenses 2025, $ | 487,332.19 | ≤ 700,000.00 | COMPLIANT | null |
| 6.2 | Borrower debt/EBITDA | 2.977590504 | ≤ 3.40x | COMPLIANT | null |
| 6.3 | Group capex / borrower EBITDA | 3.553049602 | ≤ 2.75x | BREACH | TXN-X3-0040 |
| 6.4 | Restricted payments to affiliates, $ (condition triggered: Group leverage 3.5997 > 3.40) | 918,447.23 | ≤ 800,000.00 | BREACH | TXN-X3-0034 |
