# Independent re-derivation — Scenario P3 · Shymkent Refinery Services JSC · ACC-7803 · CY2025

Sources: `/pipeline/data/txt/*.txt` (8 files matching ACC-7803) + `/master_ledger_2025.csv` (55 rows, all account_id exactly `ACC-7803`; no sub-account rows exist in the ledger; 0 rows outside 2025-01-01..2025-12-31; no empty-amount rows).

## Documents

| File | Type | Verdict | Proving line (verbatim) |
|---|---|---|---|
| 85afaaca89ad | Credit agreement, 1 Jan 2025 | **ACTIVE** | «в течение Ковенантного периода с 2025-01-01 по 2025-12-31» — no supersession banner |
| ffb3a98e3733 | Credit agreement, 1 Jan 2024 | **STALE** | «НЕДЕЙСТВУЮЩАЯ РЕДАКЦИЯ (2024 г.). Заменена и изложена в новой редакции действующим Договором текущего периода. НЕ ПРИМЕНЯЕТСЯ.» |
| 6f1c06f8479a | Audit notes to FY2025 financial statements, Turan Verity Audit LLP, signed 31 Dec 2025 | **FINAL — binds** | «АУДИТОРСКОЕ ДЕЛО №ACC-7803/2025 ФИН. ГОД … За аудитора и от его имени … 31 декабря 2025 года» |
| a81217cea0a1 | Interim classification worksheet AR-2025-0634 | **DRAFT — establishes nothing** | «ПРОЕКТ - ПРОМЕЖУТОЧНАЯ ВЕДОМОСТЬ. Направлена для обсуждения и заменена окончательным отчётом … НЕ ЯВЛЯЕТСЯ ОКОНЧАТЕЛЬНОЙ ПОЗИЦИЕЙ АУДИТОРА.» |
| ee32532e1126 | KYC dossier KYC-ACC-7803-2025, Halyk Bank compliance, 31 Dec 2025 | **AUTHORITATIVE for related parties** | «Досье «Знай своего клиента» (KYC) · Проверка связанных сторон · Shymkent Refinery Services JSC … Счёт ACC-7803» |
| 4086afeba3ee | KYC periodic-update procedure (methodology) | Informational, not a dossier | «Настоящий документ - только процедура; он не является клиентским досье и не содержит определений по конкретному клиенту.» (mentions sub-account ACC-7803-03 only as example) |
| 42213fb6062d | Project «Атлас» weekly status (mentions ACC-7803-07 / Shymkent Refinery Services LLP) | Informational | «Операции - Еженедельное обновление - Внутренний» — no covenant content |
| 77628b8b3cab | Project «Атлас» weekly status (mentions ACC-7803-02 / Shymkent Refinery Services AG) | Informational | «Операции - Еженедельное обновление - Внутренний» — no covenant content |

Name-collision note: the two status reports reference "Shymkent Refinery Services LLP/AG" sub-account entities (ACC-7803-07, ACC-7803-02). Irrelevant in practice: the ledger contains **zero** sub-account rows, so no affiliate-account exclusion question arises. Documents matched by account id, not by name.

Draft worksheet item (4.1) proposed reclassifying TXN-P3-0001 ($264,117.82, Консультационные услуги → Операционные расходы). The draft itself states: «соответствующий вывод далее не переносится и первоначальная классификация сохраняется» and the FINAL audit notes state: «Переклассификаций за ковенантный период не требовалось.» → No reclassification exists.

## Covenant terms (active agreement 85afaaca89ad, Статья 6)

**Пункт 6.1** (verbatim): «Springing Drawdown Leverage Test. Ограничение отношения поступлений по финансированию к EBITDA величиной 1.70x за период с 2025-01-01 по 2025-12-31 применяется к Заёмщику (Shymkent Refinery Services JSC) только при условии, что совокупные поступления по финансированию превышают $4,000,000.00. Суммы в иностранной валюте пересчитываются по курсу, раскрытому аудитором.»
- Metric: financing inflows ÷ EBITDA (ratio). Direction: ≤ 1.70x. Applicability: only if financing inflows > $4,000,000.00.
- Term resolutions:
  - «поступления по финансированию» → ledger financing-category inflows on ACC-7803. Only genuine one: TXN-P3-0002 (loan drawdown). Source: ledger.
  - «EBITDA» → not defined in Статья 1; Статья 1: undefined capitalized terms take IFRS meaning. Clause applies «к Заёмщику» — single entity, no Group/consolidated modifier. Final audit Note 1 confirms single-entity basis: «Настоящая финансовая отчётность представляет показатели Shymkent Refinery Services JSC». Computed from genuine operating ledger rows of ACC-7803 (revenue − opex, excluding interest, taxes, D&A). Source: ledger + 6f1c06f8479a.
  - «курс, раскрытый аудитором» → final audit Note 9: «пересчитываются … по курсу фактического расчёта по операциям соответствующего периода»; Note 9.1: «счёт на сумму 72,146.75 EUR урегулирован платежом в долларах США в размере $83,690.23» → rate = 83,690.23 / 72,146.75 = **1.16 USD/EUR exactly**. Source: 6f1c06f8479a.

**Пункт 6.2** (verbatim): «Минимальная выручка по категории. Минимальный объём по статье «Выручка». Условием предоставления заёмных средств является то, что совокупные поступления Shymkent Refinery Services JSC по указанной статье за период с 2025-01-01 по 2025-12-31 будут не ниже $6,500,000.00. Суммы, переквалифицированные независимым аудитором Заёмщика в состав финансовых или иных неоперационных статей, в счёт исполнения настоящего ковенанта не засчитываются независимо от их первоначального отражения в учёте.»
- Metric: dollar sum of Revenue-category receipts. Direction: ≥ $6,500,000.00.
- Term resolutions:
  - «статья «Выручка»» → IFRS 15 revenue (audit Note 3) — receipts from the borrower's actual business (refinery turnaround services). Source: ledger + 6f1c06f8479a.
  - «переквалифицированные независимым аудитором» → final audit: «Переклассификаций за ковенантный период не требовалось.» → nothing excluded on this ground. (Draft reclass of TXN-P3-0001 is void and concerned an expense, not revenue.) Source: 6f1c06f8479a.

**Пункт 6.3** (verbatim): «Максимальные платежи связанным сторонам. Для целей настоящей статьи под связанной стороной понимается любое лицо, признанное связанной стороной Заёмщика по данным досье «Знай своего клиента» (KYC), независимо от назначения платежа, указанного в бухгалтерском учёте Заёмщика. Shymkent Refinery Services JSC обязуется не допускать, чтобы совокупный размер Ограниченных платежей в пользу связанных сторон за период с 2025-01-01 по 2025-12-31 превышал $400,000.00.»
- Metric: dollar sum of payments to related parties. Direction: ≤ $400,000.00.
- Term resolutions:
  - «связанная сторона» → exclusively per KYC dossier ee32532e1126 (its table + 25.0% threshold). Source: ee32532e1126.
  - «Ограниченные платежи» → not defined in Статья 1; the clause itself governs: any payment in favour of a related party «независимо от назначения платежа, указанного в бухгалтерском учёте» → all outbound ACC-7803 ledger payments to KYC-related counterparties. Source: 85afaaca89ad clause 6.3 + ledger.

## Related parties (KYC dossier ee32532e1126)

Threshold quote (verbatim): «Организации, в которых Группа владеет 25.0% и более голосующих прав, признаются связанными сторонами для целей Договора.»

Table:

| Организация | Доля голосующих прав |
|---|---|
| "Turan Capital" LLP | 28.8% |
| KazMunayGas Refining JSC | 4.1% |
| Shymkent Plant Services LLP | 22.9% |

**R1 table–prose cross-exam**: the paragraph above the table states: «Ниже приведены прямые и косвенные доли участия Группы в организациях-контрагентах по состоянию на дату проверки.» — i.e., the table values are already the combined direct+indirect (effective) holdings. No sentence establishes any multiplication rule, materiality floor, or exclusion. Beyond these two sentences: **no modifying prose**.

**R4 per-counterparty verdicts** (effective % as tabulated, no computation rule applies):
- "Turan Capital" LLP: 28.8% ≥ 25.0% → **RELATED**.
- KazMunayGas Refining JSC: 4.1% < 25.0% → not related.
- Shymkent Plant Services LLP: 22.9% < 25.0% → **not related** (planted near-miss; strictly below threshold).

## Ledger selection (55 rows, all ACC-7803, all dated within 2025)

**Included (genuine for this business — refinery turnaround services):**
- TXN-P3-0010 · 2025-09-11 · KazMunayGas Refining JSC · "Refinery turnaround services sales settlement 2025" · **+8,104,772.36 USD** → Revenue (6.2) and EBITDA revenue (6.1). Coherent counterparty and narrative for a refinery-services company.
- TXN-P3-0002 · 2025-03-18 · Development Bank of Kazakhstan JSC · "Term loan facility drawdown for turnaround works" · **+5,442,118.93 USD** → financing inflow (6.1 numerator + springing trigger).
- TXN-P3-0028 · 2025-06-24 · Shymkent Plant Services LLP · "Plant servicing and operating costs 2025" · **−4,218,006.51 USD** → operating expense (EBITDA). Coherent counterparty (KYC-listed, 22.9%).
- TXN-P3-0024 · 2025-05-07 · Rheinland Katalyse Service GmbH · "Catalyst regeneration servicing contract" · **−612,884.25 EUR** → operating expense (EBITDA); catalyst regeneration is core refinery-services opex; counterparty confirmed by final audit Note 9.1. USD at auditor's rate 1.16: **−710,945.73 USD**.
- TXN-P3-0001 · 2025-08-05 · Turan Capital LLP · "Management advisory retainer" · **−264,117.82 USD** → operating expense (EBITDA) and the sole related-party payment (6.3). Counterparty is KYC-listed related party; final classification (Консультационные услуги) stands — an operating item for EBITDA either way.

**Excluded near-misses (one-line reasons):**
- TXN-P3-0033 (+10,156,687.58, "Interest income on treasury bills") — interest = excluded from EBITDA and not Revenue; counterparty "Initech Software Licenses" incoherent with narrative.
- TXN-P3-0018 (+2,503,692.36, "Interest rebate on early repayment") — interest item, not a financing drawdown and not Revenue; dated Sep, narrative says October.
- TXN-P3-0022 (−408,073.64) and TXN-P3-0044 (−3,331,769.29), "Revolver interest" — interest, excluded from EBITDA by definition; outflows, not financing inflows.
- TXN-P3-0015 (−214,847.98, "Capitalised interest charge") — interest, excluded.
- TXN-P3-0009 (−6,836,857.12, "Interest on finance sublease") — interest, excluded.
- Tax rows TXN-P3-0035/-0039/-0055/-0014/-0011/-0006/-0004/-0020 — taxes, excluded from EBITDA by definition (several also have incoherent counterparties, e.g. "Eastgate Uniforms" receiving an excise tax credit).
- TXN-P3-0012 (−211,861.67, "Marine cargo insurance premium — Shymkent depot") — marine cargo cover is incoherent for a landlocked refinery-turnaround-services business; generic vendor; decoy. (Verdict-invariant: including it moves the 6.1 ratio from 1.87 to 2.02 — still breach.)
- TXN-P3-0043 (+1,999,985.81, "Lease incentive received" from **Statewide Tax Authority**) — counterparty/narrative incoherent; not Revenue.
- TXN-P3-0013 (+712,948.55, "Marketing co-operative funding received") — not Revenue for a refinery-services business; decoy.

**Decoy bulk (remaining ~35 rows, all excluded):** generic foreign-sounding vendors (Ashford/Bridgeport/Cedarville/Dunmore/Eastgate/Foxridge/Glenwood/Hartley/Ironwood/Juniper/Kingsley/Sentinel …) with narratives incoherent with counterparty line of business (leasing firms billing utilities, cleaning firms running payroll, tax authority paying lease incentives), absurdly large marketing/payroll/rent/insurance amounts (e.g. −13,690,215.11 radio ads, −10,938,732.68 payroll, −9,958,958.72 liability insurance), and systematic date-vs-narrative month mismatches (e.g. TXN-P3-0053 dated Jan, narrative "June"; TXN-P3-0051 dated Mar, narrative "November 2025"; TXN-P3-0049 dated Nov, narrative "May 2025"). None matches a clause-named category for this business.

## Adjustments (final audit 6f1c06f8479a only)

- Note 9/9.1 FX: «Суммы в валютах, отличных от доллара США, пересчитываются … по курсу фактического расчёта по операциям соответствующего периода» + «(9.1) … 72,146.75 EUR урегулирован платежом … $83,690.23» → EUR→USD = 83,690.23/72,146.75 = **1.16 exactly** (this is the auditor-disclosed rate required by clause 6.1; it is the actual-settlement rate, not an NBK table — documented as such). Effect: TXN-P3-0024 = −612,884.25 × 1.16 = −710,945.73 USD.
- «Переклассификаций за ковенантный период не требовалось.» → no reclassification, no add-backs, no off-ledger items, no set-amounts. Draft worksheet a81217cea0a1 establishes nothing.

## Computation

**6.1** Financing inflows = 5,442,118.93 (TXN-P3-0002 only) > $4,000,000.00 → covenant applies.
EBITDA = 8,104,772.36 − 4,218,006.51 − 710,945.73 − 264,117.82 = **2,911,702.30**.
Ratio = 5,442,118.93 / 2,911,702.30 = **1.8690505997…** → 1.87 > 1.70x → **BREACH**.
R3 counterfactuals:
- with TXN-P3-0002: ratio 1.8691 → breach; **without TXN-P3-0002**: financing inflows = 0 ≤ $4,000,000 → springing condition fails → covenant inapplicable → **compliant** — VERDICT FLIPS.
- without TXN-P3-0024: 5,442,118.93/3,622,648.03 = 1.5022 → also flips; without TXN-P3-0028: 0.7633 → also flips; without TXN-P3-0001: 1.7136 → still breach (no flip).
- Evidence = TXN-P3-0002: it is the entire numerator and the springing trigger — the primary flip.

**6.2** Revenue = 8,104,772.36 (TXN-P3-0010 only; no auditor reclassifications) ≥ $6,500,000.00 → **COMPLIANT**.
R3: with TXN-P3-0010: 8,104,772.36 compliant; without TXN-P3-0010: 0 < 6,500,000 → breach — VERDICT FLIPS → evidence = TXN-P3-0010.

**6.3** Related parties = {Turan Capital LLP}. Payments in their favour in 2025: TXN-P3-0001 = 264,117.82. Sum = **264,117.82** ≤ $400,000.00 → **COMPLIANT**. (Trap avoided: Shymkent Plant Services LLP at 22.9% is NOT related; its −4,218,006.51 payment excluded — including it would have shown 4,482,124.33 > 400,000.)
R3: removing TXN-P3-0001 gives 0 — still compliant; no single txn flips the verdict → evidence = null.

## Verdicts

| Clause | Metric | Threshold | Actual (raw) | Actual (2dp) | Status | Evidence txn |
|---|---|---|---|---|---|---|
| 6.1 | Financing inflows / EBITDA | ≤ 1.70x (springing, inflows > $4.0M) | 1.8690505997 | 1.87 | **BREACH** | TXN-P3-0002 |
| 6.2 | Revenue-category receipts | ≥ $6,500,000.00 | 8,104,772.36 | 8,104,772.36 | **COMPLIANT** | TXN-P3-0010 |
| 6.3 | Restricted payments to related parties | ≤ $400,000.00 | 264,117.82 | 264,117.82 | **COMPLIANT** | null |
