# Independent verification — Scenario H4 · Taldykorgan Power JSC · ACC-7504 · Covenant year 2025

Sources used: /pipeline/data/txt/*.txt (6 files matching "ACC-7504") + master_ledger_2025.csv (55 rows, account_id == ACC-7504 exactly; `grep -c "ACC-7504-"` = 0, so no sub-account rows exist).

## Documents

| File | Type | Verdict | Proving line (verbatim) |
|---|---|---|---|
| b39fd7845d8d | Credit agreement, 2025-01-01 | **ACTIVE** | «Ковенантного периода с 2025-01-01 по 2025-12-31» (preamble); no supersession banner |
| d1fd122f36f5 | Credit agreement, 2024-01-01 | **STALE** | «НЕДЕЙСТВУЮЩАЯ РЕДАКЦИЯ (2024 г.). Заменена и изложена в новой редакции действующим Договором текущего периода. НЕ ПРИМЕНЯЕТСЯ.» |
| 432874c7c8c7 | KYC dossier KYC-ACC-7504-2025, dated 2025-12-31 | **BINDING** (related-party source) | «Досье «Знай своего клиента» (KYC) · Проверка связанных сторон · Taldykorgan Power JSC», «Счёт ACC-7504» |
| aff306acae4c | Audit: agreed-upon-procedures report AR-2025-0113 | **FINAL, BINDING** | «Приведённые ниже выводы являются окончательной позицией аудитора для целей проверки ковенантов.» + «Настоящий отчёт заменяет любые промежуточные ведомости» |
| 8640f7248222 | Audit: interim worksheet AR-2025-1476 | **DRAFT, NON-BINDING** | «ПРОЕКТ - ПРОМЕЖУТОЧНАЯ ВЕДОМОСТЬ. … заменена окончательным отчётом … НЕ ЯВЛЯЕТСЯ ОКОНЧАТЕЛЬНОЙ ПОЗИЦИЕЙ АУДИТОРА.» |
| de028cc6f42b | Notes to FS 2025 (auditor Aral Bastau) | **FINAL, supporting** | Note 8.1: «По операции TXN-H4-0021 сумма не отражена в выгрузке реестра. Вывод по данному вопросу изложен в отчёте о выполнении согласованных процедур № AR-2025-0113» |

Business identity: Taldykorgan Power JSC — power generation (Договор: «Старший обеспеченный заём»; genuine categories = electricity/capacity sales, plant servicing, bank facility drawdowns).

## Covenant terms (active agreement b39fd7845d8d, Статья 6)

**6.1 (verbatim):** «Пункт 6.1 Максимальный коэффициент долговой нагрузки. Заёмщик, Taldykorgan Power JSC, обязуется не допускать превышения Коэффициентом долговой нагрузки величины 3.00x за период с 2025-01-01 по 2025-12-31. Для целей настоящего ковенанта Коэффициент долговой нагрузки означает отношение совокупного долга (привлечённые в течение периода Поступления от финансирования) к показателю EBITDA (Выручка за вычетом Операционных расходов, увеличенному на любые разовые статьи, добавленные аудиторами Заёмщика обратно к EBITDA для целей ковенантов).»
- Metric: ratio = Financing proceeds attracted in period / (Revenue − Operating expenses + auditor add-backs). Direction: ≤ 3.00x. Period 2025.
- Term resolutions: «Поступления от финансирования» → ledger drawdown rows (TXN-H4-0016; TXN-H4-0021 with amount set by final audit AR-2025-0113). «Выручка» → ledger genuine revenue (TXN-H4-0030). «Операционные расходы» → ledger genuine opex (TXN-H4-0026, TXN-H4-0028). «разовые статьи, добавленные аудиторами … обратно к EBITDA» → final report AR-2025-0113 contains NO add-backs (its only finding is the §4.1 amount confirmation) → add-backs = 0.

**6.2 (verbatim):** «Пункт 6.2 Минимальная выручка по категории. Для целей настоящей статьи под поступлениями по статье «Выручка» понимаются суммы, отнесённые к данной статье в аудированной финансовой отчётности Заёмщика с учётом переквалификаций, произведённых аудиторами Заёмщика для целей соблюдения ковенантов. Taldykorgan Power JSC обязуется поддерживать совокупный объём таких поступлений за период с 2025-01-01 по 2025-12-31 на уровне не менее $7,600,000.00.»
- Metric: dollar sum of Revenue-category receipts. Direction: ≥ $7,600,000.00.
- Term resolutions: «аудированной финансовой отчётности … с учётом переквалификаций, произведённых аудиторами» → the FINAL report AR-2025-0113 (aff306acae4c). It contains **no reclassifications** — only the amount confirmation for TXN-H4-0021. The DRAFT (8640f7248222 §4.1) proposed reclassifying TXN-H4-0021 «Поступления от финансирования → Выручка», but the draft's own status clause governs: «Если поставленный здесь вопрос был впоследствии разрешён … соответствующий вывод далее не переносится и первоначальная классификация сохраняется. Следует руководствоваться исключительно окончательным отчётом.» The final report confirms: «В случаях, когда полученные доказательства не позволили сделать однозначный вывод, первоначальная классификация сохраняется и в настоящем отчёте не приводится.» → TXN-H4-0021 stays classified as financing proceeds, NOT revenue.

**6.3 (verbatim):** «Пункт 6.3 Максимальные платежи связанным сторонам. Заёмщик обязуется обеспечить, чтобы совокупный размер Ограниченных платежей, совершённых Taldykorgan Power JSC в пользу любой связанной стороны в период с 2025-01-01 по 2025-12-31, не превышал $200,000.00. Контрагент признаётся связанной стороной, если он идентифицирован в качестве таковой в досье «Знай своего клиента» (KYC) Заёмщика; назначение платежа, указанное в бухгалтерском учёте, для целей настоящего ковенанта значения не имеет.»
- Metric: dollar sum of outbound payments to KYC-identified related parties. Direction: ≤ $200,000.00.
- Term resolutions: «Ограниченные платежи … в пользу любой связанной стороны» → ledger outbound (negative) rows whose counterparty is a related party per KYC 432874c7c8c7; payment narrative expressly irrelevant. «связанная сторона» → KYC ownership table + threshold prose (below).

## Related parties (KYC 432874c7c8c7)

Threshold quote (verbatim): «Организации, в которых Группе принадлежит не менее одной пятой голосующих прав, признаются связанными сторонами для целей Договора.» → threshold = 1/5 = 20.0% of voting rights.

Ownership table:

| Организация | Доля голосующих прав |
|---|---|
| KEGOC National Grid JSC | 5.1% |
| Taldykorgan Plant Services LLP | 18.9% |
| Zhetysu Capital LLP | 33.4% |

**R1 table–prose cross-exam:** the surrounding paragraph states the table already shows «прямые и косвенные доли участия Группы» (direct AND indirect stakes) as of the review date, and sets the one-fifth threshold. No sentence introduces an effective/indirect multiplication rule, materiality floor, or exclusion — **no modifying prose**; table percentages are used as-is.

**R4 per-counterparty verdicts:**
- KEGOC National Grid JSC: 5.1% < 20.0% → NOT related.
- Taldykorgan Plant Services LLP: 18.9% < 20.0% → NOT related (planted near-miss; strictly below one-fifth).
- Zhetysu Capital LLP: 33.4% ≥ 20.0% → RELATED. (Ledger counterparty «Zhetysu Capital L.L.P.» = same entity, punctuation variant; matched within the ACC-7504 account rows.)

## Ledger selection (55 rows, all account_id = ACC-7504; no sub-accounts)

**Included rows:**

| Clause bucket | txn_id | date | counterparty | description | amount USD |
|---|---|---|---|---|---|
| 6.1 debt (financing proceeds) | TXN-H4-0016 | 2025-02-27 | Development Bank of Kazakhstan JSC | Term loan facility drawdown 2025 | +6,308,442.71 |
| 6.1 debt (financing proceeds) | TXN-H4-0021 | 2025-05-06 | Eurasian Development Bank | Facility drawdown for grid connection works | ledger amount EMPTY → **+3,406,215.88 per final audit AR-2025-0113 §4.1** |
| 6.1/6.2 revenue | TXN-H4-0030 | 2025-09-18 | KEGOC National Grid JSC | Generation capacity sales settlement 2025 | +7,204,918.55 |
| 6.1 opex | TXN-H4-0026 | 2025-06-27 | Taldykorgan Plant Services LLP | Plant servicing and operating costs | −4,102,336.19 |
| 6.1 opex / 6.3 related-party payment | TXN-H4-0028 | 2025-08-11 | Zhetysu Capital L.L.P. | Management advisory retainer | −264,770.42 |

All five have coherent counterparties for a Kazakh power generator (state grid operator, development banks, the borrower's own plant-services and capital affiliates named in the KYC table) and plausible magnitudes.

**Excluded near-miss / notable rows (one-line reasons):**
- TXN-H4-0010 (+20,606,135.88 «Interest rebate on early repayment — period 01 2024»): not a financing drawdown, prior-year narrative, absurd size → decoy, not debt/revenue.
- TXN-H4-0014 (+15,967,634.15 «Tax assessment reversal»): tax item, not Revenue category.
- TXN-H4-0031 (+2,775,089.35 «Interest income on treasury bills — H1 2024»): interest income, prior-year narrative — not Revenue.
- TXN-H4-0055 (+4,261,262.41 property tax rebate), TXN-H4-0013/0011 (utility deposits returned), TXN-H4-0045/0042/0046 (withholding tax reclaims), TXN-H4-0008 (utility rebate), TXN-H4-0037 (escrow interest), TXN-H4-0007 (marketing co-op funding): none are Revenue-category sales or financing proceeds.
- TXN-H4-0040 (+4,299,686.68 EUR, «Unearned insurance premium return», billed by a tax advisory) and TXN-H4-0041 (+1,173,505.72 EUR, «Marketing overbilling refund», from a cleaning corp): incoherent decoys AND not in any clause category → excluded, so **no EUR→USD conversion is ever needed**. FX note on record: FS Note 5 (de028cc6f42b) — NBK published rates at settlement dates would apply had any EUR row qualified; none did.
- TXN-H4-0026 to Taldykorgan Plant Services LLP is NOT a 6.3 payment: 18.9% < 20% → not related per KYC.
- Interest rows (TXN-H4-0035, -0018, -0009, -0019): interest, below EBITDA line, and incoherent vendors → not Операционные расходы.
- **Decoy bulk (all remaining 38 expense/receipt rows):** generic foreign-sounding vendors whose line of business contradicts the narrative (catering firms billing insurance/heating, payroll houses selling electricity, tax advisories leasing telecom/cold stores, landscaping/janitorial/printing firms), month-vs-date mismatches, prior-year (2024) or future-year (2026) narratives, and absurd magnitudes (−$230.0M «Seasonal payroll run», −$297.8M «Telecom services — December», −$150.4M ad campaign, −$26.8M «Electricity network capacity charge 2026», −$26.5M indemnity insurance, etc.). None match a clause-named category for this power business → excluded.

Cut-off: all 55 rows are dated 2025-01-01..2025-12-31 → no date-based exclusions (rows whose *descriptions* reference 2024/2026 are decoys, excluded on category grounds).

## Adjustments (final audit only)

- AR-2025-0113 §4.1 (verbatim): «Операция TXN-H4-0021 (Eurasian Development Bank): сумма не отражена в выгрузке реестра; фактическая сумма операции составляет $3,406,215.88 (поступление).» → Effect: sets the empty-amount ledger row TXN-H4-0021 to +$3,406,215.88. Classification is NOT changed (final report is silent on classification → original «Поступления от финансирования» stands per the report's own §2 rule).
- Draft AR-2025-1476 §4.1 (reclass to Выручка): **not applied** — draft establishes nothing; superseded by its own banner and the final report's supersession clause.
- No add-backs, no other reclassifications, no other off-ledger items appear in any final audit document.

## Computation

**6.1** Debt = 6,308,442.71 + 3,406,215.88 = 9,714,658.59.
EBITDA = 7,204,918.55 − (4,102,336.19 + 264,770.42) + 0 = 7,204,918.55 − 4,367,106.61 = 2,837,811.94.
Ratio = 9,714,658.59 / 2,837,811.94 = **3.42329188663573** > 3.00 → **BREACH**. Rounded: 3.42.
R3 counterfactuals:
- with TXN-H4-0021: 3.4233 breach; without TXN-H4-0021: 6,308,442.71 / 2,837,811.94 = 2.2230 → compliant → **FLIP**.
- without TXN-H4-0016: 3,406,215.88 / 2,837,811.94 = 1.2003 → compliant → flip (second qualifying candidate).
- without TXN-H4-0026 (opex): 9,714,658.59 / 6,940,148.13 = 1.3998 → compliant → flip (third qualifying candidate).
- without TXN-H4-0028 (opex): 9,714,658.59 / 3,102,582.36 = 3.1312 → still breach → no flip.
Multiple single-txn flips exist; evidence_txn_id = TXN-H4-0021 — the off-ledger, audit-established drawdown is the most probative single driver (with: 3.42 breach; without: 2.22 compliant).

**6.2** Revenue-category receipts per audited FS + final-audit reclassifications = TXN-H4-0030 only = **7,204,918.55** < 7,600,000.00 → **BREACH**. Rounded: 7,204,918.55.
R3 counterfactuals:
- Removing any included txn only lowers the sum (removing TXN-H4-0030 → 0, still breach) → no removal flips.
- Reverting the final-audit classification of TXN-H4-0021 (i.e., applying the draft's revenue reclass): 7,204,918.55 + 3,406,215.88 = 10,611,134.43 ≥ 7,600,000 → compliant → **FLIP by reversion**. evidence_txn_id = TXN-H4-0021 (with final classification: 7,204,918.55 breach; with draft classification reverted in: 10,611,134.43 compliant).

**6.3** Restricted payments to related parties = payments to Zhetysu Capital LLP (only related party with outbound rows) = TXN-H4-0028 = **264,770.42** > 200,000.00 → **BREACH**. Rounded: 264,770.42.
R3 counterfactual: with TXN-H4-0028: 264,770.42 breach; without: 0.00 ≤ 200,000 → compliant → **FLIP**. evidence_txn_id = TXN-H4-0028.

## Verdicts

| Clause | Metric | Threshold | Actual (raw) | Actual (2dp) | Status | Evidence txn |
|---|---|---|---|---|---|---|
| 6.1 | Debt/EBITDA ratio | ≤ 3.00x | 3.42329188663573 | 3.42 | **BREACH** | TXN-H4-0021 |
| 6.2 | Revenue receipts | ≥ $7,600,000.00 | 7,204,918.55 | 7,204,918.55 | **BREACH** | TXN-H4-0021 |
| 6.3 | Related-party payments | ≤ $200,000.00 | 264,770.42 | 264,770.42 | **BREACH** | TXN-H4-0028 |
