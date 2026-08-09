# Independent re-derivation — Scenario P2, ACC-7802, Almaty Cold Chain JSC, FY2025

Sources used: `/pipeline/data/txt/*.txt` (7 files matched by `grep -l "ACC-7802"`) and `/master_ledger_2025.csv` (56 rows with account_id ACC-7802). Nothing else.

## Documents

| File | Type | Verdict | Proving line (verbatim) |
|---|---|---|---|
| b2519c8e3ea4 | Credit agreement, 1 Jan 2025 | **ACTIVE** | «заключён 1 января 2025 года … Ковенантного периода с 2025-01-01 по 2025-12-31» — no supersession banner |
| 5f1aff0e8590 | Credit agreement, 1 Jan 2024 | **STALE** | «НЕДЕЙСТВУЮЩАЯ РЕДАКЦИЯ (2024 г.). Заменена и изложена в новой редакции действующим Договором текущего периода. НЕ ПРИМЕНЯЕТСЯ.» |
| 3fd0d34546b5 | Audit notes FY2025, Zhetysu Audit & Advisory LLP | **FINAL** (binds) | Signed «За аудитора и от его имени … Жанна Оралбай Аудитор, руководитель задания», dated «31 декабря 2025 года»; no draft marker. Contains «ДОПОЛНЕНИЕ О СОБЛЮДЕНИИ КОВЕНАНТОВ», Note 9.1 |
| 63e162bd710b | KYC dossier KYC-ACC-7802-2025 | **BINDS for related parties** | «Досье «Знай своего клиента» (KYC) … Счёт ACC-7802 … Дата проверки 31 декабря 2025 года» |
| 329e188a2c9d | Project «Атлас» status report | NOT BINDING | Internal ops report; mentions sub-account «ACC-7802-02» of «Almaty Cold Chain LLP» (a different entity); no covenant content |
| 4db419cab24b | Project «Атлас» status report (variant) | NOT BINDING | Mentions «ACC-7802-04» of «Almaty Cold Chain TOO» (different entity); no covenant content |
| f205353029f2 | Compliance procedure (KYC refresh) | NOT BINDING | «Настоящий документ - только процедура; он не является клиентским досье и не содержит определений по конкретному клиенту.» Mentions ACC-7802-03 only as an example |

No draft audit exists in the matched set; the single audit document is final. Name-collision note: the auditor «Zhetysu Audit & Advisory LLP» is a different entity from the counterparty «Zhetysu Capital Partners LLP» — matched by role/context, never by name similarity.

## Covenant terms (active agreement b2519c8e3ea4, Article 6, verbatim)

**6.1** «Minimum Cover of Applications by Sources. Отношение суммы выручки и поступлений по финансированию Заёмщика (Almaty Cold Chain JSC) к сумме операционных и капитальных затрат за период с 2025-01-01 по 2025-12-31 должно составлять не менее 1.20x.»
- Metric: (revenue + financing inflows) / (operating + capital costs); direction >=; threshold 1.20x; period 2025 FY.
- Term resolutions: «выручка» → borrower's own ledger revenue rows (clause names the Borrower itself, not the Group — no consolidated figure required); «поступления по финансированию» → ledger financing inflows; «операционные и капитальные затраты» → borrower ledger genuine operating + capex rows, adjusted per FINAL audit Note 9.1 (Tien Shan payment counts as operating expense for covenant purposes).

**6.2** «Максимальные расходы по категории. Для целей настоящего ковенанта под расходами по статье «Капитальные затраты» понимаются суммы, отнесённые к данной статье в аудированной финансовой отчётности Заёмщика, включая суммы, переквалифицированные в неё независимым аудитором Заёмщика, и за вычетом сумм, переквалифицированных аудитором из данной статьи. Almaty Cold Chain JSC не вправе допускать, чтобы такие совокупные расходы за период с 2025-01-01 по 2025-12-31 превысили $3,000,000.00.»
- Metric: dollar sum of Capex; direction <=; threshold $3,000,000.00.
- Term resolutions: «аудированной финансовой отчётности Заёмщика» → final audit notes 3fd0d34546b5; reclassifications in/out → its Note 9 (only 9.1 exists; it moves Consulting → Operating, touches Capex neither in nor out).

**6.3** «Maximum Related-Party Payments as a Proportion of Revenue. Заёмщик, Almaty Cold Chain JSC, обязуется не допускать, чтобы совокупные Ограниченные платежи в пользу аффилированных лиц за период с 2025-01-01 по 2025-12-31 превышали 0.03x от выручки за тот же период. Отнесение контрагента к аффилированным лицам определяется в соответствии с политикой в отношении связанных сторон, зафиксированной в досье Заёмщика по идентификации клиента, а не назначением платежа.»
- Metric: ratio (coefficient threshold 0.03x → actual is a ratio); direction <=; period 2025 FY.
- Term resolutions: «Ограниченные платежи в пользу аффилированных лиц» → the term is not separately defined in Article 1; per Article 1 undefined capitalized terms take their IFRS meaning, and «Связанная сторона» is «в соответствии с … (IAS) 24 и раскрытиями, содержащимися в комплаенс-досье Заёмщика» — resolved as ledger payments to counterparties that the KYC dossier classifies as related; «досье Заёмщика по идентификации клиента» → KYC dossier 63e162bd710b; «выручка» → same revenue as 6.1.

## Related parties (KYC 63e162bd710b)

Threshold quote (verbatim): «Организации; в которых Группа владеет 25.0% и более голосующих прав; признаются связанными сторонами для целей Договора.»

Table:
| Организация | Доля голосующих прав |
|---|---|
| Almaty Chill Logistics LLP | 8.6% |
| Tien Shan Advisory Bureau | 23.4% |
| Zhetysu Capital Partners LLP | 31.2% |

R1 table–prose cross-exam: the surrounding paragraph states «Ниже приведены прямые и косвенные доли участия Группы в организациях-контрагентах по состоянию на дату проверки» — i.e. the tabled percentages are already the combined direct+indirect (effective) holdings. No sentence prescribes any multiplication, effective-share computation, materiality floor, or exclusion. Other than the two quoted sentences: **no modifying prose**.

R4 per-counterparty verdicts (effective % straight from table per R1):
- Almaty Chill Logistics LLP: 8.6% < 25.0% → NOT related
- Tien Shan Advisory Bureau: 23.4% < 25.0% → NOT related (deliberate near-miss; clause 6.3 forbids using payment narrative to reclassify)
- Zhetysu Capital Partners LLP: 31.2% >= 25.0% → RELATED

## Ledger selection

56 rows, all with account_id exactly `ACC-7802`. No sub-account rows (ACC-7802-01/-02/-03/-04) exist in the ledger, so the sub-account exclusion question is moot (the side documents attribute those sub-accounts to different entities — Almaty Cold Chain LLP/TOO — anyway).

Borrower's business: refrigerated warehousing / cold-chain logistics (Almaty Cold Chain JSC). Genuine rows are the six with Kazakhstan-coherent counterparties and narratives matching that business:

INCLUDED:
- TXN-P2-0034, 2025-10-08, Magnum Distribution JSC, «Refrigerated distribution sales settlement 2025», **+7,214,663.82 USD** → Revenue (выручка)
- TXN-P2-0028, 2025-02-19, Development Bank of Kazakhstan JSC, «Term loan facility drawdown for cold store expansion», **+4,882,117.46 USD** → Financing inflow
- TXN-P2-0009, 2025-06-30, Almaty Chill Logistics LLP, «Cold store servicing and operating costs 2025», **-5,918,004.37 USD** → Operating cost
- TXN-P2-0040, 2025-07-15, Tien Shan Advisory Bureau, «Advisory engagement on depot operations», **-1,104,663.28 USD** → originally Consulting; counts as Operating cost per final audit Note 9.1 (amount matches audit to the cent)
- TXN-P2-0036, 2025-04-23, Ural Refrigeration Works LLP, «Purchase of blast freezer equipment», **-3,204,881.55 USD** → Capital expenditure
- TXN-P2-0012, 2025-08-27, Zhetysu Capital Partners LLP, «Management advisory retainer», **-271,884.36 USD** → payment to related party (a management retainer to a shareholder-affiliate is a restricted payment, not a warehouse operating cost — it enters 6.3 only)

EXCLUDED near-misses / notable decoys (one-line reasons):
- TXN-P2-0008 (-302,754.71 EUR): «Customer newsletter marketing production» billed by «Bridgeport Tax Advisory Services Supply» — counterparty/narrative incoherent, generic marketing decoy → excluded, hence no EUR→USD conversion needed (FX note for the record: audit Note 5 prescribes NBK rates at settlement dates; no numeric rate appears in the corpus).
- TXN-P2-0019: «Overdraft interest — September 2025» dated 2025-01-30 from an office-supplies vendor — month/date mismatch decoy.
- TXN-P2-0005 (+12,986,601.59), TXN-P2-0007 (+5,043,155.21): «Interest recovery on overpayment» — not выручка and not financing proceeds.
- TXN-P2-0037 (+5,814,535.19) VAT refund, TXN-P2-0055 (+7,382,549.74) «Marketing co-operative funding», TXN-P2-0053, TXN-P2-0056, TXN-P2-0039, TXN-P2-0046, TXN-P2-0038, TXN-P2-0042, TXN-P2-0026, TXN-P2-0022 — refunds/rebates/interest credits, neither revenue nor financing.
- Decoy bulk (remaining ~40 rows): generic foreign-sounding vendors (Bridgeport, Dunmore, Eastgate, Glenwood, Ironwood, Juniper, Kingsley, Hartley, Ashford, Cedarville, Foxridge, Fairfield, Sterling, Cascade, Trident, Capital Stationers) with incoherent narrative/counterparty pairs (stationers billing overdraft interest, security firms billing water supply), absurd magnitudes ($10-12M «parking garage lease», «compressed air utility», «radio ad campaign»), and month/date mismatches. None matches a clause-named category for this cold-chain business → excluded.
- Cut-off: all 56 rows are dated within 2025-01-01..2025-12-31; none excluded on cut-off.
- No empty-amount rows; final audit establishes no off-ledger transactions.

## Adjustments (final audit 3fd0d34546b5)

Note 9.1 (verbatim): «Сумма в размере $1,104,663.28, выплаченная контрагенту Tien Shan Advisory Bureau, первоначально учтённая как Консультационные услуги, переклассифицирована для целей соблюдения ковенантов как Операционные расходы. Основание: Вознаграждение относится к текущему управлению складскими операциями и для целей ковенантов учитывается как операционные расходы.»
- Effect on 6.1: TXN-P2-0040 ($1,104,663.28) enters the denominator as an operating cost (as Consulting it would sit outside the clause-named «операционные и капитальные затраты»).
- Effect on 6.2: none — reclassification is into Operating, not into/out of «Капитальные затраты».
- Effect on 6.3: none — Tien Shan is not related (23.4% < 25.0%), and the clause forbids narrative-based affiliation.
R1 check on the adjustment list: the only prose around the item is the «Основание» sentence quoted above; it confirms operating treatment and adds no other modification → no further modifying prose.

## Computation

**6.1** numerator = 7,214,663.82 (TXN-P2-0034) + 4,882,117.46 (TXN-P2-0028) = 12,096,781.28
denominator = 5,918,004.37 (TXN-P2-0009) + 1,104,663.28 (TXN-P2-0040, per 9.1) + 3,204,881.55 (TXN-P2-0036) = 10,227,549.20
actual_raw = 12,096,781.28 / 10,227,549.20 = **1.1827644182831212** < 1.20 → **BREACH** (rounded 1.18)
R3 counterfactuals: with all: 1.18276 breach; without TXN-P2-0040: 12,096,781.28/9,122,885.92 = 1.32598 → compliant (FLIP); without TXN-P2-0036: 1.72253 → compliant (FLIP); without TXN-P2-0009: 2.80697 → compliant (FLIP); without TXN-P2-0034: 0.47735 → still breach; without TXN-P2-0028: 0.70541 → still breach. Multiple single-txn flips exist; evidence set to TXN-P2-0040 — the audit-reclassified payment whose inclusion (an adjustment, not a raw ledger category) is the marginal driver: 1.18 breach with it, 1.33 compliant without it.

**6.2** Capex per audited statements = 3,204,881.55 (TXN-P2-0036) + 0 reclassified in − 0 reclassified out = **3,204,881.55** > 3,000,000.00 → **BREACH** (rounded 3,204,881.55)
R3: with TXN-P2-0036: 3,204,881.55 breach; without: 0.00 ≤ 3,000,000 → compliant (FLIP). Evidence = TXN-P2-0036.

**6.3** Related-party payments = 271,884.36 (TXN-P2-0012, Zhetysu Capital Partners LLP, 31.2% ≥ 25.0%). Revenue = 7,214,663.82.
actual_raw = 271,884.36 / 7,214,663.82 = **0.03768496589491816** > 0.03 → **BREACH** (rounded 0.04)
R3: with TXN-P2-0012: 0.03768 breach; without: 0.00000 ≤ 0.03 → compliant (FLIP). Evidence = TXN-P2-0012. (Cross-check: had Tien Shan been wrongly treated as related, ratio would be 0.19080 — the 23.4% near-miss is the planted trap; correctly excluded.)

## Verdicts

| Clause | Metric | Threshold | Actual (raw) | Actual (2dp) | Status | Evidence txn |
|---|---|---|---|---|---|---|
| 6.1 | (Revenue+Financing)/(Opex+Capex) | >= 1.20x | 1.1827644182831212 | 1.18 | BREACH | TXN-P2-0040 |
| 6.2 | Capex per audited FS | <= $3,000,000.00 | 3,204,881.55 | 3,204,881.55 | BREACH | TXN-P2-0036 |
| 6.3 | Related-party payments / Revenue | <= 0.03x | 0.03768496589491816 | 0.04 | BREACH | TXN-P2-0012 |
