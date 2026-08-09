# Independent re-derivation — Scenario S3 · ACC-7003 · Qostanay Grain Terminal JSC · CY2025

Sources used: /pipeline/data/txt/*.txt (6 files matched `ACC-7003`) + master_ledger_2025.csv. Nothing else.

## Documents

| File | Type | Verdict | Proving line (verbatim) |
|---|---|---|---|
| 219a55a2f697 | Credit agreement, ed. 2025-01-01 | ACTIVE | «заключён 1 января 2025 года … Ковенантного периода с 2025-01-01 по 2025-12-31» — no supersession banner |
| 666cf022484d | Credit agreement, ed. 2024-01-01 | STALE | «НЕДЕЙСТВУЮЩАЯ РЕДАКЦИЯ (2024 г.). Заменена и изложена в новой редакции действующим Договором текущего периода. НЕ ПРИМЕНЯЕТСЯ.» |
| 66e897f4ff13 | KYC dossier KYC-ACC-7003-2025 | BINDING (dated 31.12.2025) | «Регистрационный номер досье | KYC-ACC-7003-2025» |
| 946893551b57 | Agreed-upon-procedures report AR-2025-0521 | FINAL, BINDING | «Приведённые ниже выводы являются окончательной позицией аудитора для целей проверки ковенантов.» |
| aaba04bbc79c | Interim classification worksheet AR-2025-8687 | DRAFT, VOID | «ПРОЕКТ - ПРОМЕЖУТОЧНАЯ ВЕДОМОСТЬ. … НЕ ЯВЛЯЕТСЯ ОКОНЧАТЕЛЬНОЙ ПОЗИЦИЕЙ АУДИТОРА.» Also: «Следует руководствоваться исключительно окончательным отчётом» |
| dbe7c27375ef | Notes to FS 2025 + covenant addendum, signed by audit partner 31.12.2025 | FINAL, BINDING | «АУДИТОРСКОЕ ДЕЛО №ACC-7003/2025 ФИН. ГОД» / signed «Әсел Бекмұратова, Партнёр по аудиту · 31 декабря 2025 года» |

Draft consequence: the draft's item (4.1) reclassifying TXN-S3-0059 ($3,440,589.42) from Операционные расходы to Маркетинговые расходы is NOT carried into final report AR-2025-0521; per the draft's own status clause the original classification (operating expense) stands.

FX note: dbe7c27375ef Note 5 — «применяются курсы, публикуемые Национальным Банком на соответствующие даты расчётов» (NBK rates). Not needed in the end: every included ledger row is USD; all EUR rows are decoys.

## Covenant terms (active agreement 219a55a2f697, Статья 6)

**6.1 (verbatim):** «В течение периода с 2025-01-01 по 2025-12-31 отношение совокупного долга Заёмщика (Qostanay Grain Terminal JSC) к EBITDA не должно превышать 3.00x. EBITDA рассчитывается как Выручка за вычетом Операционных расходов с учётом разовых корректировок, согласованных аудитором; совокупный долг определяется как привлечённое за период финансирование.»
- Metric: Debt/EBITDA ratio; direction ≤; threshold 3.00x; period CY2025.
- Term resolutions: «совокупный долг = привлечённое за период финансирование» → ledger financing drawdowns (only TXN-S3-0026). «Выручка», «Операционные расходы» → ledger rows genuinely of those categories, classified per audited statements (dbe7c27375ef; AR-2025-0521 removes TXN-S3-0054 from opex into capex). «разовых корректировок, согласованных аудитором» → dbe7c27375ef Note 9.1: «TXN-S3-0004 ($1,018,162.53) является разовой статьёй, прибавляемой к EBITDA для целей ковенантов».

**6.2 (verbatim):** «Условием предоставления заёмных средств является то, что совокупные расходы Qostanay Grain Terminal JSC по статье «Капитальные затраты» за период с 2025-01-01 по 2025-12-31 не превысят $2,500,000.00. Классификация производится по данным аудированной финансовой отчётности Заёмщика; статья, переквалифицированная по итогам аудита как «Капитальные затраты», включается в расчёт, а её первоначальное отражение в учёте во внимание не принимается.»
- Metric: dollar sum of capex; ≤ $2,500,000.00; period CY2025.
- Term resolutions: «аудированной финансовой отчётности» / «переквалифицированная по итогам аудита» → final AR-2025-0521 item 4.1 (Temir $391,258.30 Консультационные услуги → Капитальные затраты) and dbe7c27375ef Note 8.2 (TXN-S3-0010 $512,537.05 stays Операционные расходы — «корректировка не производилась»). Draft aaba04bbc79c establishes nothing.

**6.3 (verbatim):** «Заёмщик, Qostanay Grain Terminal JSC, обязуется не допускать, чтобы совокупный объём платежей в пользу связанных сторон за период с 2025-01-01 по 2025-12-31 превышал $600,000.00. Связанные стороны определяются в соответствии с МСФО (IAS) 24 и сведениями, раскрытыми в досье «Знай своего клиента» (KYC).»
- Metric: dollar sum of payments to related parties; ≤ $600,000.00; period CY2025.
- Term resolutions: «Связанные стороны … досье KYC» → 66e897f4ff13 ownership table + threshold prose (below).

## Related parties (66e897f4ff13)

Threshold (verbatim): «Организации, в которых Группа владеет 25.0% и более голосующих прав, признаются связанными сторонами для целей Договора.»

| Организация | Доля голосующих прав |
|---|---|
| Qaraganda Holdings LLP | 34.7% |
| Qostanay Rail Operations LLP | 8.6% |
| Temir Engineering Group | 24.2% |

R1 table–prose cross-exam: the only sentence surrounding the table is «Ниже приведены прямые и косвенные доли участия Группы в организациях-контрагентах по состоянию на дату проверки.» — i.e. the stated shares are ALREADY combined direct+indirect effective shares; no multiplication rule, no materiality floor, no exclusions. Beyond that: no modifying prose.

R4 per-counterparty verdicts (effective % vs 25.0%):
- Qaraganda Holdings LLP: 34.7% ≥ 25.0% → RELATED.
- Qostanay Rail Operations LLP: 8.6% < 25.0% → not related.
- Temir Engineering Group: 24.2% < 25.0% → not related (planted near-miss; strict comparison per KYC prose).

## Ledger selection

58 rows with account_id ACC-7003 in master_ledger_2025.csv; no sub-accounts (grep `ACC-7003-` → none); no empty-amount rows; all rows dated within 2025-01-01..2025-12-31 (cut-off satisfied by dates; several decoy DESCRIPTIONS reference 2024/2026 — description-date mismatch marks them as decoys).

Included (genuine for a grain terminal; coherent counterparty + narrative, USD):
- TXN-S3-0026 · 2025-02-03 · Development Bank of Kazakhstan JSC · «Term loan facility drawdown — silo expansion» · +16,513,124.26 → total debt (financing raised in period).
- TXN-S3-0048 · 2025-10-15 · Astyk Trans Export JSC · «Grain export sales settlement 2025» · +9,839,962.97 → Выручка.
- TXN-S3-0010 · 2025-04-25 · Ishim Mechanical Services LLP · «Conveyor belt maintenance servicing» · −512,537.05 → opex (Note 8.2 confirms classification kept).
- TXN-S3-0059 · 2025-06-30 · Qostanay Rail Operations LLP · «Rail siding maintenance and handling charges» · −3,440,589.42 → opex (draft reclass void; counterparty not related, 8.6%).
- TXN-S3-0009 · 2025-09-12 · Qaraganda Holdings L.L.P. · «Intercompany advisory settlement» · −291,733.71 → opex AND related-party payment (34.7%).
- TXN-S3-0004 · 2025-08-07 · Tobol Emergency Contractors LLP · «Storm damage emergency repair works» · −1,018,162.53 → opex, one-off added back per Note 9.1.
- TXN-S3-0019 · 2025-05-19 · Bühler Grain Systems LLP · «Grain silo aeration equipment» · −2,231,849.65 → Капитальные затраты (equipment acquisition, capital by nature; not opex).
- TXN-S3-0054 · 2025-07-28 · Temir Engineering Group · «Engineering advisory — silo expansion» · −391,258.30 → Капитальные затраты per final AR-2025-0521 item 4.1 (original Консультационные услуги disregarded per clause 6.2).

Excluded near-misses (one line each):
- TXN-S3-0030 / 0039 / 0001 «Interest income / Interest credited» — interest is not Выручка; counterparties (stationery trust, uniforms, waste systems) incoherent.
- TXN-S3-0034 «Revolver interest — June» (Glenwood Catering) — interest expense, not opex for EBITDA and not a drawdown; incoherent counterparty.
- TXN-S3-0012 / 0051 / 0040 / 0021 / 0036 / 0037 — tax remittances, not operating expenses; counterparties (security, insurance, cleaning, stationery firms) incoherent with tax payments.
- TXN-S3-0007 «Insurance claim reimbursement 2026» +30.06M (Globex Telecom) — future-year narrative, absurd size, telecom paying an insurance claim.
- TXN-S3-0031 «Cold store lease — July» dated 2025-04-10 — month mismatch.
- TXN-S3-0056 / 0024 / 0011 / 0029 / 0035 / 0008 / 0022 — insurance premiums with realty/stationery/logistics counterparties, several with 2024 narratives or absurd amounts (e.g. 0022 −13.05M «Property insurance»).

Decoy bulk (remaining ~35 rows) summarized: generic foreign-sounding vendors (Glenwood/Eastgate/Cedarville/Ashford/Ironwood/Bridgeport/Hartley/Foxridge/Kingsley/Dunmore/Fairfield/Sterling/Summit/Harborview/Northwind/Lakeshore/Sentinel/Blue Ridge…) with narratives incoherent for a grain terminal, month/year–date mismatches (2024/2026 references), and absurd magnitudes (up to −295,976,784.10 «Electricity for site lighting — Q4 2026»); all EUR rows (0016, 0044, 0028, 0036) are in this decoy set, so no NBK FX conversion was ever needed.

## Adjustments (final audit documents only)

1. AR-2025-0521 (946893551b57) item 4.1: «Сумма в размере $391,258.30, выплаченная контрагенту Temir Engineering Group, первоначально учтённая как Консультационные услуги, переклассифицирована для целей соблюдения ковенантов как Капитальные затраты.» → TXN-S3-0054 moves opex→capex (affects 6.1 and 6.2).
2. dbe7c27375ef Note 8.2: TXN-S3-0010 «первоначальная классификация (Операционные расходы) сохраняется, и корректировка для целей ковенантов не производилась.» → stays opex, NOT capex.
3. dbe7c27375ef Note 9.1: «TXN-S3-0004 ($1,018,162.53) является разовой статьёй, прибавляемой к EBITDA для целей ковенантов.» → add-back.
4. Draft aaba04bbc79c item 4.1 (TXN-S3-0059 → Маркетинговые расходы): VOID — draft establishes nothing; final report is silent on 0059, so original opex classification stands.
5. No off-ledger transactions and no set-amounts established by any final document.

## Computation

**6.1** Debt = 16,513,124.26 (TXN-S3-0026, sole financing raised).
Выручка = 9,839,962.97 (TXN-S3-0048).
Операционные расходы = 512,537.05 (0010) + 3,440,589.42 (0059) + 291,733.71 (0009) + 1,018,162.53 (0004) = 5,263,022.71.
EBITDA = 9,839,962.97 − 5,263,022.71 + 1,018,162.53 (Note 9.1 add-back) = 5,595,102.79.
Ratio = 16,513,124.26 / 5,595,102.79 = 2.951353152888 ≤ 3.00 → COMPLIANT. Rounded 2.95.
R3 counterfactuals: revert Note 9.1 add-back (0004 kept as ordinary opex): 16,513,124.26/4,576,940.26 = 3.6079 → BREACH — verdict flips → evidence = TXN-S3-0004 ("with add-back: 2.95 compliant; adjustment reverted: 3.61 breach"). Removing single txns: w/o 0009 → 2.8051 (no flip); w/o 0059 → 1.8275 (no flip); w/o 0010 → 2.7037 (no flip); w/o 0026 → debt 0, ratio 0 (no flip); removing 0004 entirely nets out (in opex and added back → EBITDA unchanged, no flip).

**6.2** Capex = 2,231,849.65 (TXN-S3-0019) + 391,258.30 (TXN-S3-0054 per final reclass) = 2,623,107.95 > 2,500,000.00 → BREACH. Rounded 2,623,107.95.
R3 counterfactuals: without TXN-S3-0054 → 2,231,849.65 ≤ 2.5M → COMPLIANT (flip); without TXN-S3-0019 → 391,258.30 → COMPLIANT (flip). Two single-txn flips exist; evidence recorded as TXN-S3-0054 (the audit-reclassified item; both counterfactuals shown: "with: 2,623,107.95 breach; without TXN-S3-0054: 2,231,849.65 compliant; without TXN-S3-0019: 391,258.30 compliant").

**6.3** Related parties = {Qaraganda Holdings LLP} only (see R4). Payments in period to Qaraganda Holdings L.L.P.: TXN-S3-0009 = 291,733.71. Payments to Qostanay Rail Operations (0059, 3,440,589.42) and Temir Engineering (0054, 391,258.30) EXCLUDED — below 25.0% threshold.
Total = 291,733.71 ≤ 600,000.00 → COMPLIANT. Rounded 291,733.71.
R3 counterfactuals: removing TXN-S3-0009 → 0.00, still compliant — no single-txn removal flips the verdict → evidence_txn_id = null.

## Verdicts

| Clause | Metric | Threshold | Actual (raw) | Actual (2dp) | Status | Evidence txn |
|---|---|---|---|---|---|---|
| 6.1 | Debt/EBITDA | ≤ 3.00x | 2.951353152888188 | 2.95 | COMPLIANT | TXN-S3-0004 (adjustment reversion flips to 3.61 breach) |
| 6.2 | Capex, $ | ≤ $2,500,000.00 | 2,623,107.95 | 2,623,107.95 | BREACH | TXN-S3-0054 (removal flips to compliant; 0019 also flips) |
| 6.3 | Related-party payments, $ | ≤ $600,000.00 | 291,733.71 | 291,733.71 | COMPLIANT | null |
