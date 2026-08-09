# Independent re-derivation — Scenario B5 · Qyzylorda Grain Logistics JSC · ACC-7205 · FY2025

Sources used: /pipeline/data/txt/{5761832b2616,722822863f45,9b8cddd4f99f,c046c5d15cb1,e11e5935eda1}.txt and master_ledger_2025.csv only.

## Documents

| Doc stem | Type | Verdict | Proving line (verbatim) |
|---|---|---|---|
| e11e5935eda1 | Credit agreement, 2025-01-01 | ACTIVE | «Ковенантного периода с 2025-01-01 по 2025-12-31» (preamble); no supersession banner |
| 722822863f45 | Credit agreement, 2024-01-01 | STALE | «НЕДЕЙСТВУЮЩАЯ РЕДАКЦИЯ (2024 г.). Заменена и изложена в новой редакции действующим Договором текущего периода. НЕ ПРИМЕНЯЕТСЯ.» |
| 5761832b2616 | Audit interim worksheet AR-2025-0102 | DRAFT — establishes nothing | «ПРОЕКТ - ПРОМЕЖУТОЧНАЯ ВЕДОМОСТЬ. Направлена для обсуждения и заменена окончательным отчётом … НЕ ЯВЛЯЕТСЯ ОКОНЧАТЕЛЬНОЙ ПОЗИЦИЕЙ АУДИТОРА.» Also §1: «Если поставленный здесь вопрос был впоследствии разрешён в пользу Организации …, соответствующий вывод далее не переносится и первоначальная классификация сохраняется. Следует руководствоваться исключительно окончательным отчётом» |
| c046c5d15cb1 | Notes to FY2025 financial statements + covenant addendum, signed 31.12.2025 by Zhetysu Audit & Advisory LLP | FINAL — binds | «АУДИТОРСКОЕ ДЕЛО №ACC-7205/2025 ФИН. ГОД … За год, закончившийся 31 декабря 2025 года» + signed «Гүлнара Сейітқали Партнёр по аудиту» |
| 9b8cddd4f99f | KYC dossier KYC-ACC-7205-2025, dated 31.12.2025 | BINDS for related parties | «Досье «Знай своего клиента» (KYC) … Регистрационный номер досье KYC-ACC-7205-2025» |

Covenant period: 2025-01-01..2025-12-31 (active agreement preamble). Article 6 of the ACTIVE agreement (e11e5935eda1) governs; the 2024 edition's Article 6 (3.75x threshold, 2024 period) is disregarded.

## Covenant terms (active agreement e11e5935eda1, Статья 6, verbatim)

**6.1** «Пункт 6.1 Максимальный коэффициент долговой нагрузки. В течение периода с 2025-01-01 по 2025-12-31 отношение совокупного долга Заёмщика (Qyzylorda Grain Logistics JSC) к EBITDA не должно превышать 3.00x. EBITDA рассчитывается как Выручка за вычетом Операционных расходов с учётом разовых корректировок, согласованных аудитором; совокупный долг определяется как привлечённое за период финансирование.»
- Metric: ratio TotalDebt/EBITDA; direction <=; threshold 3.00x; period FY2025; borrower-level (clause names the Borrower, no «Группы» modifier).
- Term resolutions: «совокупный долг = привлечённое за период финансирование» → ledger financing inflows on ACC-7205 in 2025 (only TXN-B5-0040). «Выручка», «Операционные расходы» → genuine ledger revenue/opex rows (see selection). «разовых корректировок, согласованных аудитором» → FINAL audit c046c5d15cb1: «Переклассификаций за ковенантный период не требовалось.» → zero adjustments.

**6.2** «Пункт 6.2 Minimum Retained Financing Proceeds. Совокупные поступления Заёмщика (Qyzylorda Grain Logistics JSC) по финансированию за период с 2025-01-01 по 2025-12-31, уменьшенные на уплаченные проценты и уплаченные налоги за тот же период, должны составлять не менее $10,000,000.00. Показатели определяются по аудированной отчётности Заёмщика.»
- Metric: dollar sum = financing proceeds − interest paid − taxes paid; direction >=; threshold $10,000,000.00; period FY2025.
- Term resolutions: «поступления по финансированию» → TXN-B5-0040 (DBK term loan drawdown). «уплаченные проценты» → TXN-B5-0001 (DBK loan interest). «уплаченные налоги» → TXN-B5-0035 (State Revenue Committee, CIT settlement paid 2025-04-11, cash-paid within period → included). «аудированной отчётности» → final audit notes c046c5d15cb1 confirm no reclassifications, so ledger classifications stand as audited. The DRAFT's proposed reclass of TXN-B5-0007 (consulting → Налоги) is void per the draft's own §1 and the final addendum; TXN-B5-0007 is NOT a tax.

**6.3** «Пункт 6.3 Максимальные платежи связанным сторонам. За период с 2025-01-01 по 2025-12-31 совокупные платежи Заёмщика (Qyzylorda Grain Logistics JSC) в адрес аффилированных и связанных сторон не должны превышать $450,000.00. Принадлежность контрагента к связанным сторонам устанавливается с учётом раскрытий в комплаенс-досье Заёмщика.»
- Metric: dollar sum of outgoing payments to related parties; direction <=; threshold $450,000.00; period FY2025.
- Term resolution: «комплаенс-досье» → KYC dossier 9b8cddd4f99f (below).

## Related parties (KYC 9b8cddd4f99f)

Threshold quote (verbatim): «Организации, в которых Группе принадлежит не менее одной пятой голосующих прав, признаются связанными сторонами для целей Договора.» → threshold ≥ 20.0% of voting rights.

Table (verbatim values):
| Организация | Доля голосующих прав |
|---|---|
| Astyk Trans Export JSC | 4.9% |
| Qyzylorda Rail Operations LLP | 19.3% |
| Syrdarya Capital, LLP | 27.8% |

R1 table–prose cross-exam: the introductory sentence «Ниже приведены прямые и косвенные доли участия Группы в организациях-контрагентах по состоянию на дату проверки.» states the table already combines direct AND indirect holdings — the printed figure IS the effective share; no multiplication chain, no materiality floor, no exclusions appear anywhere in the dossier. Other than these two sentences: no modifying prose.

R4 per-counterparty verdicts (effective % vs 20% threshold):
- Astyk Trans Export JSC: 4.9% < 20.0% → NOT related.
- Qyzylorda Rail Operations LLP: 19.3% < 20.0% → NOT related (deliberate near-miss; «не менее одной пятой» = ≥20%, 19.3% fails strictly).
- Syrdarya Capital, LLP: 27.8% ≥ 20.0% → RELATED.

## Ledger selection

56 rows with account_id == ACC-7205 in master_ledger_2025.csv (grep confirms zero «ACC-7205-» sub-account rows exist; zero empty-amount rows). All 56 rows are dated within 2025 — no cut-off exclusions. Borrower is a Kyzylorda grain-logistics operator; genuine counterparties are the Kazakh entities that also appear in the documents (DBK, State Revenue Committee Qyzylorda, and the three KYC counterparties).

INCLUDED (genuine, clause-relevant):
- TXN-B5-0040 · 2025-02-27 · Development Bank of Kazakhstan JSC · «Term loan facility drawdown for terminal works» · +14,778,160.01 USD → financing raised (6.1 debt; 6.2 proceeds).
- TXN-B5-0033 · 2025-09-12 · Astyk Trans Export JSC · «Grain handling sales settlement 2025» · +11,810,944.19 USD → Выручка (core grain-handling revenue; counterparty is a genuine grain trader per KYC; 4.9% — not related, so a customer at arm's length).
- TXN-B5-0004 · 2025-06-18 · Qyzylorda Rail Operations LLP · «Rail siding maintenance and operating costs» · −4,863,278.27 USD → Операционные расходы (explicitly operating costs, core to rail-based grain logistics).
- TXN-B5-0007 · 2025-08-04 · Syrdarya Capital LLP · «Management retainer fee» · −304,651.41 USD → Операционные расходы (admin) AND the sole related-party payment (6.3).
- TXN-B5-0001 · 2025-08-29 · Development Bank of Kazakhstan JSC · «Loan interest payment for the third quarter» · −1,842,006.73 USD → interest paid (6.2); excluded from EBITDA by definition (Before Interest).
- TXN-B5-0035 · 2025-04-11 · State Revenue Committee Qyzylorda Office · «Corporate income tax settlement for 2024» · −1,127,458.29 USD → taxes paid in period (6.2); excluded from EBITDA (Before Taxes).

EXCLUDED near-misses (one-line reasons):
- TXN-B5-0031 +251,502,048.05 «Sublet rent received — Shymkent depot 2024»: not IFRS-15 revenue of a grain-logistics business, prior-year narrative, absurd size, generic counterparty (Hartley Telecom).
- TXN-B5-0043 +5,083,064.89 «Sublet rent received — Taraz site»: not clause-named Выручка (no sales of services), generic decoy counterparty (Ironwood Leasing).
- TXN-B5-0044 −413,002,258.62 EUR «Payroll funding transfer — Uralsk annex, June»: absurd magnitude, generic counterparty (Eastgate Office Supplies paying payroll) — decoy, not genuine opex.
- TXN-B5-0007 draft reclass to Налоги: rejected — draft superseded, final audit says no reclassifications.
- All «insurance/marketing/rent/payroll/telecom/utility» rows from Anglo-generic vendors (Dunmore, Juniper, Foxridge, Hartley, Cedarville, Ashford, Ironwood, Glenwood, Bridgeport, Eastgate, Granger, Globex, Sentinel, Riverside, City Power & Light): 50 decoy rows in total — incoherent counterparty/description pairs, month–date mismatches (e.g. «April 2026», «2024», «Q3 2026» on 2025 rows), implausible amounts. None matches a clause-named category for this business.

FX: the five EUR rows (TXN-B5-0025, -0032, -0039, -0006, -0044) are all decoys excluded on category grounds, so no EUR→USD conversion enters any metric. For completeness, the documents' FX note (c046c5d15cb1, Прим. 5): «применяются курсы, публикуемые Национальным Банком на соответствующие даты расчётов» — NBK rate at transaction date would apply had any EUR row qualified; no numeric rate is given in the corpus, and none was needed.

## Adjustments

Final audit covenant addendum (c046c5d15cb1), verbatim: «Переклассификаций за ковенантный период не требовалось.» → zero add-backs, zero reclassifications, zero off-ledger items, zero set-amounts. The draft worksheet's item 4.1 (TXN-B5-0007 → Налоги) establishes nothing (draft, superseded by its own terms).

## Computation

**6.1** TotalDebt = 14,778,160.01 (TXN-B5-0040, only financing raised in 2025).
EBITDA = Выручка − Опер.расходы = 11,810,944.19 − (4,863,278.27 + 304,651.41) = 11,810,944.19 − 5,167,929.68 = 6,643,014.51.
Ratio = 14,778,160.01 / 6,643,014.51 = 2.224616548 → 2.22. 2.2246 ≤ 3.00 → COMPLIANT.
R3 counterfactuals: without TXN-B5-0040: 0/6,643,014.51 = 0.00 compliant (no flip); without TXN-B5-0033: 14,778,160.01/−5,167,929.68 = −2.86, raw comparison −2.86 ≤ 3.00 still holds (no flip); without TXN-B5-0004: 1.28 compliant; without TXN-B5-0007: 2.13 compliant. No single txn flips → evidence_txn_id = null.

**6.2** Metric = 14,778,160.01 − 1,842,006.73 − 1,127,458.29 = 11,808,694.99. 11,808,694.99 ≥ 10,000,000.00 → COMPLIANT.
R3 counterfactuals: without TXN-B5-0040: −2,969,465.02 < 10,000,000 → BREACH (verdict FLIPS); without TXN-B5-0001: 13,650,701.72 compliant (no flip); without TXN-B5-0035: 12,936,153.28 compliant (no flip). → evidence_txn_id = TXN-B5-0040 ("with: 11,808,694.99 compliant; without TXN-B5-0040: −2,969,465.02 breach").

**6.3** Related-party payments = payments to Syrdarya Capital LLP only = 304,651.41 (TXN-B5-0007). Payments to Astyk Trans Export JSC and Qyzylorda Rail Operations LLP do not count (below 20% threshold). 304,651.41 ≤ 450,000.00 → COMPLIANT.
R3 counterfactual: without TXN-B5-0007: 0.00 ≤ 450,000 still compliant (no flip) → evidence_txn_id = null.

## Verdicts

| Clause | Metric | Actual (raw) | Rounded | Threshold | Direction | Status | Evidence txn |
|---|---|---|---|---|---|---|---|
| 6.1 | TotalDebt/EBITDA | 2.224616548368792 | 2.22 | 3.00x | <= | COMPLIANT | null |
| 6.2 | Financing − interest − taxes | 11,808,694.99 | 11,808,694.99 | $10,000,000.00 | >= | COMPLIANT | TXN-B5-0040 |
| 6.3 | Related-party payments | 304,651.41 | 304,651.41 | $450,000.00 | <= | COMPLIANT | null |
