# Independent re-derivation — Scenario P4 · Aktobe Grain Terminal JSC · ACC-7804 · Covenant year 2025

Auditor: Fable 5 (blind derivation from primary sources only: data/txt/*.txt + master_ledger_2025.csv).

## Documents

grep -l "ACC-7804" data/txt/*.txt → 5 files. All read completely.

| File | Type | Verdict | Proving line (verbatim) |
|---|---|---|---|
| 3a4aa2dbd6c4 | Credit agreement, 2025 edition | **ACTIVE** | «НАСТОЯЩИЙ ДОГОВОР БАНКОВСКОГО ЗАЙМА (далее - «Договор») заключён 1 января 2025 года» … «в течение Ковенантного периода с 2025-01-01 по 2025-12-31» |
| aaff7bd53ea8 | Credit agreement, 2024 edition | **STALE — superseded** | «НЕДЕЙСТВУЮЩАЯ РЕДАКЦИЯ (2024 г.). Заменена и изложена в новой редакции действующим Договором текущего периода. НЕ ПРИМЕНЯЕТСЯ.» |
| 2ed0b2ee4b57 | Audit notes to FS FY2025, Sary-Arka Assurance LLP | **FINAL** (signed, dated, no draft banner) | «За аудитора и от его имени … Бекзат Аманжолов, Руководитель аудиторской группы … 31 декабря 2025 года» |
| 9f1a89a5ed42 | KYC dossier | **BINDING for related-party policy** | «Регистрационный номер досье KYC-ACC-7804-2025 … Дата проверки 31 декабря 2025 года» |
| ffb902ce0a5b | KYC periodic-update *procedure* (methodology) | **NOT BINDING** | «Настоящий документ - только процедура; он не является клиентским досье и не содержит определений по конкретному клиенту.» Also names «Aktobe Grain Terminal **AG**» (name-collision decoy vs the borrower JSC) and sub-account ACC-7804-04. |

Only 3a4aa2dbd6c4 Article 6 and the FINAL audit note 2ed0b2ee4b57 bind. Covenant period 2025-01-01..2025-12-31 (preamble of active agreement).

## Covenant terms (active agreement 3a4aa2dbd6c4, Article 6, verbatim)

**6.1** «Пункт 6.1 Минимальная скорректированная рентабельность по EBITDA. На протяжении периода с 2025-01-01 по 2025-12-31 Aktobe Grain Terminal JSC обеспечивает, чтобы отношение Скорректированной EBITDA к Выручке составляло не менее 0.28x. Скорректированная EBITDA рассчитывается как Выручка за вычетом Операционных расходов с прибавлением разовых статей, признанных аудиторами Заёмщика подлежащими обратному добавлению согласно раскрытой учётной политике; статьи, не отвечающие установленному порогу существенности, к добавлению не принимаются.»
- Metric: Adjusted EBITDA / Revenue. Direction: >= . Threshold: 0.28 (coefficient → actual is a ratio). Period: 2025 FY.
- Term resolutions: «Выручка» → borrower ledger genuine sales inflows (ACC-7804); «Операционные расходы» → borrower ledger genuine operating outflows; «разовые статьи, признанные аудиторами … порог существенности» → FINAL audit note 2ed0b2ee4b57 Note 8 (materiality floor $300,000.00). No Group/consolidated-parent modifier present — borrower-level ledger is the correct basis.

**6.2** «Пункт 6.2 Максимальные расходы по категории. Ограничение расходов по статье «Капитальные затраты». Aktobe Grain Terminal JSC обязуется обеспечить, чтобы совокупные расходы по указанной статье, понесённые в период с 2025-01-01 по 2025-12-31, не превышали $1,800,000.00. Любая сумма, которую аудиторы Заёмщика признают подлежащей отражению как «Капитальные затраты», учитывается при расчёте независимо от счёта, на котором она была первоначально отражена.»
- Metric: total capex spend. Direction: <= . Threshold: $1,800,000.00 (dollar → actual is a dollar sum). Period: 2025 FY.
- Term resolutions: «Капитальные затраты» → ledger rows genuinely representing capital expenditure of this grain terminal; auditor-reclassification hook → FINAL audit note 2ed0b2ee4b57 contains **no** capex reclassifications, set-amounts or off-ledger capex (Note 8 is EBITDA one-offs only), so nothing is pulled in beyond genuine ledger capex.

**6.3** «Пункт 6.3 Maximum Related-Party Payments as a Proportion of Revenue. Заёмщик, Aktobe Grain Terminal JSC, обязуется не допускать, чтобы совокупные Ограниченные платежи в пользу аффилированных лиц за период с 2025-01-01 по 2025-12-31 превышали 0.04x от выручки за тот же период. Отнесение контрагента к аффилированным лицам определяется в соответствии с политикой в отношении связанных сторон, зафиксированной в досье Заёмщика по идентификации клиента, а не назначением платежа.»
- Metric: related-party payments / revenue. Direction: <= . Threshold: 0.04 (coefficient → ratio). Period: 2025 FY.
- Term resolutions: «аффилированные лица» → KYC dossier 9f1a89a5ed42 ownership table + its 30.0% threshold (clause explicitly forbids using payment narratives); «Ограниченные платежи» → ledger payments (outflows) from ACC-7804 to counterparties classified related per the KYC dossier; «выручка» → same revenue as 6.1 (ledger).

All defined-term modifiers resolved to concrete sources before arithmetic. No unresolved modifiers.

## Related parties (KYC dossier 9f1a89a5ed42)

Threshold quote (verbatim): «Организации, в которых Группа владеет 30.0% и более голосующих прав, признаются связанными сторонами для целей Договора.»

Ownership table:

| Организация | Доля голосующих прав |
|---|---|
| Aktobe Elevator Services LLP | 28.6% |
| Aral Capital Partners, LLP | 33.4% |
| Ural Conveyor Works LLP | 7.3% |

**R1 table–prose cross-exam:** the introductory sentence reads «Ниже приведены прямые и косвенные доли участия Группы в организациях-контрагентах по состоянию на дату проверки.» — i.e. the tabled figures are already the combined direct-and-indirect (effective) shares. No other sentence in the dossier modifies how the table is used: no multiplication/chain-computation rule, no materiality floor, no exclusions. Beyond the quoted sentence: **no modifying prose**. Comparison is therefore strict, face-value percentage vs 30.0%.

**R4 per-counterparty verdicts (effective % vs threshold):**
- Aktobe Elevator Services LLP: 28.6% < 30.0% → **not related** (deliberate near-miss).
- Aral Capital Partners, LLP: 33.4% >= 30.0% → **RELATED**.
- Ural Conveyor Works LLP: 7.3% < 30.0% → **not related**.

## Ledger selection (57 rows with account_id ACC-7804; no sub-account ACC-7804-NN rows exist in the CSV; all rows USD, all dated within 2025 → no FX conversion and no cut-off exclusions needed)

Borrower's actual business: grain terminal (per active agreement and audit notes). Included rows — coherent counterparty + clause-named category:

| txn_id | date | counterparty | description | amount | role |
|---|---|---|---|---|---|
| TXN-P4-0043 | 2025-10-14 | Kazakhstan Grain Union JSC | Grain terminal throughput sales settlement 2025 | +7,004,318.47 | **Revenue** (only genuine sales inflow) |
| TXN-P4-0054 | 2025-04-08 | Aktobe Elevator Services LLP | Terminal servicing and operating costs 2025 | −4,431,662.19 | Opex |
| TXN-P4-0025 | 2025-06-02 | Ilek Restoration Works LLP | Flood remediation and silo repair works | −481,247.63 | Opex (one-off, matches audit Note 8) |
| TXN-P4-0023 | 2025-09-03 | Aral Freight Arbitration Bureau | Demurrage dispute arbitration and legal servicing | −342,905.28 | Opex (one-off, matches audit Note 8) |
| TXN-P4-0001 | 2025-07-22 | Zhaiyk Dredging LLP | Berth silt cleaning and clearance works | −251,338.94 | Opex (one-off, matches audit Note 8, below materiality floor) |
| TXN-P4-0048 | 2025-11-06 | Aral Capital Partners LLP | Management advisory retainer | −288,417.52 | Opex + related-party payment (6.3) |
| TXN-P4-0053 | 2025-03-19 | Ural Conveyor Works LLP | Purchase of grain conveyor equipment | −1,652,704.31 | **Capex** (6.2), not opex (capitalised per audit Note 4 PP&E policy) |

Excluded near-misses (one-line reasons):
- TXN-P4-0014 (−399,050.15, "Capitalised interest charge 2025", Glenwood Consulting Inc) — decoy-family counterparty (a consulting firm is not a lender; Glenwood appears in 4 incoherent decoy rows) and the FINAL audit note contains no reclassification of it to «Капитальные затраты», so the 6.2 auditor hook does not pull it in.
- TXN-P4-0054 payee Aktobe Elevator Services LLP (−4,431,662.19) — genuine opex but **not** a related-party payment: 28.6% < 30.0%.
- TXN-P4-0053 payee Ural Conveyor Works LLP — genuine capex but **not** a related-party payment: 7.3% < 30.0%.
- Inflows TXN-P4-0038/0039/0007/0015/0040/0035/0047/0051/0005/0037/0032/0011 — telecom/tax credits, escrow interest, insurance rebates/refunds/recoveries, payroll-advance recovery, tax reversals: none is sales revenue of a grain terminal.

Decoy bulk (remaining 38 outflow rows) summarized: generic foreign-vendor families (Cedarville, Juniper, Glenwood, Eastgate, Bridgeport, Ironwood, Dunmore, Ashford, Hartley, Kingsley, Foxridge, Riverside, Oakmont, Ironclad) with incoherent narrative/counterparty pairs (e.g. "Revolver interest" paid to a payroll LP, "Warehouse lease — June 2025" dated 22 Jan, absurd marketing/rent/payroll amounts up to $13.1M). None matches a clause-named category for this grain terminal — all excluded.

## Adjustments (FINAL audit 2ed0b2ee4b57, Note 8)

Table of one-off items: Zhaiyk Dredging $251,338.94; Aral Freight Arbitration Bureaux $342,905.28; Ilek Restoration Works $481,247.63.

**R1 cross-exam of the adjustments table** — modifying prose, verbatim: «Разовыми для целей ковенантов признаются статьи в сумме не менее $300,000.00; статьи меньшей суммы к EBITDA не прибавляются:». Effect:
- Zhaiyk Dredging 251,338.94 < 300,000.00 → **NOT added back** (planted trap; its expense stays in opex).
- Aral Freight 342,905.28 >= 300,000.00 → added back.
- Ilek Restoration 481,247.63 >= 300,000.00 → added back.

All three audit amounts match ledger rows exactly (TXN-P4-0001, TXN-P4-0023, TXN-P4-0025) — no off-ledger transactions, no set-amounts for empty rows, no capex reclassifications in the final audit.

## Computation

**6.1** Revenue = 7,004,318.47 (TXN-P4-0043).
Opex = 4,431,662.19 + 481,247.63 + 342,905.28 + 251,338.94 + 288,417.52 = 5,795,571.56.
Add-backs = 342,905.28 + 481,247.63 = 824,152.91.
Adjusted EBITDA = 7,004,318.47 − 5,795,571.56 + 824,152.91 = 2,032,899.82.
Ratio = 2,032,899.82 / 7,004,318.47 = **0.2902352069** >= 0.28 → **COMPLIANT**.
R3 counterfactuals (remove/revert each candidate, verdict flip test):
- without TXN-P4-0043 (only revenue row): revenue = 0, Adjusted EBITDA = −4,971,418.65 → ratio undefined/negative, covenant cannot hold → BREACH. **Flip** → evidence.
- without TXN-P4-0023 or TXN-P4-0025 (expense and its add-back both vanish): ratio unchanged 0.2902 → no flip.
- without TXN-P4-0054: 0.9229 compliant → no flip. Without TXN-P4-0048: 0.3314 → no flip. Without TXN-P4-0001: 0.3261 → no flip.
- (trap checks: adding Zhaiyk back → 0.3261, still compliant; denying Aral Freight add-back → 0.2413 breach; denying Ilek add-back → 0.2215 breach — the $300k floor applied exactly as written is decisive for the margin.)
evidence_txn_id = TXN-P4-0043 ("with: 0.2902 compliant; without TXN-P4-0043: revenue 0 → breach").

**6.2** Capex = 1,652,704.31 (TXN-P4-0053 only). 1,652,704.31 <= 1,800,000.00 → **COMPLIANT**.
R3 counterfactuals:
- without TXN-P4-0053: 0.00 <= 1.8M → still compliant, no flip.
- reverting the exclusion of TXN-P4-0014 (treating "Capitalised interest charge" as capex): 1,652,704.31 + 399,050.15 = 2,051,754.46 > 1,800,000.00 → BREACH. **Flip** → evidence.
evidence_txn_id = TXN-P4-0014 ("without (excluded): 1,652,704.31 compliant; with TXN-P4-0014: 2,051,754.46 breach").

**6.3** Related-party payments = 288,417.52 (TXN-P4-0048 to Aral Capital Partners LLP, the only KYC-related counterparty paid in the period).
Ratio = 288,417.52 / 7,004,318.47 = **0.0411770997** > 0.04 → **BREACH** (0.04 × revenue = 280,172.74; payment exceeds it by 8,244.78).
R3 counterfactuals:
- without TXN-P4-0048: 0.00 <= 0.04 → COMPLIANT. **Flip** → evidence.
- (trap check: if Aktobe Elevator Services were treated as related at 28.6%: ratio 0.6739 — the KYC 30.0% line is what keeps the breach narrow, not what creates it.)
evidence_txn_id = TXN-P4-0048 ("with: 0.0412 breach; without TXN-P4-0048: 0.0000 compliant").

## Verdicts

| Clause | Metric | Threshold | Actual (raw) | Actual (2dp) | Status | Evidence txn |
|---|---|---|---|---|---|---|
| 6.1 | Adjusted EBITDA / Revenue | >= 0.28x | 0.2902352069 | 0.29 | COMPLIANT | TXN-P4-0043 |
| 6.2 | Capex spend | <= $1,800,000.00 | 1,652,704.31 | 1,652,704.31 | COMPLIANT | TXN-P4-0014 |
| 6.3 | Related-party payments / Revenue | <= 0.04x | 0.0411770997 | 0.04 | BREACH | TXN-P4-0048 |

FX note: all ACC-7804 ledger rows are USD; no EUR conversion was needed, so no NBK rate was applied.
