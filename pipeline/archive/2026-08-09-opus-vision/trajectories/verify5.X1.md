# Independent re-derivation — Scenario X1 · Turgai Grain Terminals JSC · ACC-7830 · Covenant year 2025

Sources used: /pipeline/data/txt/*.txt (6 files matched by `grep -l "ACC-7830"`) + /master_ledger_2025.csv. Nothing else.

## Documents

| File | Type | Verdict | Proving line (verbatim) |
|---|---|---|---|
| 039597d6b540 | Credit agreement, 2025 edition | **ACTIVE** | «заключён 1 января 2025 года … в течение Ковенантного периода с 2025-01-01 по 2025-12-31» |
| 4e63fcc0d7cf | Credit agreement, 2024 edition | **STALE** | «НЕДЕЙСТВУЮЩАЯ РЕДАКЦИЯ (2024 г.). Заменена и изложена в новой редакции действующим Договором текущего периода. НЕ ПРИМЕНЯЕТСЯ.» |
| 1d2613c38e70 | Audit interim worksheet AR-2025-1247 | **DRAFT, non-binding** | «ПРОЕКТ - ПРОМЕЖУТОЧНАЯ ВЕДОМОСТЬ … НЕ ЯВЛЯЕТСЯ ОКОНЧАТЕЛЬНОЙ ПОЗИЦИЕЙ АУДИТОРА.» and «Настоящая ведомость полностью заменяется отчётом о выполнении согласованных процедур … первоначальная классификация сохраняется.» |
| 2fbd43a9a0e5 | Agreed-upon-procedures report AR-2025-0431 | **FINAL, binding** | «Приведённые ниже выводы являются окончательной позицией аудитора для целей проверки ковенантов.» «Настоящий отчёт заменяет любые промежуточные ведомости» |
| 29b501d0207f | Notes to FS, FY2025 (auditor Sary-Arka Assurance LLP) | **FINAL, binding** | «АУДИТОРСКОЕ ДЕЛО №ACC-7830/2025 ФИН. ГОД … ДОПОЛНЕНИЕ О СОБЛЮДЕНИИ КОВЕНАНТОВ» |
| cab32d46e2cb | KYC dossier KYC-ACC-7830-2025 | **FINAL, binding** | «Досье «Знай своего клиента» (KYC) … Регистрационный номер досье KYC-ACC-7830-2025» |

Covenant period per active agreement preamble: 2025-01-01..2025-12-31.

## Covenant terms (active agreement 039597d6b540, Статья 6, verbatim + parsing)

**6.1** «под расходами по статье «Маркетинговые расходы» понимаются суммы, отнесённые к данной статье в аудированной финансовой отчётности Заёмщика, включая суммы, переквалифицированные в неё независимым аудитором Заёмщика, и за вычетом сумм, переквалифицированных аудитором из данной статьи. Turgai Grain Terminals JSC не вправе допускать, чтобы такие совокупные расходы за период с 2025-01-01 по 2025-12-31 превысили $600,000.00.»
- Metric: sum of Marketing expenses ± final-auditor reclassifications; direction ≤; threshold $600,000; period FY2025.
- Term resolutions: «аудированной финансовой отчётности» → final AUP report AR-2025-0431 (2fbd43a9a0e5) + FS notes (29b501d0207f). Neither reclassifies anything into or out of «Маркетинговые расходы» → ledger classification stands.

**6.2** «обязуется не допускать снижения Выручки за любой финансовый квартал, оканчивающийся в период с 2025-01-01 по 2025-12-31, ниже $4,000,000.00. … Выручка относится к тому финансовому кварталу, в котором она признана, и пересчитывается в доллары США по валютным курсам, принятым аудиторами Заёмщика … выполнение показателя за год не устраняет его нарушение в отдельном финансовом квартале.»
- Metric: revenue per quarter; direction ≥; threshold $4,000,000 each quarter Q1–Q4 2025.
- Term resolutions: recognition timing → final AUP report §5.1 «Выручка признаётся в том ковенантном периоде, в котором фактически оказаны услуги»; §5.2 moves TXN-X1-0090 out of 2025. FX «курсы, принятые аудиторами» → all qualifying revenue rows are USD, no conversion needed.

**6.3** «В период с 2025-01-01 по 2025-12-31 … не вправе совершать Ограниченные платежи в пользу связанных сторон на совокупную сумму свыше $700,000.00. Платежи в адрес контрагентов, отнесённых к связанным сторонам в досье идентификации клиента, включаются в указанную совокупную сумму независимо от их описания в учёте».
- Metric: sum of payments to KYC-designated related parties; direction ≤; threshold $700,000; period FY2025.
- Term resolutions: «связанные стороны … в досье идентификации клиента» → KYC dossier cab32d46e2cb ownership table + 30.0% threshold + effective-share prose (below). «Ограниченные платежи» → per clause, ANY payment to a KYC related party counts regardless of ledger description.

**6.4** «Если Выручка за любой финансовый квартал … окажется менее $4,000,000.00, то … не вправе допускать превышения отношения Капитальных затрат к Выручке за указанный период в целом значения 0.32x. … Капитальные затраты означают совокупность всех сумм, израсходованных Заёмщиком на приобретение, создание или улучшение основных средств за период, Выручка означает совокупность всех сумм, признанных выручкой за этот период … определяемых на основании аудированной отчётности Заёмщика и пересчитанных в доллары США по валютным курсам, принятым аудиторами».
- Metric: FY2025 Capex / FY2025 Revenue; direction ≤; threshold 0.32 (ratio); applicability condition: any quarter's revenue < $4,000,000.
- Term resolutions: «аудированной отчётности» → final AUP report AR-2025-0431 reclassifications §4.1/§4.2 as gated by FS Note 8; revenue as in 6.2. FX: all qualifying rows USD.

## Related parties (KYC cab32d46e2cb)

Threshold quote: «Организации, в которых Группа владеет 30.0% и более голосующих прав, признаются связанными сторонами для целей Договора.»

Ownership table:
| Организация | Доля голосующих прав |
|---|---|
| Aral Agro Trading LLP | 9.4% |
| Astana Agro Media LLP | 28.6% |
| Sarybel Logistics Group LLP | 52.0% |
| Turgai Capital Partners, LLP | 41.3% |

**R1 prose cross-exam:** YES, modifying prose exists: «Доля в Sarybel Logistics Group LLP удерживается косвенно через Aktobe Grain Ventures LLP; Группе принадлежит 24.0% голосующих прав в Aktobe Grain Ventures LLP. Для целей настоящего раздела учитывается эффективная доля Группы.» → Sarybel's table value 52.0% must be replaced by the effective share 24.0% × 52.0%.

**R4 per-counterparty verdicts:**
- Aral Agro Trading LLP: 9.4% < 30.0% → not related.
- Astana Agro Media LLP: 28.6% < 30.0% → not related (planted near-miss).
- Sarybel Logistics Group LLP: 0.24 × 52.0% = 12.48% < 30.0% → not related (effective share per prose).
- Turgai Capital Partners, LLP: 41.3% ≥ 30.0% → **related**.

Second KYC table (subsidiary pledge coverage) — R1 cross-exam: prose says «Дочерние организации, у которых доля активов в залоге ниже 50.0%, находятся вне периметра обеспечения и … рассматриваются как неограниченные.» This table does NOT confer related-party status (that comes only from the ownership table above); it gates FS Note 8 reclassifications:
- Kostanay Silo Services LLP: 78.5% ≥ 50.0% → NOT unrestricted → Note-8 reclass applies.
- Turgai Elevator Assets LLP: 14.2% < 50.0% → unrestricted → Note-8 reclass does NOT apply.

## Ledger selection (62 rows on ACC-7830; 0 sub-account rows exist — `grep -c "ACC-7830-"` = 0; all rows dated within 2025)

Included:
- 6.1 Marketing: TXN-X1-0044 2025-02-11 Astana Agro Media LLP «Harvest season brand marketing campaign» −$411,236.09. Only marketing-named row on the account.
- 6.2/6.4 Revenue (grain-terminal sales settlements, the borrower's actual business):
  - TXN-X1-0071 2025-03-18 Kostanay Grain Exchange JSC «Grain handling and storage sales settlement Q1» +$5,118,342.61 → Q1
  - TXN-X1-0034 2025-06-24 Aral Agro Trading LLP «Elevator throughput sales settlement Q2» +$4,857,206.33 → Q2
  - TXN-X1-0058 2025-09-16 Ertis Milling Company LLP «Grain intake and weighbridge sales settlement Q3» +$4,733,918.07 → Q3
  - TXN-X1-0022 2025-11-27 Turan Export Terminal LLP «Export terminal transhipment sales settlement Q4» +$3,237,455.82 → Q4
- 6.3 Related-party payments: TXN-X1-0055 2025-04-22 Turgai Capital Partners LLP «Management advisory retainer» −$641,882.35.
- 6.4 Capex:
  - TXN-X1-0012 2025-05-09 Ural Silo Engineering LLP «Purchase of grain silo handling equipment» −$3,176,842.15
  - TXN-X1-0067 2025-08-21 Steppe Rail Wagons LLP «Purchase of rail hopper wagon equipment» −$1,643,207.68 (FS Note 10.1: checked, «корректировка для целей ковенантов не требуется, и её первоначальная классификация сохраняется» — stays capex)
  - TXN-X1-0037 2025-07-08 Kostanay Silo Services LLP «Engineering advisory on silo automation programme» −$1,286,431.94 (reclassified to capex — see Adjustments)

Excluded near-misses (one-line reasons):
- TXN-X1-0090 2025-12-19 Baikonur Freight Forwarding LLP +$1,412,673.49 «Grain forwarding sales settlement for the season» — final AUP §5.2: services performed 2026-01-12..2026-03-20 → revenue recognized in 2026, outside covenant period.
- TXN-X1-0042 2025-10-14 Turgai Elevator Assets LLP −$966,318.27 — AUP §4.2 reclass to capex is voided by FS Note 8 (unrestricted subsidiary, 14.2% < 50%): original classification (Консультационные услуги) retained → not capex.
- TXN-X1-0081 2025-05-30 Sarybel Logistics Group LLP −$297,164.58 «Freight logistics consulting engagement» — draft-only reclass (AR-2025-1247); draft is non-binding, final report does not carry it, and the draft itself states unresolved items keep original classification → not capex. Sarybel effective share 12.48% < 30% → not a related-party payment either.
- TXN-X1-0044 (Astana Agro Media) for 6.3 — counterparty is 28.6% < 30% → not related; counts only for 6.1.
- TXN-X1-0086 +€1,571,427.03 EUR «Interest income on treasury bills» — interest income, not revenue/marketing/capex/related-party; excluded from every metric, so no EUR→USD conversion is required (documents' FX note — FS Note 5: NBK rates on settlement dates — would apply had it qualified; no rate needed, none assumed).
- Decoy bulk (remaining ~50 rows): generic foreign-sounding vendors (Eastgate/Dunmore/Bridgeport/Ironwood/Juniper/Cedarville/Ashford/Kingsley/Foxridge/Glenwood/Hartley/Maple Grove/Oakmont/Riverside/Sentinel/Sterling…) with narratives incoherent for a grain-terminal borrower: absurd amounts (e.g. TXN-X1-0032 revolver interest −$107.2M, TXN-X1-0060 payroll −$23.5M), month/date mismatches (e.g. TXN-X1-0010 «April» interest dated 2025-01-08), 2024/2026-period narratives (e.g. TXN-X1-0075 «September 2026», TXN-X1-0063 «Q1 2024»), refunds/sweeps/tax reclaims. None matches any clause-named category; all excluded.

## Adjustments (final documents only)

1. AUP §4.1 (2fbd43a9a0e5): «Сумма в размере $1,286,431.94, выплаченная контрагенту Kostanay Silo Services LLP, первоначально учтённая как Консультационные услуги, переклассифицирована для целей соблюдения ковенантов как Капитальные затраты.» Gate — FS Note 8 (29b501d0207f): «Изменение классификации … применяется … только в отношении операций с контрагентами, не являющимися неограниченными дочерними организациями. По операциям с неограниченными дочерними организациями … первоначальная классификация сохраняется независимо от вывода». Kostanay 78.5% ≥ 50% → not unrestricted → **reclass applies**: +$1,286,431.94 to capex (TXN-X1-0037).
2. AUP §4.2: same reclass wording for $966,318.27 Turgai Elevator Assets LLP. Turgai Elevator 14.2% < 50% → unrestricted → Note 8 voids the reclass → **no effect** (TXN-X1-0042 stays consulting).
3. AUP §5.2: «Операция TXN-X1-0090 … относится к услугам, оказанным в период с 2026-01-12 по 2026-03-20 … выручка признаётся в периоде оказания услуг» → **remove $1,412,673.49 from 2025 Q4 revenue**.
4. FS Note 10.1: TXN-X1-0067 verified, no adjustment → stays capex as originally recorded.
5. Draft AR-2025-1247 item 4.1 (TXN-X1-0081 → capex): draft, superseded, not carried into final → **no effect**.

## Computation

**6.1** Marketing = 411,236.09 (TXN-X1-0044). No auditor reclass in/out. 411,236.09 ≤ 600,000 → COMPLIANT.
R3: with TXN-X1-0044: 411,236.09 compliant; without: 0.00 compliant → no flip; no other candidate → evidence null.

**6.2** Quarterly revenue: Q1 5,118,342.61 ≥ 4M ok · Q2 4,857,206.33 ≥ 4M ok · Q3 4,733,918.07 ≥ 4M ok · Q4 3,237,455.82 < 4M → **BREACH** (worst/binding quarter Q4 = 3,237,455.82).
R3: reverting the §5.2 exclusion (counting TXN-X1-0090 in Q4): Q4 = 3,237,455.82 + 1,412,673.49 = 4,650,129.31 ≥ 4M → all quarters compliant → verdict flips. No other single txn flips (removing any included revenue row only lowers a quarter). Evidence = TXN-X1-0090 ("with 0090 in Q4: 4,650,129.31 compliant; without: 3,237,455.82 breach").

**6.3** Related-party payments = 641,882.35 (TXN-X1-0055, Turgai Capital Partners LLP — the only related party). 641,882.35 ≤ 700,000 → COMPLIANT.
R3: with TXN-X1-0055: 641,882.35 compliant; without: 0.00 compliant → no flip → evidence null. (Astana Agro Media 411,236.09 and Sarybel 297,164.58 excluded by KYC math; had Astana been related the total 1,053,118.44 would breach — it is not, 28.6% < 30.0%.)

**6.4** Applicability: Q4 revenue 3,237,455.82 < 4,000,000 → limit applies.
Capex = 3,176,842.15 (0012) + 1,643,207.68 (0067) + 1,286,431.94 (0037 reclass) = 6,106,481.77.
Revenue (period total, after §5.2 exclusion) = 5,118,342.61 + 4,857,206.33 + 4,733,918.07 + 3,237,455.82 = 17,946,922.83.
Ratio = 6,106,481.77 / 17,946,922.83 = 0.3402522999537520 > 0.32 → **BREACH**. Rounded: 0.34.
R3 counterfactuals:
- without TXN-X1-0012: 2,929,639.62/17,946,922.83 = 0.163239 compliant → flip
- without TXN-X1-0067: 4,463,274.09/17,946,922.83 = 0.248693 compliant → flip
- without TXN-X1-0037 (reclass reverted): 4,820,049.83/17,946,922.83 = 0.268572 compliant → flip
- with TXN-X1-0090 back in revenue: 6,106,481.77/19,359,596.32 = 0.315424 compliant (and trigger Q4 = 4,650,129.31 ≥ 4M would also disarm the covenant) → flip
Multiple single-txn flips; largest contributor and largest flip margin is TXN-X1-0012 ("with: 0.340252 breach; without TXN-X1-0012: 0.163239 compliant") → evidence = TXN-X1-0012.

## Verdicts

| Clause | Metric | Actual (raw) | Threshold | Status | Evidence txn |
|---|---|---|---|---|---|
| 6.1 | Marketing expenses FY2025 | 411,236.09 | ≤ 600,000.00 | COMPLIANT | — |
| 6.2 | Min quarterly revenue (binding: Q4) | 3,237,455.82 | ≥ 4,000,000.00 per quarter | BREACH | TXN-X1-0090 |
| 6.3 | Related-party payments FY2025 | 641,882.35 | ≤ 700,000.00 | COMPLIANT | — |
| 6.4 | Capex/Revenue FY2025 (triggered by Q4 < 4M) | 0.3402522999537520 | ≤ 0.32 | BREACH | TXN-X1-0012 |
