# Verify5 — Scenario S2 · Aktobe Cement JSC · ACC-7002 · Covenant year 2025

Independent re-derivation from primary sources only: /pipeline/data/txt/*.txt + master_ledger_2025.csv.

## Documents

grep -l "ACC-7002" matched 7 files. All read completely.

| File | Type | Verdict | Proving line (verbatim) |
|---|---|---|---|
| 0dcaec5bcb35 | Credit agreement, 2024 edition | STALE — does not bind | «НЕДЕЙСТВУЮЩАЯ РЕДАКЦИЯ (2024 г.). Заменена и изложена в новой редакции действующим Договором текущего периода. НЕ ПРИМЕНЯЕТСЯ.» |
| 9d530e74281f | Credit agreement, dated 1 Jan 2025 | ACTIVE | «…в течение Ковенантного периода с 2025-01-01 по 2025-12-31» — no supersession banner; later edition than the 2024 doc it replaces |
| 58e2e1277a4d | Agreed-upon-procedures report AR-2025-0111 (Kokshe Audit Group LLP) | FINAL — binds | «Приведённые ниже выводы являются окончательной позицией аудитора для целей проверки ковенантов.» |
| 5db12e870ef7 | Notes to FS FY2025, signed by audit partner 31 Dec 2025 | FINAL — binds | «АУДИТОРСКОЕ ДЕЛО №ACC-7002/2025 ФИН. ГОД … Приведённые ниже раскрытия … подготовлены аудитором исключительно для целей проверки ковенантов.» |
| 7a6e8d728a7f | Interim classification schedule AR-2025-6533 | DRAFT — establishes nothing | «ПРОЕКТ - ПРОМЕЖУТОЧНАЯ ВЕДОМОСТЬ. Направлена для обсуждения и заменена окончательным отчётом … НЕ ЯВЛЯЕТСЯ ОКОНЧАТЕЛЬНОЙ ПОЗИЦИЕЙ АУДИТОРА.» |
| b105665c690e | KYC dossier KYC-ACC-7002-2025 | FINAL compliance dossier | «Досье «Знай своего клиента» (KYC) … Счёт ACC-7002» |
| dbb29514d80c | Treasury memo TRE-ACC-7002-2025 | Working doc; sole source of covenant FX rate | «Суммы в валютах, отличных от доллара США, пересчитываются для целей проверки ковенантов по следующим курсам: 1 EUR = $1.08. Указанные курсы применяются на протяжении всего ковенантного периода.» |

Covenant period per ACTIVE agreement preamble: 2025-01-01..2025-12-31 (matches default).

## Covenant terms (ACTIVE agreement 9d530e74281f, Статья 6, verbatim)

**6.1** «Заёмщик, Aktobe Cement JSC, обязуется не допускать, чтобы совокупный объём расходов по статье «Капитальные затраты» за период с 2025-01-01 по 2025-12-31 превышал $3,000,000.00. Для целей настоящего ковенанта расходы классифицируются в соответствии с аудированной финансовой отчётностью Заёмщика; любая сумма, переклассифицированная аудиторами Заёмщика в категорию «Капитальные затраты», включается в настоящий расчёт независимо от её первоначального отражения в учёте Заёмщика.»
- Metric: sum of Capex expenses, USD. Direction: ≤ $3,000,000.00. Period 2025.
- Term «аудированной финансовой отчётностью Заёмщика» → resolved to the FINAL audit set: notes 5db12e870ef7 + final AUP report 58e2e1277a4d (AR-2025-0111). Neither reclassifies anything INTO or OUT OF Капитальные затраты. Draft AR-2025-6533's proposed reclass of TXN-S2-0021 out of capex is superseded (see Adjustments).

**6.2** «Для целей настоящей статьи под поступлениями по статье «Выручка» понимаются суммы, отнесённые к данной статье в аудированной финансовой отчётности Заёмщика с учётом переквалификаций, произведённых аудиторами Заёмщика для целей соблюдения ковенантов. Aktobe Cement JSC обязуется поддерживать совокупный объём таких поступлений за период с 2025-01-01 по 2025-12-31 на уровне не менее $5,150,000.00.»
- Metric: sum of Revenue receipts, USD. Direction: ≥ $5,150,000.00. Period 2025.
- Term «переквалификаций, произведённых аудиторами … для целей соблюдения ковенантов» → resolved to final AR-2025-0111 item (4.1): TXN-S2-0010 (2026-01-05) is INCLUDED in covenant period 2025.

**6.3** «Для целей настоящего ковенанта под расходами по статье «Маркетинговые расходы» понимаются суммы, отнесённые к данной статье в аудированной финансовой отчётности Заёмщика, включая суммы, переквалифицированные в неё независимым аудитором Заёмщика, и за вычетом сумм, переквалифицированных аудитором из данной статьи. Aktobe Cement JSC не вправе допускать, чтобы такие совокупные расходы за период с 2025-01-01 по 2025-12-31 превысили $400,000.00.»
- Metric: sum of Marketing expenses, USD. Direction: ≤ $400,000.00. Period 2025.
- Term «переквалифицированные в неё … и за вычетом … из данной статьи» → final docs contain zero marketing reclassifications either way; Note 10.1 (5db12e870ef7) explicitly RETAINS the original classification of TXN-S2-0032.

No clause references Group/consolidated/parent figures, related-party carve-outs, or sub-account exclusions — all defined-term modifiers resolve inside the borrower's own audited docs + ledger. FX modifier (EUR rows) resolves to treasury memo dbb29514d80c: 1 EUR = $1.08 for covenant verification, whole period. (Audited Note 5 mentions NBK rates in the ordinary course of preparation but states no numeric rate; the only concrete covenant-purpose rate in the corpus is the memo's $1.08, which I use and document.)

## Related parties (KYC b105665c690e)

- Threshold quote: none exists — the dossier contains NO ownership table and NO percentage threshold. Its total related-party determination is one sentence: «Связанные стороны среди контрагентов не выявлены.»
- R1 table–prose cross-exam: there is no ownership table to cross-examine; surrounding prose (identification, sanctions screening, source of funds) contains no modifying sentence — **no modifying prose**.
- R4 per-counterparty verdicts: zero rows in the (non-existent) ownership table → no counterparty is related. Consistent with clauses 6.1–6.3, none of which conditions on related-party status anyway.

## Ledger selection

All rows with account_id starting "ACC-7002" extracted from master_ledger_2025.csv: 55 rows, all on ACC-7002 exactly — **no sub-accounts (ACC-7002-0N) exist**, so no affiliate-account question arises.

### Included rows

| Clause | txn_id | date | counterparty | description | amount |
|---|---|---|---|---|---|
| 6.1 | TXN-S2-0021 | 2025-03-14 | Sary-Arka Plant Engineering LLP | Kiln conveyor machinery upgrade | -2,440,629.82 USD |
| 6.1 | TXN-S2-0009 | 2025-08-21 | Rheinkalk Maschinen GmbH | Imported clinker grinding equipment | -553,014.49 EUR → 597,255.6492 USD @1.08 |
| 6.2 | TXN-S2-0037 | 2025-11-20 | Astana Infrastructure Holding JSC | Bulk cement sales — Q4 deliveries | +4,598,755.85 USD |
| 6.2 | TXN-S2-0010 | 2026-01-05 | Caspian Ports Authority JSC | Cement export sales settlement — January 2026 shipment | +617,743.11 USD (off-period; included by FINAL audit AR-2025-0111 (4.1)) |
| 6.3 | TXN-S2-0032 | 2025-05-09 | Almaty Media Partners LLP | Regional billboard ad campaign | -254,812.36 USD |

Both capex rows are coherent with a cement producer (kiln conveyor; clinker grinding equipment). Both revenue rows are literal cement sales. The marketing row is a genuine ad campaign.

### Excluded near-misses (one-line reasons)

- TXN-S2-0014 "Antenna mast lease" -5,224,890.77: lease/rent expense, not Капитальные затраты; no audit reclass.
- TXN-S2-0055 "Electricity for site lighting — Almaty office 2025" -20,662,389.81 from "Initech Software Licenses Trading House": utilities narrative, absurd size, incoherent counterparty — decoy, not capex/marketing.
- TXN-S2-0028 +2,568,141.95 EUR "Property tax rebate": tax rebate, not Выручка.
- TXN-S2-0051 +3,037,017.74 "Insurance claim reimbursement": not Выручка.
- TXN-S2-0038 +6,189,365.48 / TXN-S2-0047 +3,194,798.20 / TXN-S2-0030 +792,367.49 / TXN-S2-0006 +134,600.90 "Interest income/escrow": interest, not Выручка.
- TXN-S2-0033 +5,117,543.81 "Tax assessment reversal", TXN-S2-0002/0012 tax refunds, TXN-S2-0004 payroll rebate, TXN-S2-0017/0019/0034 interest recoveries, TXN-S2-0045 insurance refund, TXN-S2-0013/0011 deposit returns, TXN-S2-0015/0043 utility credits: none are sales revenue.
- TXN-S2-0048 -10,088,286.06 EUR "Storage unit rent — February" (dated 2025-12-30, month mismatch): rent decoy, no clause category.

### Decoy bulk

Remaining ~35 rows are payroll, rent, utilities, insurance premiums, taxes (VAT/excise/land/social/CIT), and interest payments with foreign-sounding generic counterparties (Glenwood/Foxridge/Dunmore/Ironwood/Cedarville/Eastgate/…), many with month–date mismatches or 2024/2026 references — none matches a clause-named category for a cement producer; all excluded.

Cut-off: only TXN-S2-0010 is dated outside 2025; it enters solely via the final audit's accrual finding. No 2024-dated rows exist on this account.

## Adjustments

1. **FINAL AR-2025-0111 (58e2e1277a4d), item (4.1)**: «Операция TXN-S2-0010, датированная 2026-01-05, включена в ковенантный период 2025 года. Основание: Товары отгружены и риски переданы до конца года; выручка признаётся в ковенантном периоде 2025 года по методу начисления.» → Effect: +617,743.11 USD added to 6.2 revenue.
2. **DRAFT AR-2025-6533 (7a6e8d728a7f), item (4.1)** proposed reclassifying TXN-S2-0021 ($2,440,629.82) from Капитальные затраты to Коммунальные услуги. NOT applied: the draft says of itself «полностью заменяется отчётом о выполнении согласованных процедур … Если поставленный здесь вопрос был впоследствии разрешён в пользу Организации либо были получены дополнительные документы, соответствующий вывод далее не переносится и первоначальная классификация сохраняется.» The FINAL report contains no such reclassification, and its section 2 states «В случаях, когда полученные доказательства не позволили сделать однозначный вывод, первоначальная классификация сохраняется и в настоящем отчёте не приводится.» → TXN-S2-0021 remains Капитальные затраты (its original classification per the draft's own wording «первоначально учтённая как Капитальные затраты»).
3. **Notes 5db12e870ef7, Note 10.1**: «Операция TXN-S2-0032 ($254,812.36, Almaty Media Partners LLP) была запрошена кредитором и проверена; корректировка для целей ковенантов не требуется, и её первоначальная классификация сохраняется.» → Effect: none; confirms 6.3 inclusion at face value.
4. **FX**: TXN-S2-0009 −553,014.49 EUR × 1.08 = −597,255.6492 USD (rate source: treasury memo dbb29514d80c, quoted above). No other clause-relevant EUR rows.

R1 cross-exam of the audit adjustment lists: final report section 2 prose (quoted in item 2 above) modifies use of the draft's list by voiding anything not restated in the final — applied. No materiality floor, no effective-share rule, no other modifying prose in any final document.

## Computation

**6.1 Capex ≤ $3,000,000.00**
- 2,440,629.82 (TXN-S2-0021) + 553,014.49 × 1.08 (TXN-S2-0009 = 597,255.6492) = **3,037,885.4692**
- 3,037,885.4692 > 3,000,000.00 → **BREACH**
- R3 counterfactuals: with all: 3,037,885.47 BREACH; without TXN-S2-0021: 597,255.65 ≤ 3,000,000 COMPLIANT (flip); without TXN-S2-0009: 2,440,629.82 ≤ 3,000,000 COMPLIANT (flip). Both single removals flip; evidence = TXN-S2-0021 (largest contributor; also the row whose draft-vs-final classification decision determines the verdict).

**6.2 Revenue ≥ $5,150,000.00**
- 4,598,755.85 (TXN-S2-0037) + 617,743.11 (TXN-S2-0010, final-audit inclusion) = **5,216,498.96**
- 5,216,498.96 ≥ 5,150,000.00 → **COMPLIANT**
- R3 counterfactuals: with all: 5,216,498.96 COMPLIANT; without TXN-S2-0010: 4,598,755.85 < 5,150,000 BREACH (flip); without TXN-S2-0037: 617,743.11 < 5,150,000 BREACH (flip). Both flip; evidence = TXN-S2-0010 (the marginal audit-driven inclusion that lifts the total over the floor).

**6.3 Marketing ≤ $400,000.00**
- 254,812.36 (TXN-S2-0032) = **254,812.36**
- 254,812.36 ≤ 400,000.00 → **COMPLIANT**
- R3 counterfactuals: with: 254,812.36 COMPLIANT; without TXN-S2-0032: 0.00 ≤ 400,000 still COMPLIANT — no flip → evidence_txn_id = null.

## Verdicts

| Clause | Metric | Threshold | Actual (raw) | Actual (2dp) | Status | Evidence txn |
|---|---|---|---|---|---|---|
| 6.1 | Capex 2025, USD | ≤ 3,000,000.00 | 3,037,885.4692 | 3,037,885.47 | BREACH | TXN-S2-0021 |
| 6.2 | Revenue 2025, USD | ≥ 5,150,000.00 | 5,216,498.96 | 5,216,498.96 | COMPLIANT | TXN-S2-0010 |
| 6.3 | Marketing 2025, USD | ≤ 400,000.00 | 254,812.36 | 254,812.36 | COMPLIANT | null |
