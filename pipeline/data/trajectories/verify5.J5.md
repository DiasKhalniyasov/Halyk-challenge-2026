# Independent re-derivation — Scenario J5 · Altyn Copper Concentrator JSC · ACC-7605 · FY2025

Auditor: verify5 (blind derivation from txt corpus + master_ledger_2025.csv only).
Covenant period: 2025-01-01..2025-12-31 (per active agreement preamble).

## Documents

| File | Type | Verdict | Proving line (verbatim) |
|---|---|---|---|
| 5693ed226545 | Credit agreement, 2024 edition | STALE — not binding | «НЕДЕЙСТВУЮЩАЯ РЕДАКЦИЯ (2024 г.). Заменена и изложена в новой редакции действующим Договором текущего периода. НЕ ПРИМЕНЯЕТСЯ.» |
| 63ca5dd52c6e | Credit agreement, dated 1 Jan 2025 | ACTIVE — binding | «заключён 1 января 2025 года … в течение Ковенантного периода с 2025-01-01 по 2025-12-31» — no supersession banner; covenant year matches. |
| 5fe5f8c6a2fb | Notes to FY2025 financial statements, Saryarka Audit Group LLP | FINAL — binding | «АУДИТОРСКОЕ ДЕЛО №ACC-7605/2025 ФИН. ГОД … Выводы по данному вопросу изложены в отчёте о выполнении согласованных процедур № AR-2025-0104 … Переклассификаций за ковенантный период не требовалось.» |
| 819fd1fdae53 | Agreed-upon-procedures report AR-2025-0104, Saryarka Audit Group LLP | FINAL — binding | «Приведённые ниже выводы являются окончательной позицией аудитора для целей проверки ковенантов. … Настоящий отчёт заменяет любые промежуточные ведомости». Referenced by the final notes (Note 7). |
| e2a42bda15b1 | Interim classification schedule AR-2025-1606 | DRAFT — establishes nothing | «ПРОЕКТ - ПРОМЕЖУТОЧНАЯ ВЕДОМОСТЬ. Направлена для обсуждения и заменена окончательным отчётом … НЕ ЯВЛЯЕТСЯ ОКОНЧАТЕЛЬНОЙ ПОЗИЦИЕЙ АУДИТОРА.» |
| bea5b00b5a13 | KYC dossier KYC-ACC-7605-2025, Halyk Bank compliance | FINAL — binding for related parties | «Регистрационный номер досье KYC-ACC-7605-2025 … Связанные стороны среди контрагентов не выявлены.» |
| 82c3675ff933 | Audited consolidated FS FY2025 of Saryarka Metals Holding JSC (ultimate parent) | FINAL, audited — binding for clause 6.1 external inputs | «We have audited the consolidated financial statements of Saryarka Metals Holding JSC and its subsidiaries … The Group's principal metallurgical operating segment is its copper concentration subsidiary, Altyn Copper Concentrator JSC». Found by corpus-wide grep per R2 (not in the ACC-7605 grep set; matched on borrower name + consolidated context). |

Name-collision note: files 02857eb9f9d9 / 6585a1f22214 mention «Altyn Copper Concentrator TOO» / «Altyn Copper Concentrator LLP» (fleet lease schedules) — different legal entities, no ACC-7605, non-financial; excluded. Files 7bb526721ea2, f1bd5b747cba (brand guide), 8dfef545c817, afc367c8ea94 (town-hall notes: «не обсуждая финансовых результатов»), 9abffc88dea0, ab47529594e6, af565a53d07d (internal process guides) carry no covenant-relevant figures.

## Covenant terms (active agreement 63ca5dd52c6e, Статья 6)

### 6.1 (verbatim)
«Пункт 6.1 Условный лимит капитальных затрат (по долговой нагрузке Группы). Заёмщик, Altyn Copper Concentrator JSC, обязуется не допускать превышения Капитальными затратами за период с 2025-01-01 по 2025-12-31 суммы $1,800,000.00 в любой момент, когда Консолидированный коэффициент долговой нагрузки Группы превышает 3.50x. Для целей настоящего ковенанта Консолидированный коэффициент долговой нагрузки Группы означает консолидированный Общий долг Группы, делённый на консолидированную EBITDA Группы, в каждом случае определяемые по аудированной консолидированной отчётности конечной материнской компании Заёмщика, а не по собственной отчётности Заёмщика; Общий долг включает все процентные заимствования и обязательства по финансовой аренде, как краткосрочные, так и долгосрочные. Настоящее ограничение приостанавливается в любой момент, когда указанный коэффициент не превышает 3.50x.»

Parsed: metric = borrower Capital Expenditures (USD sum) for 2025; direction <=; threshold $1,800,000.00; applicability condition: Group consolidated leverage (Total Debt / EBITDA per audited consolidated FS of the ultimate parent) > 3.50x; suspended when <= 3.50x.

Term resolutions:
- «аудированная консолидированная отчётность конечной материнской компании» → doc 82c3675ff933 (Saryarka Metals Holding JSC consolidated FS FY2025, audited by Meridian Audit Kazakhstan LLP). Borrower ledger is NOT a substitute; consolidated figures taken from Note 7.
- «Общий долг Группы» → Note 7 exact lines: Bank loans and other borrowings non-current $12,307,582.98 + current $16,547,803.45 + Obligations under finance leases non-current $19,699,694.24 + current $47,335,709.98 = $95,890,790.65.
- «консолидированная EBITDA Группы» → Note 7: Operating for the year profit $6,988,910.64 + Depreciation and amortisation expense for the year $18,195,445.38 = $25,184,356.02 (EBIT + D&A; consistent with the consolidated P&L where operating profit is stated after D&A).
- «Капитальные затраты» (borrower) → definition in 6.2 (acquisition/creation/improvement of fixed assets), applied to genuine ACC-7605 ledger rows, FX per final AUP report.

R1 cross-exam of the Note 7 table: surrounding prose — «The following selected figures are presented for informational purposes and are not otherwise reflected as separate line items in the consolidated statements above» — no sentence modifies computation basis, materiality, or exclusions; values match the balance-sheet lines in thousands (12,308k / 16,548k / 19,700k / 47,336k / 6,989k / 18,195k). Used at full precision.

Leverage = 95,890,790.65 / 25,184,356.02 = 3.80755380736553 > 3.50 → the $1.8M capex limit APPLIES for the period.

### 6.2 (verbatim)
«Пункт 6.2 Максимальное отношение капитальных затрат к EBITDA. Заёмщик … обязуется не допускать превышения отношения Капитальных затрат к EBITDA за период с 2025-01-01 по 2025-12-31 значения 0.70x. Для целей настоящего ковенанта Капитальные затраты означают совокупность всех сумм, израсходованных на приобретение, создание или улучшение основных средств за период, пересчитанных в доллары США по валютным курсам, принятым аудиторами Заёмщика для целей ковенантов, а EBITDA означает Выручку за вычетом Операционных расходов за этот период.»

Parsed: metric = Capex / EBITDA (ratio); direction <=; threshold 0.70x; period 2025.
Term resolutions:
- «Капитальные затраты» → genuine ACC-7605 ledger capex rows (below).
- «Выручка», «Операционные расходы» → genuine ACC-7605 ledger rows (below); no reclassifications per final audit («Переклассификаций за ковенантный период не требовалось», 5fe5f8c6a2fb).
- «валютные курсы, принятые аудиторами Заёмщика для целей ковенантов» → final AUP report 819fd1fdae53 §4: «Суммы в валютах, отличных от доллара США, пересчитываются для целей проверки ковенантов по курсу фактического расчёта по операциям соответствующего периода» and (4.1): Nordwerk invoice «81,627.50 EUR урегулирован платежом в долларах США в размере $93,055.35» → actual settlement rate 93,055.35 / 81,627.50 = 1.14 USD/EUR exactly. Applied to the Nordwerk EUR ledger row.

### 6.3 (verbatim)
«Пункт 6.3 Минимальная выручка за вычетом капитальных затрат. Заёмщик … обязуется поддерживать Выручку за вычетом капитальных затрат на уровне не менее $6,000,000.00 за период с 2025-01-01 по 2025-12-31. … Выручка за вычетом капитальных затрат означает Выручку, признанную за период, за вычетом Капитальных затрат, понесённых в этом периоде, в каждом случае определяемых на основании аудированной отчётности Заёмщика и пересчитанных в доллары США по валютным курсам, принятым аудиторами Заёмщика для целей ковенантов.»

Parsed: metric = Revenue − Capex (USD sum); direction >=; threshold $6,000,000.00; period 2025.
Term resolutions: «аудированная отчётность Заёмщика» → final notes 5fe5f8c6a2fb + final AUP 819fd1fdae53 (they set classification finality and FX; no figure overrides, no off-ledger items) applied over genuine ledger rows; FX as in 6.2 (1.14 USD/EUR).

## Related parties

KYC dossier bea5b00b5a13 (KYC-ACC-7605-2025, review date 31 Dec 2025) contains NO ownership table and NO percentage threshold. Its dispositive sentence: «Связанные стороны среди контрагентов не выявлены.» ("No related parties identified among counterparties.")

R1: no table exists → no table–prose conflict possible; the prose itself is the finding. No modifying prose elsewhere in the dossier (source-of-funds and monitoring sections contain no ownership percentages).
R4: zero ownership rows → zero per-counterparty inequality tests required; no counterparty is related. No related-party exclusions apply to any clause. (No clause 6.1–6.3 references related-party carve-outs anyway.)

## Ledger selection

Universe: 55 rows with account_id ACC-7605 in master_ledger_2025.csv (columns txn_id,date,account_id,counterparty,description,amount,currency). No sub-account rows exist (awk on account_id: 55 × "ACC-7605", zero "ACC-7605-NN"), so the affiliate-sub-account question is moot. All 55 rows are dated within 2025-01-01..2025-12-31 → no cut-off exclusions.

INCLUDED (genuine, clause-named categories for a copper concentrator):
| txn_id | date | counterparty | description | amount | category |
|---|---|---|---|---|---|
| TXN-J5-0023 | 2025-09-26 | Saryarka Concentrate Offtake LLP | Copper concentrate sales settlement 2025 | +9,530,683.89 USD | Revenue (concentrate sales — core business; offtake counterparty coherent with parent group Saryarka Metals Holding) |
| TXN-J5-0011 | 2025-07-11 | Karaganda Plant Services LLP | Concentrator servicing and maintenance 2025 | −6,742,807.62 USD | Operating expense (maintenance of the concentrator, central-Kazakhstan servicer; servicing ≠ acquisition/creation/improvement, so NOT capex) |
| TXN-J5-0014 | 2025-05-08 | Kazakh Industrial Systems LLP | Flotation equipment purchase 2025 | −1,381,503.51 USD | Capex (flotation equipment = fixed-asset acquisition; parent FS confirm 4 flotation lines) |
| TXN-J5-0002 | 2025-10-30 | Nordwerk Aufbereitungstechnik GmbH | Concentrator machinery instalment | −668,678.14 EUR → ×1.14 = $762,293.0796 | Capex (concentrator machinery; counterparty confirmed real by final AUP report §4.1) |

EXCLUDED near-misses (one-line reasons):
- TXN-J5-0004 +8,614,586.29 "Marketing volume rebate — July" dated 2025-01-07 from Dunmore Insurance LP — not revenue (rebate, month/date mismatch, insurance LP paying marketing rebates — incoherent decoy).
- TXN-J5-0013 +8,478,951.48 Halyk Bank "Term loan facility drawdown 2025" — financing inflow, not revenue.
- TXN-J5-0022 −3,895,264.49 "Construction all-risk insurance — Uralsk annex 2026" — insurance (and 2026-labelled), not capex, not 2025 opex category; decoy counterparty (Glenwood Leasing Holdings Trading House).
- TXN-J5-0011 is the only genuine opex row; all other expense rows fail coherence (below).
- TXN-J5-0007 −131,837,125.24 "Cyber insurance premium — Q1 2024" via Eastgate Waste Systems — absurd magnitude, 2024 service period, incoherent counterparty.
- Refund/recovery inflows (TXN-J5-0052 VAT refund, 0017/0019/0040 interest recoveries, 0010 tax assessment reversal +19.4M, 0048 lease incentive, 0039 rent deposit, 0018 insurance claim, 0029 utility deposit, 0012 rent overpayment +105.6M, 0020 insurance premium refund, 0021 WHT reclaim, 0005 insurance deductible recovery +203.9M, 0006 interest rebate +20.7M, 0025 water credit "February 2026", 0043 unclaimed payroll) — none are «Выручка, признанная за период» (IFRS 15 revenue); magnitudes/counterparties/dates incoherent — planted decoys.

DECOY BULK (remaining 36 expense rows, summarized): marketing/ad buys via janitorial-, realty-, catering-, tax-advisory-named vendors (0055 "campaign 2026", 0037, 0030, 0031, 0045); payroll via printing/power/building-services companies (0033, 0028, 0003, 0026 EUR); rent/lease via payroll/cleaning/catering/power companies (0051, 0016, 0054, 0038); insurance via security/building/cleaning/tax-advisory/leasing vendors (0042, 0009, 0034, 0024 −29.3M, 0047 EUR, 0044 −16.7M "March 2024", 0022 "2026"); taxes/customs via power/tax-advisory/stationery/office-supply vendors (0027, 0035, 0049, 0008, 0032, 0050); utilities/telecom via courier/insurance vendors (0053, 0041, 0036 "2024"); interest lines via printing/landscaping/insurance vendors (0001, 0046, 0015 — interest is in any case below EBITDA, not an Операционный расход for 6.2). Every one exhibits at least one adversarial marker: counterparty industry incoherent with narrative, description month/year ≠ transaction date, or magnitude absurd for the line item. None matches a clause-named category for this business.

## Adjustments

- Final AUP report AR-2025-0104 (819fd1fdae53) §4: FX for covenant purposes = actual settlement rate of the period; §4.1 fixes the Nordwerk EUR/USD settlement 81,627.50 EUR = $93,055.35 → rate = 1.14. Effect: TXN-J5-0002 −668,678.14 EUR → $762,293.0796. (Rate source: final audit document, not an assumption.)
- Final notes (5fe5f8c6a2fb) Note 7: «Переклассификаций за ковенантный период не требовалось.» Effect: no reclassifications; TXN-J5-0002 remains Capex.
- Draft AR-2025-1606 (e2a42bda15b1) §4.1 proposed reclassifying TXN-J5-0002 ($668,678.14) from Capex to Marketing. REJECTED: draft, «заменена окончательным отчётом», and its own §1: «Если поставленный здесь вопрос был впоследствии разрешён … соответствующий вывод далее не переносится и первоначальная классификация сохраняется». The final report carries no such reclassification. Drafts establish nothing.
- No off-ledger transactions and no set-amounts for empty-amount rows are established by any final audit document (none exist for this borrower).

## Computation

Common figures:
- Revenue = 9,530,683.89 (TXN-J5-0023)
- Opex = 6,742,807.62 (TXN-J5-0011)
- Capex = 1,381,503.51 (TXN-J5-0014) + 668,678.14 × 1.14 (TXN-J5-0002) = 1,381,503.51 + 762,293.0796 = 2,143,796.5896
- Borrower EBITDA = 9,530,683.89 − 6,742,807.62 = 2,787,876.27
- Group leverage (external, 82c3675ff933 Note 7) = (12,307,582.98 + 16,547,803.45 + 19,699,694.24 + 47,335,709.98) / (6,988,910.64 + 18,195,445.38) = 95,890,790.65 / 25,184,356.02 = 3.80755380736553

### 6.1 — Capex ≤ $1,800,000 while Group leverage > 3.50x
Condition: 3.8075538 > 3.50 → limit in force. Actual capex = 2,143,796.5896 > 1,800,000 → BREACH.
R3 counterfactuals: with all: 2,143,796.59 → breach. Without TXN-J5-0014: 762,293.08 ≤ 1.8M → compliant (FLIP). Without TXN-J5-0002: 1,381,503.51 ≤ 1.8M → compliant (FLIP). Two single-txn flips exist; evidence = TXN-J5-0014 (largest contributor whose removal flips the verdict).

### 6.2 — Capex / EBITDA ≤ 0.70x
Actual = 2,143,796.5896 / 2,787,876.27 = 0.7689712103328028 > 0.70 → BREACH. Rounded 0.77.
R3 counterfactuals: with all: 0.768971 → breach. Without TXN-J5-0014: 762,293.0796 / 2,787,876.27 = 0.273431 → compliant (FLIP). Without TXN-J5-0002: 1,381,503.51 / 2,787,876.27 = 0.495540 → compliant (FLIP). Without TXN-J5-0011: 2,143,796.5896 / 9,530,683.89 = 0.224936 → compliant (FLIP). Without TXN-J5-0023: EBITDA = −6,742,807.62 → ratio negative/meaningless → still non-compliant. Evidence = TXN-J5-0014 (largest-impact single flip).

### 6.3 — Revenue − Capex ≥ $6,000,000
Actual = 9,530,683.89 − 2,143,796.5896 = 7,386,887.3004 ≥ 6,000,000 → COMPLIANT. Rounded 7,386,887.30.
R3 counterfactuals: with all: 7,386,887.30 → compliant. Without TXN-J5-0023: 0 − 2,143,796.5896 = −2,143,796.59 < 6M → breach (FLIP). Without TXN-J5-0014: 8,768,390.81 → still compliant. Without TXN-J5-0002: 8,149,180.38 → still compliant. Without TXN-J5-0011: no effect (opex not in this metric). Evidence = TXN-J5-0023 (only single-txn flip).

## Verdicts

| Clause | Metric | Threshold | Actual (raw) | Actual (2dp) | Status | Evidence txn |
|---|---|---|---|---|---|---|
| 6.1 | Capex (USD) while Group leverage 3.8076x > 3.50x | ≤ $1,800,000.00 | 2,143,796.5896 | 2,143,796.59 | BREACH | TXN-J5-0014 |
| 6.2 | Capex / EBITDA | ≤ 0.70x | 0.7689712103328028 | 0.77 | BREACH | TXN-J5-0014 |
| 6.3 | Revenue − Capex (USD) | ≥ $6,000,000.00 | 7,386,887.3004 | 7,386,887.30 | COMPLIANT | TXN-J5-0023 |
