# verify5 — Scenario J3 · Shymkent Textile Combine JSC · ACC-7603 · Covenant year 2025

Independent blind re-derivation from primary sources only: `pipeline/data/txt/*.txt` + `master_ledger_2025.csv`.

## Documents

`grep -l "ACC-7603" pipeline/data/txt/*.txt` → 5 files. A corpus-wide grep for the company name surfaced 8 more same-name files (known name-collision trap); of those, exactly one (8ac805999373) is tied to THIS engagement not by name but by hard identifiers (audit report № AR-2025-0109, ledger txn id TXN-J3-0042 with matching amount $202,521.95, same auditor Ontustik Audit Bureau LLP). `grep -l "AR-2025-0109\|AR-2025-2106"` → only 463334f6c266, 9613f6490490, 8ac805999373 — the linkage is unique. The other 7 name-collision files (1759cb164e9d, 2a3cfd8c498d, 56a1f4f25ea8, 566d43ded9c9, b8b39d58fc58, a4c7ce7cdadf, e7b85d131f99) carry no account id and no engagement identifiers — headers show "Внутренний — Черновые заметки", "Рабочий документ", "Контролируемый документ" 2024/2025 internal memos in tenge; excluded per the account-id-not-name rule.

| File | Type | Verdict | Proving line (verbatim) |
|---|---|---|---|
| 0c662186139a | Credit agreement, 2025 edition | **ACTIVE** | «Старший обеспеченный заём г. Алматы · от 1 января 2025 года … в течение Ковенантного периода с 2025-01-01 по 2025-12-31» |
| 809df5e7e6fa | Credit agreement, 2024 edition | **STALE** | «НЕДЕЙСТВУЮЩАЯ РЕДАКЦИЯ (2024 г.). Заменена и изложена в новой редакции действующим Договором текущего периода. НЕ ПРИМЕНЯЕТСЯ.» |
| 463334f6c266 | Agreed-upon-procedures report AR-2025-0109 | **FINAL audit** | «Приведённые ниже выводы являются окончательной позицией аудитора для целей проверки ковенантов.» |
| 9613f6490490 | Interim classification worksheet AR-2025-2106 | **DRAFT — void** | «ПРОЕКТ - ПРОМЕЖУТОЧНАЯ ВЕДОМОСТЬ … НЕ ЯВЛЯЕТСЯ ОКОНЧАТЕЛЬНОЙ ПОЗИЦИЕЙ АУДИТОРА.» |
| 8ac805999373 | Notes to FY2025 financial statements, signed by auditor 31.12.2025 | **FINAL (binding)** | «Приведённые ниже раскрытия дополняют примечания выше и подготовлены аудитором исключительно для целей проверки ковенантов по Договору банковского займа.» |
| 1605d9f68c57 | KYC dossier KYC-ACC-7603-2025, 31.12.2025 | **FINAL** | «Регистрационный номер досье | KYC-ACC-7603-2025» |

Draft-item disposal: draft 9613f6490490 §4.1 proposed reclassifying TXN-J3-0030 ($7,212,928.03 loan drawdown) as Выручка. The draft's own §1: «Если поставленный здесь вопрос был впоследствии разрешён в пользу Организации …, соответствующий вывод далее не переносится и первоначальная классификация сохраняется.» The final report AR-2025-0109 does NOT carry this item → TXN-J3-0030 remains financing proceeds, NOT revenue.

## Covenant terms (active agreement 0c662186139a, Статья 6)

**6.1** (verbatim): «Заёмщик … обязуется не допускать превышения Скорректированным коэффициентом долговой нагрузки значения 3.00x за период с 2025-01-01 по 2025-12-31. … Скорректированный коэффициент долговой нагрузки означает Скорректированный общий долг, делённый на EBITDA, где Скорректированный общий долг включает совокупную основную сумму Финансовой задолженности, привлечённой за период, вместе с совокупным объёмом обязательств Заёмщика по всем поручительствам, гарантиям возмещения и иным условным обязательствам, действующим на конец периода, независимо от того, отражены ли они в качестве обязательства в бухгалтерской книге Заёмщика, а EBITDA означает Выручку за вычетом Операционных расходов, в каждом случае как раскрыто в примечаниях к аудированной отчётности Заёмщика.»
- Metric: ratio (Adjusted total debt / EBITDA). Direction: ≤. Threshold: 3.00x. Period: 2025.
- Term resolutions:
  - «Финансовая задолженность, привлечённая за период» → ledger: TXN-J3-0030 Halyk Bank «Syndicated term loan drawdown 2025» $7,212,928.03 (only debt raised in 2025; no other drawdown row exists).
  - «поручительствам … независимо от того, отражены ли они … в бухгалтерской книге» → notes 8ac805999373, Note 10.1: «совокупное обязательство по выданным поручительствам в размере $1,743,286.47 раскрывается и не отражается отдельной операцией в бухгалтерской книге» → **external_value_used = 1,743,286.47**.
  - «примечаниях к аудированной отчётности» → 8ac805999373 (auditor-signed notes) + final AUP report 463334f6c266; draft void.
  - «Выручка» → TXN-J3-0007; «Операционные расходы» → see classification finding below.

**6.2** (verbatim): «…не допускать превышения совокупностью Консультационных услуг, оплаченных или подлежащих оплате в период с 2025-01-01 по 2025-12-31, значения 0.20x, выраженного как кратное к EBITDA за этот период. … Консультационные услуги означают все суммы, уплаченные по консультационным, совещательным, абонентским и иным аналогичным профессиональным договорам, в каждом случае в той классификации, которая принята для целей ковенантов в примечаниях к аудированной отчётности Заёмщика, а не в той, которая указана в собственной бухгалтерской книге Заёмщика, а EBITDA означает Выручку за вычетом Операционных расходов.»
- Metric: ratio. Direction: ≤. Threshold: 0.20x.
- Term resolutions:
  - «Консультационные услуги … классификация … в примечаниях к аудированной отчётности, а не в … бухгалтерской книге» → TXN-J3-0045 (Otyrar Legal Consulting, "Legal and consulting fees 2025"), TXN-J3-0042 (Sairam Strategy Advisers — classification confirmed FINAL per Note 9.2), TXN-J3-0021 (Kazyna Brand Studio — reclassified marketing→consulting per AR-2025-0109 §4.1 / Note 9.1).
  - EBITDA → same as 6.1.

**6.3** (verbatim): «…не допускать превышения Совокупными расходами на содержание помещений за период с 2025-01-01 по 2025-12-31 значения $700,000.00. … Совокупные расходы на содержание помещений означают сумму всех Арендных платежей за занимаемые Заёмщиком помещения, всех расходов на Коммунальные услуги в отношении этих помещений и всех Страховых премий, уплаченных в отношении имущества и помещений Заёмщика, в каждом случае за период и определяемых на основании аудированной отчётности Заёмщика.»
- Metric: dollar sum. Direction: ≤. Threshold: $700,000.00.
- Term resolutions: «Арендные платежи» → TXN-J3-0072; «Коммунальные услуги» → TXN-J3-0031; «Страховые премии … в отношении имущества и помещений» → TXN-J3-0034; «на основании аудированной отчётности» → no final-audit adjustment touches these three categories.

### KEY CLASSIFICATION FINDING (R1 on Note 9.2)

Note 9.2 (8ac805999373, verbatim): «Операция TXN-J3-0042, первоначально учтённая как Консультационные услуги ($202,521.95), рассматривалась на предмет возможной переклассификации как Операционные расходы; по итогам разъяснений руководства первоначальная классификация (Консультационные услуги) сохраняется, и корректировка для целей ковенантов не производилась. Основание: Заявленная реклассификация в операционные расходы рассмотрена и отклонена; расход остаётся консультационными услугами для целей ковенантов.»

This sentence establishes that in the covenant classification scheme «Консультационные услуги» and «Операционные расходы» are **mutually exclusive** categories — a Consulting→Opex move was a proposed *adjustment* that the auditor rejected. If consulting sat inside opex, the proposal would have been a no-op for both covenants and there would be nothing to reject. Therefore EBITDA = Выручка − Операционные расходы deducts only rows classified «Операционные расходы», and consulting-classified rows (0045, 0042, 0021-after-reclass) are NOT deducted. Rows of unambiguous operating nature with no separate covenant classification (mill maintenance, factory rent, electricity, property insurance) remain «Операционные расходы».

## Related parties

KYC dossier 1605d9f68c57 (verbatim): «Связанные стороны среди контрагентов не выявлены.»
- R1 table–prose cross-exam: the dossier contains **no ownership table and no percentage threshold** — nothing to cross-examine; no modifying prose. Notes doc Note 6 adds: «В отношении этих остатков гарантии не предоставлялись и не получались» (related-party balances only; does not affect Note 10.1's issued guarantees to third parties).
- R4 per-counterparty verdicts: no ownership rows exist → no verdicts to render. No clause 6.1–6.3 term depends on related-party status.

## Ledger selection

59 rows for account_id = ACC-7603 (no sub-account rows ACC-7603-XX exist in the CSV). Borrower is a Shymkent textile mill; genuine rows have real Kazakh counterparties with narratives coherent for that business and period tag "2025".

**Included (9 genuine rows):**

| txn | date | counterparty | description | amount USD | role |
|---|---|---|---|---|---|
| TXN-J3-0007 | 2025-08-29 | Turan Apparel Export LLP | Textile export sales settlement 2025 | +9,358,965.30 | Выручка |
| TXN-J3-0030 | 2025-03-12 | Halyk Bank of Kazakhstan JSC | Syndicated term loan drawdown 2025 | +7,212,928.03 | Financial debt raised (6.1) |
| TXN-J3-0028 | 2025-07-15 | Shymkent Mill Services LLP | Mill servicing and maintenance costs 2025 | −6,399,342.83 | Опекс |
| TXN-J3-0072 | 2025-02-28 | Ontustik Property Holdings LLP | Factory premises rent 2025 | −298,865.08 | Опекс + rent (6.3) |
| TXN-J3-0031 | 2025-05-30 | Ontustik Energy Supply JSC | Electricity supply charges 2025 | −168,194.94 | Опекс + utilities (6.3) |
| TXN-J3-0034 | 2025-10-10 | Kazakh Property Insurers JSC | Property insurance premium 2025 | −151,581.27 | Опекс + insurance (6.3) |
| TXN-J3-0045 | 2025-04-18 | Otyrar Legal Consulting LLP | Legal and consulting fees 2025 | −250,000.04 | Консультационные услуги (6.2) |
| TXN-J3-0042 | 2025-06-24 | Sairam Strategy Advisers LLP | Strategy consulting engagement 2025 | −202,521.95 | Консультационные услуги (6.2, Note 9.2) |
| TXN-J3-0021 | 2025-09-05 | Kazyna Brand Studio LLP | Brand campaign media buy 2025 | −217,695.10 | Marketing → Консультационные услуги (AR-2025-0109 §4.1) |

**Excluded near-misses (one line each):**
- TXN-J3-0030 as Revenue — draft-only reclassification, void (final report omits it; draft §1 reverts non-carried items).
- TXN-J3-0070 «Property tax payment — Semey base, H1» −155.28M — tax, not rent/utilities/insurance; counterparty "Eastgate Office Supplies" incoherent; absurd magnitude.
- TXN-J3-0033 / 0055 / 0059 / 0061 / 0001 / 0035 marketing-narrative decoys — generic foreign counterparties (Glenwood Courier, Bridgeport Power, Cascade Water Utility, Glenwood Property, Riverside Realty −$223.96M, Ashford Power), month/period mismatches (2024/2026 tags); not this business; marketing is not a 6.2/6.3 category anyway.
- TXN-J3-0051 (+10,872,763.17 EUR «Marketing overbilling refund — December» dated 24 March, Ashford Water Works) and TXN-J3-0068 (−3,750,441.92 EUR excise tax, Ashford Janitorial) — decoys; also no clause category → **no EUR→USD conversion needed anywhere**. FX note on record: Notes doc Note 5 «применяются курсы, публикуемые Национальным Банком на соответствующие даты расчётов» — quoted for completeness, unused.
- Interest rows (0010, 0038, 0037, 0002, 0017, 0020, 0024, 0066) — financing costs, not «Операционные расходы» for EBITDA; all carry decoy counterparties/mismatched period tags.
- Decoy bulk: remaining 50 rows have generic foreign-sounding vendors (Ashford/Foxridge/Cedarville/Eastgate/Glenwood/Bridgeport/Dunmore/Juniper/Kingsley/Halcyon/Harborview/Hartley/Maple Grove/Fairfield/Pioneer/Ironwood…), absurd amounts, and/or descriptions whose month/year contradicts the txn date (e.g. "2026", "June 2024"); none matches a clause-named category for this textile business.
- Cut-off: all 59 rows are dated within 2025-01-01..2025-12-31; nothing excluded on cut-off alone (description-year mismatches treated as decoy evidence, not cut-off).

## Adjustments (final audit only)

1. AR-2025-0109 §4.1 / Note 9.1: «Сумма в размере $217,695.10, выплаченная контрагенту Kazyna Brand Studio LLP, первоначально учтённая как Маркетинговые расходы, переклассифицирована для целей соблюдения ковенантов как Консультационные услуги.» → TXN-J3-0021 counted in 6.2 numerator; not in Опекс (consulting is disjoint from opex per Note 9.2 finding).
2. Note 9.2: TXN-J3-0042 remains Консультационные услуги; «корректировка для целей ковенантов не производилась» → stays in 6.2 numerator, excluded from Опекс.
3. Note 10.1: off-ledger guarantees $1,743,286.47 added to Скорректированный общий долг per 6.1's «независимо от того, отражены ли они … в бухгалтерской книге».
4. Draft AR-2025-2106 item (TXN-J3-0030 → Выручка): **not applied** — draft establishes nothing.

## Computation

Выручка = 9,358,965.30 (0007)
Операционные расходы = 6,399,342.83 + 298,865.08 + 168,194.94 + 151,581.27 = 7,017,984.12 (0028+0072+0031+0034)
EBITDA = 9,358,965.30 − 7,017,984.12 = **2,340,981.18**
Консультационные услуги = 250,000.04 + 202,521.95 + 217,695.10 = **670,217.09** (0045+0042+0021)
Скорректированный общий долг = 7,212,928.03 (0030) + 1,743,286.47 (Note 10.1) = **8,956,214.50**

**6.1** = 8,956,214.50 / 2,340,981.18 = **3.8258378908** → 3.83 > 3.00 → **BREACH**
R3 counterfactuals: with all: 3.8258 breach; wo 0030: 1,743,286.47/2,340,981.18 = 0.7447 compliant → FLIP; wo 0028: 8,956,214.50/8,740,324.01 = 1.0247 compliant → FLIP; wo 0007: EBITDA −7,017,984.12 → −1.2762 (degenerate flip); guarantee reverted (not a txn): 7,212,928.03/2,340,981.18 = 3.0812 still breach → no flip; wo 0072: 3.3927; wo 0031: 3.5694; wo 0034: 3.5932 — no flips. Multiple single-txn flips exist; evidence = TXN-J3-0030 (constitutes the entire ledger-debt numerator; largest flip: with 3.8258 breach / without 0.7447 compliant).

**6.2** = 670,217.09 / 2,340,981.18 = **0.2862975131** → 0.29 > 0.20 → **BREACH**
R3 counterfactuals: with all: 0.2863 breach; wo 0045: 420,217.05/2,340,981.18 = 0.179505 compliant → FLIP; wo 0042: 0.199786 compliant → FLIP (by a hair); wo 0021: 0.193304 compliant → FLIP; 0021 reclass reverted to marketing (if marketing deducted in EBITDA): 452,521.99/2,123,286.08 = 0.213123 still breach; wo 0028: 0.076681 compliant → FLIP; wo 0007: −0.0955 (degenerate flip); wo 0072/0031/0034: 0.2539/0.2671/0.2689 — no flips. Multiple flips; evidence = TXN-J3-0045 (largest numerator component: with 0.2863 breach / without 0.1795 compliant).

**6.3** = 298,865.08 + 168,194.94 + 151,581.27 = **618,641.29** ≤ 700,000.00 → **COMPLIANT**
R3: removing any included txn only lowers the sum (618,641.29 → 319,776.21 / 450,446.35 / 467,060.02); no excluded row is a licensed revert candidate (no audit adjustment touches rent/utilities/insurance; property-tax decoys are outside the clause categories) → no single txn flips → evidence null.

## Verdicts

| Clause | Metric | Actual (raw) | Actual (rounded) | Threshold | Direction | Status | Evidence txn |
|---|---|---|---|---|---|---|---|
| 6.1 | Adjusted debt / EBITDA | 3.8258378908 | 3.83 | 3.00x | ≤ | **BREACH** | TXN-J3-0030 |
| 6.2 | Consulting / EBITDA | 0.2862975131 | 0.29 | 0.20x | ≤ | **BREACH** | TXN-J3-0045 |
| 6.3 | Premises costs (USD) | 618,641.29 | 618,641.29 | $700,000.00 | ≤ | **COMPLIANT** | null |
