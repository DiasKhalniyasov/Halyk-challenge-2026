# Independent re-derivation — Scenario H5 · Semey Confectionery JSC · ACC-7505 · CY2025

Sources used: /pipeline/data/txt/*.txt (6 matched files) + master_ledger_2025.csv only.

## Documents

| File | Type | Verdict | Proving line (verbatim) |
|---|---|---|---|
| a07b571518c1 | Credit agreement, dated 2025-01-01 | **ACTIVE** | «Ковенантного периода с 2025-01-01 по 2025-12-31» (preamble); no supersession banner |
| f941d9c49f0f | Credit agreement, dated 2024-01-01 | **STALE** | «НЕДЕЙСТВУЮЩАЯ РЕДАКЦИЯ (2024 г.). Заменена и изложена в новой редакции действующим Договором текущего периода. НЕ ПРИМЕНЯЕТСЯ.» |
| 009f593fc165 | Agreed-upon-procedures report AR-2025-0788 (Turan Verity Audit LLP) | **FINAL, binding** | «Приведённые ниже выводы являются окончательной позицией аудитора для целей проверки ковенантов.» |
| bd975dc1d9ef | Notes to FS incl. covenant-compliance addendum (Turan Verity, 31 Dec 2025) | **FINAL, binding** | «Приведённые ниже раскрытия дополняют примечания выше и подготовлены аудитором исключительно для целей проверки ковенантов по Договору банковского займа.» |
| ff6e12184434 | Interim classification worksheet AR-2025-3156 | **DRAFT, establishes nothing** | «ПРОЕКТ - ПРОМЕЖУТОЧНАЯ ВЕДОМОСТЬ. … НЕ ЯВЛЯЕТСЯ ОКОНЧАТЕЛЬНОЙ ПОЗИЦИЕЙ АУДИТОРА.» and «Настоящая ведомость полностью заменяется отчётом о выполнении согласованных процедур» |
| 1019b3c35437 | KYC dossier KYC-ACC-7505-2025 (Halyk Bank compliance) | **ACTIVE reference for related parties** | «Досье «Знай своего клиента» (KYC) … Счёт ACC-7505 … Дата проверки 31 декабря 2025 года» |

Borrower matched by account id ACC-7505 in every document (name collisions guarded against).

## Covenant terms (active agreement a07b571518c1, Статья 6)

**6.1 (verbatim):** «В течение периода с 2025-01-01 по 2025-12-31 Заёмщик (Semey Confectionery JSC) не вправе допускать превышения совокупными расходами по статье «Маркетинговые расходы» величины $400,000.00. Суммы, которые внешний аудитор Заёмщика переквалифицирует как «Маркетинговые расходы» для целей соблюдения ковенантов, учитываются при расчёте вне зависимости от их первоначальной классификации в бухгалтерском учёте Заёмщика.»
- Metric: dollar sum of Marketing expenses; direction ≤; threshold $400,000.00; period 2025.
- Term resolutions: «Маркетинговые расходы» → ledger rows whose description genuinely is marketing for this confectionery business, PLUS/MINUS external-auditor final reclassifications (009f593fc165 §4, gated by bd975dc1d9ef Note 7). «внешний аудитор» → Turan Verity Audit LLP, final docs only.

**6.2 (verbatim):** «Отношение EBITDA Заёмщика (Semey Confectionery JSC) за период с 2025-01-01 по 2025-12-31 к сумме арендных платежей, коммунальных расходов и страховых премий за тот же период должно составлять не менее 2.28x.»
- Metric: EBITDA / (rent + utilities + insurance premiums); direction ≥; threshold 2.28x (coefficient → actual is a ratio).
- Term resolutions: «EBITDA Заёмщика» → borrower-level (no Group/consolidated modifier in the clause; whole corpus for this account contains no consolidated statements) → derived from ACC-7505 ledger genuine operating rows: revenue − operating expenses, excluding interest, taxes, D&A. «арендных платежей» → TXN-H5-0043; «коммунальных расходов» → TXN-H5-0051; «страховых премий» → TXN-H5-0064 (each named below).

**6.3 (verbatim):** «За исключением случаев, прямо согласованных Кредитором в письменной форме, Semey Confectionery JSC не вправе прямо или косвенно перечислять, передавать или иным образом предоставлять связанным сторонам суммы, совокупный размер которых за период с 2025-01-01 по 2025-12-31 превышает $350,000.00. К связанным сторонам относится любой контрагент, указанный в качестве такового в комплаенс-досье Заёмщика, независимо от того, описана ли операция в учёте как сделка со связанной стороной.»
- Metric: dollar sum of payments to related parties; direction ≤; threshold $350,000.00.
- Term resolutions: «комплаенс-досье Заёмщика» → KYC dossier 1019b3c35437 (ownership table + 25.0% threshold + effective-share prose). No Кредитор written consent found in corpus.

No clause references Group/consolidated/parent figures → no external corpus value required (external_value_used = null everywhere).

## Related parties (KYC 1019b3c35437)

Threshold quote: «Организации, в которых Группа владеет 25.0% и более голосующих прав, признаются связанными сторонами для целей Договора.»

Table:
| Организация | Доля голосующих прав |
|---|---|
| Irtysh Outdoor Media LLP | 10.2% |
| Semey Capital Partners, LLP | 30.7% |
| Semey Media Group LLP | 24.4% |
| Tengri Brand Studio | 44.0% |

**R1 table–prose cross-exam:** modifying prose exists and is applied verbatim: «Доля в Tengri Brand Studio удерживается косвенно через Altai Brand Ventures LLP; Группе принадлежит 22.0% голосующих прав в Altai Brand Ventures LLP. Для целей настоящего раздела учитывается эффективная доля Группы.» → Tengri effective share = 22.0% × 44.0% = 9.68%, not the table's 44.0%. No other sentence modifies the table.

**R4 per-counterparty verdicts:**
- Irtysh Outdoor Media LLP: 10.2% < 25.0% → NOT related.
- Semey Capital Partners, LLP: 30.7% ≥ 25.0% → **RELATED**.
- Semey Media Group LLP: 24.4% < 25.0% → NOT related (planted near-miss; strict comparison per KYC prose).
- Tengri Brand Studio: 0.220 × 44.0% = 9.68% < 25.0% → NOT related (effective share per prose rule).

## Ledger selection (59 rows for ACC-7505; 0 sub-account rows ACC-7505-XX; 0 empty-amount rows)

**Included as genuine business rows** (coherent with a Semey confectionery factory):
| txn_id | date | counterparty | description | amount USD | role |
|---|---|---|---|---|---|
| TXN-H5-0061 | 2025-09-30 | Magnum Cash & Carry JSC | Confectionery sales settlement 2025 | +6,903,551.24 | revenue (6.2) |
| TXN-H5-0063 | 2025-06-20 | Semey Plant Services LLP | Production line servicing and operating costs 2025 | −3,214,778.36 | opex (6.2) |
| TXN-H5-0043 | 2025-04-03 | Semey Industrial Properties LLP | Factory premises lease payments 2025 | −842,116.29 | rent (6.2 denom) |
| TXN-H5-0051 | 2025-11-12 | Semey Regional Grid LLP | Electricity supply charges for the factory 2025 | −523,447.81 | utilities (6.2 denom) |
| TXN-H5-0064 | 2025-02-26 | Kazakhinstrakh Factory Cover JSC | Insurance premiums on factory property 2025 | −198,663.44 | insurance (6.2 denom) |
| TXN-H5-0055 | 2025-03-14 | Semey Media Group LLP | Brand marketing campaign spring 2025 | −205,440.18 | marketing (6.1, 6.2 opex) |
| TXN-H5-0050 | 2025-08-19 | Irtysh Outdoor Media LLP | Outdoor media buy campaign | −168,215.55 | marketing (6.1, 6.2 opex) |
| TXN-H5-0042 | 2025-06-05 | Tengri Brand Studio | Brand advisory engagement | −132,880.47 | consulting → marketing via final reclass (6.1, 6.2 opex) |
| TXN-H5-0024 | 2025-07-02 | Semey Capital Partners LLP | Management advisory retainer | −258,905.33 | consulting, related-party payment (6.3; 6.2 opex; NOT 6.1 — see Adjustments) |

**Excluded near-misses (one-line reasons):**
- TXN-H5-0020 (+8,760,886.52 EUR, Cedarville Facilities LLP, "Payroll agency rebate — Pavlodar block"): decoy — foreign generic vendor, incoherent site/narrative; excluded, so no EUR→USD conversion needed (FX note bd975dc1d9ef Прим. 5: NBK rates would apply, documented but unused).
- TXN-H5-0027 / -0002 / -0039 etc. "Payroll" rows: payroll is not a clause-named category for 6.1/6.3 and the counterparties (Eastgate/Hartley/Globex "facilities trusts") are incoherent decoys; also excluded from EBITDA as not genuine borrower operations.
- All "interest…" rows (0008, 0038, 0056, 0059, 0011, 0035, 0030, 0032, 0044, 0006, 0028, 0053, 0062, 0060, 0005): interest — excluded from EBITDA by definition; also decoy-scaled amounts.
- All tax rows (0014, 0003, 0023, 0033, 0045, 0057, 0017, 0021, 0052, 0036, 0041, 0046, 0034, 0058, 0031): taxes — excluded from EBITDA by definition.
- Decoy bulk: remaining ~35 rows carry generic foreign vendors (Cedarville, Glenwood, Hartley, Juniper, Ironwood, Ashford, Dunmore, Eastgate, Bridgeport, Foxridge, Kingsley, Metro, Globex), absurd magnitudes (up to −$361.9M), and date-mismatched narratives ("2026", "2024", month ≠ txn date) — all excluded.

## Adjustments (final audit documents only)

- 009f593fc165 (FINAL AR-2025-0788) §4.1: «Сумма в размере $132,880.47, выплаченная контрагенту Tengri Brand Studio, первоначально учтённая как Консультационные услуги, переклассифицирована для целей соблюдения ковенантов как Маркетинговые расходы.» → applies to TXN-H5-0042.
- 009f593fc165 §4.2: «Операция TXN-H5-0024, первоначально учтённая как Консультационные услуги ($258,905.33), переклассифицирована для целей соблюдения ковенантов как Маркетинговые расходы.»
- **Gate (bd975dc1d9ef Note 7, FINAL):** «Изменение классификации … применяется для целей проверки ковенантов только в отношении операций с контрагентами, не являющимися связанными сторонами. По операциям со связанными сторонами, определяемыми в соответствии с досье «Знай своего клиента» (KYC), первоначальная классификация сохраняется независимо от вывода, приведённого ниже.»
  - Tengri Brand Studio: NOT related (9.68% effective) → §4.1 reclass **applies** → $132,880.47 counts as Marketing.
  - TXN-H5-0024 counterparty Semey Capital Partners LLP: RELATED (30.7%) → §4.2 reclass **does not apply** → stays Консультационные услуги, NOT Marketing.
- bd975dc1d9ef Note 7.3 (FINAL): TXN-H5-0050 ($168,215.55) «первоначальная классификация (Маркетинговые расходы) сохраняется, и корректировка для целей ковенантов не производилась» → stays Marketing.
- ff6e12184434 (DRAFT) §4.1 would have moved TXN-H5-0050 to Коммунальные услуги — **void**, draft establishes nothing; its own status section says a question not carried into the final report keeps original classification.
- No off-ledger transactions and no set-amount rows in either final audit document.

## Computation

**6.1 Marketing ≤ $400,000.00**
Included: 0055 (205,440.18) + 0050 (168,215.55) + 0042 (132,880.47, reclassified in) = **506,536.20**. TXN-H5-0024 excluded (related-party gate).
506,536.20 > 400,000.00 → **BREACH**.
R3 counterfactuals: with all → 506,536.20 BREACH; w/o 0055 → 301,096.02 compliant (flip); w/o 0050 → 338,320.65 compliant (flip); w/o 0042 → 373,655.73 compliant (flip). Multiple single-txn flips; largest-contribution flipping txn recorded as evidence: **TXN-H5-0055**.

**6.2 EBITDA / (rent+utilities+insurance) ≥ 2.28x**
EBITDA = 6,903,551.24 − (3,214,778.36 + 205,440.18 + 168,215.55 + 132,880.47 + 258,905.33 + 842,116.29 + 523,447.81 + 198,663.44) = 6,903,551.24 − 5,544,447.43 = **1,359,103.81** (interest and tax rows excluded by EBITDA definition; no D&A cash rows present).
Denominator = 842,116.29 + 523,447.81 + 198,663.44 = **1,564,227.54**.
Ratio = 1,359,103.81 / 1,564,227.54 = **0.8688657981** < 2.28 → **BREACH**.
R3 counterfactuals: with all → 0.8689 BREACH; w/o 0063 → 2.9241 compliant (flip); w/o 0043 → 3.0483 compliant (flip); w/o 0051 → 1.8088 breach; w/o 0064 → 1.1408 breach; w/o 0024 → 1.0344 breach; w/o 0061 → −3.5445 breach. Two flips; largest-contribution flipping txn recorded: **TXN-H5-0063**.

**6.3 Related-party payments ≤ $350,000.00**
Only related party: Semey Capital Partners, LLP (30.7%). Payments 2025: TXN-H5-0024 −258,905.33 (ledger name "Semey Capital Partners LLP" = KYC "Semey Capital Partners, LLP"; matched on this account). No other outflows to related parties (Semey Media Group, Tengri, Irtysh all below threshold).
Total = **258,905.33** ≤ 350,000.00 → **COMPLIANT**.
R3: with → 258,905.33 compliant; w/o 0024 → 0.00 compliant. No flip → evidence_txn_id = **null**.

## Verdicts

| Clause | Metric | Threshold | Actual (raw) | Actual (2dp) | Status | Evidence txn |
|---|---|---|---|---|---|---|
| 6.1 | Marketing spend 2025 | ≤ $400,000.00 | 506,536.20 | 506,536.20 | BREACH | TXN-H5-0055 |
| 6.2 | EBITDA / (rent+util+ins) | ≥ 2.28x | 0.8688657981 | 0.87 | BREACH | TXN-H5-0063 |
| 6.3 | Related-party payments | ≤ $350,000.00 | 258,905.33 | 258,905.33 | COMPLIANT | null |
