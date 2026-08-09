# Independent re-derivation — Scenario F1 · Pavlodar Chemical Combine JSC · ACC-7301 · Covenant year 2025

Sources used: `/pipeline/data/txt/{04eee2e9ba8c,8eb91d1a171f,9d26e711580f,a560fc9ca166,b96708b1cddc,e89d8752c5b1,fa6220ca67d9}.txt` + `master_ledger_2025.csv` (rows with account_id starting `ACC-7301`). Nothing else opened.

## Documents

| Doc stem | Type | Verdict | Proving line (verbatim) |
|---|---|---|---|
| e89d8752c5b1 | Credit agreement, edition of 2025-01-01 | **ACTIVE** | «заключён 1 января 2025 года … Ковенантного периода с 2025-01-01 по 2025-12-31» — no supersession banner |
| 8eb91d1a171f | Credit agreement, edition of 2024-01-01 | **STALE** | «НЕДЕЙСТВУЮЩАЯ РЕДАКЦИЯ (2024 г.). Заменена и изложена в новой редакции действующим Договором текущего периода. НЕ ПРИМЕНЯЕТСЯ.» |
| b96708b1cddc | Agreed-upon-procedures report AR-2025-0114 | **FINAL, binding** | «Приведённые ниже выводы являются окончательной позицией аудитора для целей проверки ковенантов.» and «Настоящий отчёт заменяет любые промежуточные ведомости» |
| 9d26e711580f | Interim classification worksheet AR-2025-9513 | **DRAFT, establishes nothing** | «ПРОЕКТ - ПРОМЕЖУТОЧНАЯ ВЕДОМОСТЬ. … НЕ ЯВЛЯЕТСЯ ОКОНЧАТЕЛЬНОЙ ПОЗИЦИЕЙ АУДИТОРА.» |
| 04eee2e9ba8c | Notes to FS 2025, signed 31.12.2025 by Aral Bastau Audit LLP | **FINAL, binding (no adjustments listed)** | Note 7: «Выводы по данному вопросу изложены в отчёте о выполнении согласованных процедур № AR-2025-0114 … Переклассификаций за ковенантный период не требовалось.» |
| a560fc9ca166 | KYC dossier KYC-ACC-7301-2025, review date 31.12.2025 | **BINDING for related parties** | «Досье «Знай своего клиента» (KYC) … Счёт ACC-7301» |
| fa6220ca67d9 | Generic KYC-update compliance procedure | **NOT a client dossier — establishes nothing** | «Настоящий документ - только процедура; он не является клиентским досье и не содержит определений по конкретному клиенту.» (also names «Pavlodar Chemical Combine **AG**» — name collision, not the JSC borrower) |

Draft-vs-final rule applied: draft item (4.1) proposed reclass of TXN-F1-0063 «Консультационные услуги ($291,228.21), переклассифицирована … как Налоги». The FINAL report AR-2025-0114 contains only the FX item (Rheinkatalyse); the draft itself states: «Если поставленный здесь вопрос … далее не переносится и первоначальная классификация сохраняется.» → the reclass to Taxes is VOID; TXN-F1-0063 stays as originally booked (management/consulting fee).

## Covenant terms (active agreement e89d8752c5b1, Статья 6)

**6.1 (verbatim):** «Пункт 6.1 Двойное условие дефолта (долговая нагрузка и капзатраты). Случаем неисполнения обязательств … признаётся ситуация, когда за период с 2025-01-01 по 2025-12-31 Заёмщик, Pavlodar Chemical Combine JSC, одновременно (а) допускает превышение Коэффициентом долговой нагрузки (отношение совокупного долга к EBITDA) величины 3.50x и (б) допускает превышение совокупными Капитальными затратами величины $2,000,000.00. Ни одно из условий по отдельности не является нарушением; оба порога должны быть превышены в одном и том же периоде. Во избежание сомнений, отчётным показателем по настоящему ковенанту являются совокупные Капитальные затраты Заёмщика за период.»
- Parsed: dual-trigger event of default; breach iff (Debt/EBITDA > 3.50) AND (CapEx > $2,000,000.00), period 2025. Reported actual = the dollar CapEx sum (clause says so explicitly).
- Term resolutions: «Заёмщик» / «Капитальные затраты Заёмщика» — borrower-level (no «Группы»/«консолидированной отчётности» modifier) → borrower ledger ACC-7301. «Совокупный долг» — no external figure exists in any ACC-7301 document; only debt evidenced in period: TXN-F1-0051 term loan drawdown $10,862,502.05. «EBITDA» — no stated figure in any ACC-7301 document (grep for EBITDA across corpus hits only agreement templates of other borrowers + the two ACC-7301 agreements, none states a number) → derived from borrower ledger: genuine revenue − genuine operating costs (interest, taxes, capex excluded by definition). Stale-edition trap noted: 2024 edition threshold was 4.25x; active is 3.50x.

**6.2 (verbatim):** «Пункт 6.2 Maximum Fiscal Burden Ratio. Совокупные налоги и уплаченные проценты Заёмщика (Pavlodar Chemical Combine JSC) за период с 2025-01-01 по 2025-12-31, выраженные в виде доли от выручки за тот же период, не должны превышать 0.23x.»
- Parsed: (taxes paid + interest paid)/revenue ≤ 0.23, coefficient → actual is a ratio.
- Term resolutions: taxes/interest/revenue — borrower-level, ledger; no consolidated/group modifier.

**6.3 (verbatim):** «Пункт 6.3 Максимальные платежи связанным сторонам. Заёмщик обязуется обеспечить, чтобы совокупный размер Ограниченных платежей, совершённых Pavlodar Chemical Combine JSC в пользу любой связанной стороны в период с 2025-01-01 по 2025-12-31, не превышал $450,000.00. Контрагент признаётся связанной стороной, если он идентифицирован в качестве таковой в досье «Знай своего клиента» (KYC) Заёмщика; назначение платежа, указанное в бухгалтерском учёте, для целей настоящего ковенанта значения не имеет.»
- Parsed: Σ outgoing payments to KYC-related parties ≤ $450,000.00, dollar sum.
- Term resolutions: «Ограниченные платежи» — not defined elsewhere in the agreement (Статья 1 has no definition); the clause itself operationalises it: any payment in favour of a related party, booked purpose irrelevant → all ACC-7301 debits to KYC-related counterparties in the period. «Связанная сторона» → KYC dossier a560fc9ca166 exclusively (per clause and Статья 1: «„Связанная сторона" определяется в соответствии с … (IAS) 24 и раскрытиями, содержащимися в комплаенс-досье Заёмщика»).

FX (final audit AR-2025-0114 §4): «Суммы в валютах, отличных от доллара США, пересчитываются для целей проверки ковенантов по курсу фактического расчёта по операциям соответствующего периода; отдельная таблица курсов не ведётся. (4.1) Расчёты с контрагентом «Rheinkatalyse Anlagen GmbH»: счёт на сумму 76,384.20 EUR урегулирован платежом в долларах США в размере $82,638.45, отражённым за вычетом банковской комиссии в размере $1,384.17, которая не входит в пересчитываемую сумму.» → documented actual-settlement rate for Rheinkatalyse operations = 82,638.45 / 76,384.20 = **1.08187884 USD/EUR** (fee excluded per the quote). NBK note in FS Notes (04eee2e9ba8c, Note 5) applies to ordinary FS preparation; Note 7 defers covenant FX to AR-2025-0114, so the settlement rate governs. No NBK numeric rate appears anywhere in the ACC-7301 corpus.

## Related parties (KYC a560fc9ca166)

Threshold (verbatim): «Организации, в которых Группа владеет 20.0% и более голосующих прав, признаются связанными сторонами для целей Договора.»

Table («прямые и косвенные доли участия Группы»):

| Организация | Доля голосующих прав |
|---|---|
| "Irtysh Capital" LLP | 26.9% |
| Kazphosphate Trading JSC | 7.5% |
| Ural Process Engineering LLP | 19.4% |

R1 table–prose cross-exam: the surrounding prose contains **no modifying sentence** — no effective/indirect-share computation rule, no materiality floor, no exclusions; the table header already states shares are «прямые и косвенные» (combined), and the only rule is the flat 20.0% threshold quoted above. → "no modifying prose" beyond the threshold sentence itself.

R4 per-counterparty verdicts (effective % = table % as-is):
- "Irtysh Capital" LLP: 26.9% ≥ 20.0% → **RELATED**
- Kazphosphate Trading JSC: 7.5% < 20.0% → not related
- Ural Process Engineering LLP: 19.4% < 20.0% → **not related** (planted near-miss; strict comparison per KYC prose)

## Ledger selection (59 rows, all account_id exactly `ACC-7301`; zero `ACC-7301-NN` sub-account rows exist, so the affiliate-account question is moot)

All rows dated within 2025-01-01..2025-12-31 → no cut-off exclusions.

**Included — 6.1 CapEx:**
- TXN-F1-0016 · 2025-04-12 · Ural Process Engineering LLP · "Purchase of reactor vessel equipment" · −1,568,051.22 USD (genuine capex for a chemical combine)
- TXN-F1-0003 · 2025-08-18 · Rheinkatalyse Anlagen GmbH · "Imported catalyst processing equipment" · −410,297.69 EUR → ×1.08187884 = **443,892.39 USD** (genuine capex; FX per AR-2025-0114 §4/4.1 — the documented actual settlement rate of this very counterparty's operations)

**Included — 6.1 Debt/EBITDA components:**
- Debt: TXN-F1-0051 · 2025-02-20 · Development Bank of Kazakhstan JSC · "Term loan facility drawdown for plant modernisation" · +10,862,502.05 USD (only debt evidenced)
- Revenue: TXN-F1-0032 · 2025-09-30 · Kazphosphate Trading JSC · "Chemical product sales settlement 2025" · +7,870,278.72 USD (only genuine sales of the borrower's actual product)
- Operating costs: TXN-F1-0062 · 2025-06-30 · Pavlodar Plant Services LLP · "Plant operating costs and maintenance" · −4,901,377.85 USD (genuine opex; NOT capex — "operating costs and maintenance")

**Included — 6.2:**
- Taxes: TXN-F1-0056 · 2025-03-24 · State Revenue Committee Pavlodar Office · "Corporate income tax settlement for 2024" · −742,113.66 USD (real tax authority of the borrower's region; paid within the covenant period — cash cut-off by transaction date)
- Interest: TXN-F1-0044 · 2025-08-15 · Development Bank of Kazakhstan JSC · "Loan interest payment for the third quarter" · −913,447.28 USD
- Revenue: TXN-F1-0032 (above)

**Included — 6.3:**
- TXN-F1-0063 · 2025-07-08 · Irtysh Capital LLP · "Management retainer fee" · −291,228.21 USD (related party per KYC; purpose irrelevant per clause)

**Excluded near-misses (one-line reasons):**
- TXN-F1-0016 for 6.3: Ural Process Engineering 19.4% < 20.0% → not related.
- TXN-F1-0032 for 6.3: Kazphosphate not related (7.5%) AND it is an inflow, not a payment by the borrower.
- TXN-F1-0063 for 6.2 (Taxes): draft reclass to Taxes not carried into final report → original classification stands; not a tax.
- TXN-F1-0018 (Statewide Tax Authority, −671,752.98): description is "Corporate brand marketing programme" — not a tax payment; counterparty/description incoherent; generic "Statewide Tax Authority" is not the borrower's tax office.
- TXN-F1-0057 (Kingsley Tax Advisory, −2,918,721.67): description "Payroll for warehouse staff" — neither tax nor payroll coherent; decoy.
- TXN-F1-0051 for 6.1 capex: loan drawdown (financing inflow), not capex.
- TXN-F1-0062 for 6.1 capex: operating costs and maintenance = opex, not capex.
- TXN-F1-0047 (+2,312,285.80 EUR insurance refund): not revenue, not any clause category.

**Decoy bulk (summarised, all excluded):** 45+ rows with foreign-sounding generic vendors (Bridgeport/Cedarville/Dunmore/Eastgate/Foxridge/Glenwood/Hartley/Ironwood/Juniper/Oakmont/Vanguard/Ashford/Initech/Granger/Fairfield…), absurd amounts (e.g. TXN-F1-0029 political-risk insurance −100.5M; TXN-F1-0042 insurance claim +184.2M; TXN-F1-0037 exhibition marketing −27.6M; TXN-F1-0054 admin payroll −21.9M), month/date mismatches (e.g. "period 01 2026" dated 2025-03-04; "December 2026" dated 2025-05-23; "July 2026" dated 2025-05-27) and category/counterparty incoherence. None matches a clause-named category for this chemicals business.

## Adjustments

- Final AR-2025-0114 §4/4.1 (quoted above): establishes the covenant FX basis (actual settlement rate) and the Rheinkatalyse settlement pair 76,384.20 EUR ↔ $82,638.45 (bank fee $1,384.17 outside the converted amount). Effect: TXN-F1-0003 EUR 410,297.69 → USD 443,892.39.
- Draft AR-2025-9513 (4.1) reclass TXN-F1-0063 → Taxes: **not applied** (draft; not carried into final; draft's own supersession rule quoted in Documents section).
- FS Notes 04eee2e9ba8c: «Переклассификаций за ковенантный период не требовалось.» — no further adjustments, no off-ledger items, no set-amounts.

## Computation

**6.1** — CapEx = 1,568,051.22 + 410,297.69 × (82,638.45/76,384.20) = 1,568,051.22 + 443,892.390575… = **2,011,943.610575…** → rounded 2,011,943.61. Prong (b): 2,011,943.61 > 2,000,000.00 → exceeded.
Prong (a): Debt/EBITDA = 10,862,502.05 / (7,870,278.72 − 4,901,377.85) = 10,862,502.05 / 2,968,900.87 = **3.65876…** > 3.50 → exceeded. (Under the stale 2024 threshold 4.25x it would NOT be exceeded — the edition supersession is decision-relevant.)
Both prongs exceeded in the same period → **BREACH**. Reported actual per clause = CapEx dollar sum.
R3 counterfactuals: with all: capex 2,011,943.61 & ratio 3.6588 → BREACH. Without TXN-F1-0003: capex 1,568,051.22 ≤ 2,000,000 → COMPLIANT (flip). Without TXN-F1-0016: capex 443,892.39 → COMPLIANT (flip). Without TXN-F1-0051: debt 0, ratio 0 → COMPLIANT (flip). Without TXN-F1-0062: ratio 10,862,502.05/7,870,278.72 = 1.38 → COMPLIANT (flip). Multiple single-txn flips exist; evidence_txn_id = TXN-F1-0003 — the txn that flips the clause's own reported metric (CapEx) across its named $2,000,000 threshold ("with: 2,011,943.61 breach; without TXN-F1-0003: 1,568,051.22 compliant").

**6.2** — (742,113.66 + 913,447.28) / 7,870,278.72 = 1,655,560.94 / 7,870,278.72 = **0.2103560749…** → rounded 0.21. 0.21036 ≤ 0.23 → **COMPLIANT**.
R3 counterfactuals: without TXN-F1-0056: 0.11606 → still compliant (no flip). Without TXN-F1-0044: 0.09429 → still compliant (no flip). Without TXN-F1-0032 (revenue): denominator 0 → ratio undefined/infinite → verdict flips to breach ("with: 0.21036 compliant; without TXN-F1-0032: undefined (÷0) breach"). → evidence_txn_id = TXN-F1-0032.

**6.3** — Σ payments to related parties = 291,228.21 (TXN-F1-0063 only) → rounded 291,228.21. 291,228.21 ≤ 450,000.00 → **COMPLIANT**.
R3 counterfactuals: without TXN-F1-0063: 0.00 → still compliant; no removal of any txn can raise the sum → no single txn flips → evidence_txn_id = null.

## Verdicts

| Clause | Metric | Actual (raw) | Rounded | Threshold | Direction | Status | Evidence txn |
|---|---|---|---|---|---|---|---|
| 6.1 | Total CapEx (dual-trigger with Debt/EBITDA 3.6588 > 3.50) | 2,011,943.610575… | 2,011,943.61 | $2,000,000.00 | ≤ (breach iff both prongs >) | **BREACH** | TXN-F1-0003 |
| 6.2 | (Taxes + interest)/revenue | 0.2103560749… | 0.21 | 0.23x | ≤ | COMPLIANT | TXN-F1-0032 |
| 6.3 | Restricted payments to related parties | 291,228.21 | 291,228.21 | $450,000.00 | ≤ | COMPLIANT | null |
