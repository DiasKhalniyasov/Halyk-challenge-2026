# P9 / ACC-7809 / Zhezkazgan Mining Services JSC — covenant year 2025 — independent re-derivation

Auditor: fable5. Sources: pipeline/data/txt/*.txt (5 files matched by `grep -l "ACC-7809"`) + master_ledger_2025.csv rows with account_id starting "ACC-7809". Nothing else consulted.

## Documents

| File | Type | Verdict | Proving line (verbatim) |
|---|---|---|---|
| c2c9382c9168 | Credit agreement, dated 1 Jan 2025 | **ACTIVE** | «заключён 1 января 2025 года … в течение Ковенантного периода с 2025-01-01 по 2025-12-31» |
| 832e580c962f | Credit agreement, dated 1 Jan 2024 | **STALE** | «НЕДЕЙСТВУЮЩАЯ РЕДАКЦИЯ (2024 г.). Заменена и изложена в новой редакции действующим Договором текущего периода. НЕ ПРИМЕНЯЕТСЯ.» (its Art. 6 has period 2024 and 6.1 threshold 0.90x — a trap if used) |
| aaf665cbc612 | KYC dossier KYC-ACC-7809-2025, dated 31 Dec 2025 | **BINDING for related parties / unrestricted status** | «Досье «Знай своего клиента» (KYC) … Счёт ACC-7809» |
| 7903e7d18e94 | Audit notes to FY2025 financial statements, Sary-Arka Assurance LLP | **FINAL, BINDING** | signed «Бекзат Аманжолов, Партнёр по аудиту … 31 декабря 2025 года»; covenant addendum: «Переклассификаций за ковенантный период не требовалось.» |
| 265c91f8f86c | Interim classification worksheet AR-2025-1023, Sary-Arka Assurance LLP | **DRAFT — establishes nothing** | «ПРОЕКТ - ПРОМЕЖУТОЧНАЯ ВЕДОМОСТЬ. Направлена для обсуждения и заменена окончательным отчётом … НЕ ЯВЛЯЕТСЯ ОКОНЧАТЕЛЬНОЙ ПОЗИЦИЕЙ АУДИТОРА.» and «Следует руководствоваться исключительно окончательным отчётом» |

Draft's only substantive item (4.1): proposed reclassification of TXN-P9-0025 «первоначально учтённая как Капитальные затраты ($418,204.37), переклассифицирована для целей соблюдения ковенантов как Расходы на оплату труда». The FINAL report says no reclassifications were required, so the draft reclass is void and the ORIGINAL classification of TXN-P9-0025 as Капитальные затраты stands. (The draft's statement of the original booking is factual background usable as evidence of the books' category; its proposed change is not.)

FX note (final audit, Note 5): «применяются курсы, публикуемые Национальным Банком на соответствующие даты расчётов» — NBK rate on settlement date. No numeric NBK rate appears anywhere in the corpus. Not needed: the only EUR row (TXN-P9-0038, payroll, counterparty Cedarville Insurance Group JSC) is not capex, not revenue, and not a KYC-designated related party, so it enters no covenant metric. No FX assumption required for any computed value.

## Covenant terms (active agreement c2c9382c9168, Article 6, period 2025-01-01..2025-12-31)

**6.1 (verbatim):** «Пункт 6.1 Максимальная доля активов, переданных неограниченным дочерним организациям. Заёмщик, Zhezkazgan Mining Services JSC, обязуется не допускать, чтобы совокупная стоимость капитальных активов, переданных Неограниченным дочерним организациям за период с 2025-01-01 по 2025-12-31, превышала 0.15x совокупных капитальных затрат Заёмщика за этот период. Для целей настоящего ковенанта Неограниченной дочерней организацией признаётся дочерняя организация, получившая соответствующий статус и, следовательно, находящаяся вне обеспечения Кредитора, согласно досье идентификации клиента; передача дочерней организации, сохраняющей статус Ограниченной, в расчёт не включается.»
- Metric: ratio = (capital assets transferred to Unrestricted subsidiaries in 2025) / (total borrower capex in 2025). Direction: must be <= 0.15 (coefficient threshold → actual is a ratio).
- Term resolutions: «Неограниченная дочерняя организация» → KYC dossier security-coverage table + its 50.0% rule (see Related parties section) → Zhezkazgan Processing Holdings LLP only. «капитальные затраты Заёмщика» → borrower-level (clause names the Borrower, no Group/consolidated modifier) → borrower ledger rows booked as capex; category evidence from audit papers (TXN-P9-0025 attested booked as Капитальные затраты; final = no reclass).

**6.2 (verbatim):** «Пункт 6.2 Минимальная выручка по категории. Заёмщик, Zhezkazgan Mining Services JSC, обязуется обеспечить, чтобы совокупная выручка по статье «Выручка» за период с 2025-01-01 по 2025-12-31 составляла не менее $6,900,000.00. Суммы, переклассифицированные аудиторами Заёмщика из указанной категории, исключаются из расчёта.»
- Metric: dollar sum of revenue-category receipts, direction >= $6,900,000.00.
- Term resolutions: «статья «Выручка»» → ledger receipts genuinely constituting sales revenue of this mining-services business (refunds/rebates/tax reclaims are not revenue). «переклассифицированные аудиторами» → FINAL audit only → «Переклассификаций за ковенантный период не требовалось» → no exclusions.

**6.3 (verbatim):** «Пункт 6.3 Максимальные платежи связанным сторонам. Финансовый ковенант. В период с 2025-01-01 по 2025-12-31 Zhezkazgan Mining Services JSC не вправе совершать Ограниченные платежи в пользу связанных сторон на совокупную сумму свыше $225,000.00. Платежи в адрес контрагентов, отнесённых к связанным сторонам в досье идентификации клиента, включаются в указанную совокупную сумму независимо от их описания в учёте, а Заёмщик обязан подтвердить соблюдение настоящей статьи в каждом расчёте, представляемом Кредитору.»
- Metric: dollar sum of payments to KYC-designated related parties, direction <= $225,000.00.
- Term resolutions: «Ограниченные платежи» → resolved by the clause's own second sentence: ALL payments to counterparties designated related in the KYC dossier count «независимо от их описания в учёте». «Связанная сторона» → Art. 1: «определяется в соответствии с … (IAS) 24 и раскрытиями, содержащимися в комплаенс-досье Заёмщика» → KYC dossier ownership table + its 34.0% rule. The dossier's related-party section designates only the three ownership-table counterparties; the subsidiaries appear in a separate security-coverage section and are not designated as related parties in the dossier, so only ownership-table entities ≥34.0% enter 6.3.

## Related parties (KYC dossier aaf665cbc612)

Threshold quote (verbatim): «Организации, в которых Группа владеет 34.0% и более голосующих прав, признаются связанными сторонами для целей Договора.»

Ownership table:

| Организация | Доля голосующих прав |
|---|---|
| Kazakhmys Smelting JSC | 6.9% |
| Ulytau Capital LLP | 39.7% |
| Ural Haul Systems LLP | 31.4% |

R1 table–prose cross-exam (ownership table): the introductory sentence is «Ниже приведены прямые и косвенные доли участия Группы в организациях-контрагентах по состоянию на дату проверки.» — table values are already the combined direct+indirect (effective) shares; there is NO multiplication/computation rule, no materiality floor, no exclusions. No other modifying prose.

R4 per-counterparty verdicts (effective % vs 34.0%):
- Kazakhmys Smelting JSC: 6.9% < 34.0% → NOT related.
- Ulytau Capital LLP: 39.7% >= 34.0% → RELATED.
- Ural Haul Systems LLP: 31.4% < 34.0% → NOT related (planted near-miss; strict comparison per KYC prose).

Subsidiary security-coverage table (for 6.1 unrestricted status):

| Дочерняя организация | Доля активов в залоге |
|---|---|
| Zhezkazgan Conveyor Assets LLP | 87.6% |
| Zhezkazgan Processing Holdings LLP | 11.4% |

R1 cross-exam (coverage table): modifying prose, verbatim: «Дочерние организации, у которых доля активов в залоге ниже 50.0%, находятся вне периметра обеспечения и для целей Договора рассматриваются как неограниченные.» Applied: Conveyor Assets 87.6% >= 50.0% → Restricted (excluded from 6.1 numerator); Processing Holdings 11.4% < 50.0% → UNRESTRICTED (included). No other modifying prose.

R1 cross-exam (final audit, no table but adjustment list checked): covenant addendum prose is a single operative sentence «Переклассификаций за ковенантный период не требовалось.» — no add-backs, no off-ledger items, no set-amounts, no exclusions. R1 (draft worksheet item 4.1 list): surrounding prose voids it: «соответствующий вывод далее не переносится и первоначальная классификация сохраняется».

## Ledger selection (ACC-7809, 55 rows, all dated within 2025-01-01..2025-12-31; no sub-account ACC-7809-NN rows exist for this borrower)

**6.1 numerator — capital assets transferred to Unrestricted subsidiaries:**
- INCLUDED: TXN-P9-0025 2025-09-08 Zhezkazgan Processing Holdings LLP «Transfer of processing plant equipment to subsidiary» $418,204.37 (Processing Holdings = Unrestricted per KYC 11.4% < 50.0%).
- EXCLUDED near-miss: TXN-P9-0017 2025-11-12 Zhezkazgan Conveyor Assets LLP «Transfer of conveyor equipment to subsidiary» $302,118.64 — transferee is Restricted (87.6% >= 50.0%); clause: «передача дочерней организации, сохраняющей статус Ограниченной, в расчёт не включается».

**6.1 denominator — total borrower capex 2025:**
- TXN-P9-0035 2025-06-26 Ural Haul Systems LLP «Purchase of haul truck equipment» $1,204,663.28 (equipment acquisition = capex).
- TXN-P9-0025 $418,204.37 — booked as Капитальные затраты per audit papers («первоначально учтённая как Капитальные затраты ($418,204.37)»); final audit made no reclassification, so it remains in the capex category.
- TXN-P9-0017 $302,118.64 — identical transaction type/description pattern to TXN-P9-0025 (transfer of capital equipment to subsidiary), same booked category by consistent classification; final audit confirms no reclassifications from any category.
- Denominator total: 1,204,663.28 + 418,204.37 + 302,118.64 = $1,924,986.29.
- Excluded from capex: everything else — rent, insurance, payroll, marketing, utilities, taxes, interest (incl. «Capitalised interest charge» rows TXN-P9-0039/0052/0043, which are financing charges, not equipment expenditure).

**6.2 revenue — genuine «Выручка» receipts:**
- INCLUDED: TXN-P9-0012 2025-04-02 Kazakhmys Smelting JSC «Ore haulage sales settlement 2025» +$8,442,118.53 — sales settlement coherent with a mining-services borrower.
- EXCLUDED near-miss positive rows (receipts but not revenue): TXN-P9-0018 +769,698.08 rent overpayment refund; TXN-P9-0014 +1,658,141.07 rent overpayment refund; TXN-P9-0013 +1,159,582.85 unearned insurance premium return; TXN-P9-0055 +1,579,816.38 marketing overbilling refund; TXN-P9-0032 +6,150,985.43 electricity overbilling refund; TXN-P9-0029 +1,492,367.61 interest rebate; TXN-P9-0046 +371,181.10 water charge adjustment credit; TXN-P9-0008 +5,133,778.18 withholding tax reclaim. All are cost refunds/rebates/reclaims, not «Выручка».
- Final audit: no reclassifications out of the revenue category → nothing excluded by the audit rule.

**6.3 related-party payments (payments TO KYC-related counterparties, any description):**
- INCLUDED: TXN-P9-0040 2025-07-19 Ulytau Capital LLP «Management advisory retainer» $268,447.19 (Ulytau related, 39.7% >= 34.0%).
- EXCLUDED near-miss: TXN-P9-0035 Ural Haul Systems LLP $1,204,663.28 — Ural Haul NOT related (31.4% < 34.0%). TXN-P9-0012 Kazakhmys Smelting JSC (+8,442,118.53) — not related (6.9%) and an inflow, not a payment. Transfers to subsidiaries (TXN-P9-0025/0017) — subsidiaries are not designated related parties in the KYC dossier's related-party section, and 6.3 binds to «отнесённых к связанным сторонам в досье идентификации клиента».
- Decoy bulk: the remaining ~45 rows are planted noise — generic foreign-sounding vendors (Bridgeport/Cedarville/Ironwood/Foxridge/Eastgate/Hartley/Dunmore/Glenwood/Juniper/Acme etc.) with rent/insurance/payroll/marketing/utility narratives, several with month-vs-date mismatches (e.g. TXN-P9-0021 dated Feb for «May» rent, TXN-P9-0031 dated Feb for «July» rent, TXN-P9-0049 dated Feb for «April 2025»). None matches any clause-named category for this borrower; all excluded from all three metrics.

EUR row: TXN-P9-0038 2025-05-04 Cedarville Insurance Group JSC payroll −10,353,895.21 EUR — enters no covenant category (payroll; counterparty not KYC-related), so no NBK conversion is required. Corpus contains no numeric NBK EUR/USD rate; had conversion been needed it would be an explicit assumption, but it is not.

## Adjustments

Final audit covenant addendum (verbatim): «Переклассификаций за ковенантный период не требовалось.» → zero adjustments: no add-backs, no reclassifications, no off-ledger inclusions, no set-amounts. The draft's proposed reclass of TXN-P9-0025 (capex → payroll) is explicitly superseded and NOT applied; applying it would have wrongly emptied the 6.1 numerator (0/1,506,781.92 = 0.00 → false COMPLIANT).

## Computation

**6.1:** actual = 418,204.37 / (1,204,663.28 + 418,204.37 + 302,118.64) = 418,204.37 / 1,924,986.29 = 0.21725057065211617. Compare: 0.2172505707 > 0.15 → **BREACH**. Rounded: 0.22.
R3 counterfactuals: with all: 0.21725 breach; without TXN-P9-0025 (leaves numerator and denominator): 0 / 1,506,781.92 = 0.00 compliant → FLIP; without TXN-P9-0035: 418,204.37/720,323.01 = 0.58058 breach (no flip); without TXN-P9-0017: 418,204.37/1,622,867.65 = 0.25769 breach (no flip). Evidence = TXN-P9-0025.
(Robustness: verdict is BREACH under every defensible capex basis — denom {0035 only} → 0.34716; {0035,0025} → 0.25769; {0035,0025,0017} → 0.21725; all > 0.15.)

**6.2:** actual = 8,442,118.53. Compare: 8,442,118.53 >= 6,900,000.00 → **COMPLIANT**. Rounded: 8,442,118.53.
R3 counterfactuals: with TXN-P9-0012: 8,442,118.53 compliant; without: 0.00 < 6,900,000 breach → FLIP. No other row is in the metric. Evidence = TXN-P9-0012.

**6.3:** actual = 268,447.19 (sole related-party payment, TXN-P9-0040 to Ulytau Capital LLP). Compare: 268,447.19 > 225,000.00 → **BREACH**. Rounded: 268,447.19.
R3 counterfactuals: with TXN-P9-0040: 268,447.19 breach; without: 0.00 <= 225,000 compliant → FLIP. Evidence = TXN-P9-0040.

## Verdicts

| Clause | Metric | Threshold | Actual (raw) | Actual (2dp) | Status | Evidence txn |
|---|---|---|---|---|---|---|
| 6.1 | transfers to Unrestricted subs / borrower capex | <= 0.15x | 0.21725057065211617 | 0.22 | BREACH | TXN-P9-0025 |
| 6.2 | revenue («Выручка») FY2025 | >= $6,900,000.00 | 8,442,118.53 | 8,442,118.53 | COMPLIANT | TXN-P9-0012 |
| 6.3 | payments to related parties | <= $225,000.00 | 268,447.19 | 268,447.19 | BREACH | TXN-P9-0040 |
