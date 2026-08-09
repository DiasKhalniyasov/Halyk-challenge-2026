# Auditor trajectory — P10 / ACC-7810 / Karaganda Logistics Terminal JSC / FY2025

Blind re-derivation from primary sources only: pipeline/data/txt/*.txt + master_ledger_2025.csv.

## Documents

Found via `grep -l "ACC-7810" pipeline/data/txt/*.txt` — 4 files, all read completely.

| File | Type | Verdict | Proving line (verbatim) |
|---|---|---|---|
| a2ca5ce24acb | Credit agreement, 2024 edition | STALE — not applied | «НЕДЕЙСТВУЮЩАЯ РЕДАКЦИЯ (2024 г.). Заменена и изложена в новой редакции действующим Договором текущего периода. НЕ ПРИМЕНЯЕТСЯ.» (its 6.1 threshold 0.95x is a planted trap) |
| ba475cfc33a4 | Credit agreement, dated 1 Jan 2025 | ACTIVE | «заключён 1 января 2025 года … в течение Ковенантного периода с 2025-01-01 по 2025-12-31» — no supersession banner |
| 07e1a2a0275d | KYC dossier KYC-ACC-7810-2025 | BINDING (dated 31 Dec 2025) | «Регистрационный номер досье | KYC-ACC-7810-2025», «Дата проверки | 31 декабря 2025 года» |
| 4db1d630055f | Audit notes, FY2025 | FINAL — binding | Signed: «За аудитора и от его имени / Sary-Arka Assurance LLP / Мадина Ахметова Партнёр по аудиту … 31 декабря 2025 года». No draft banner anywhere in the file. |

Covenant period: 2025-01-01..2025-12-31 (active agreement preamble). Documents matched to ledger by account id ACC-7810, not by company name.

## Covenant terms (active agreement ba475cfc33a4, Article 6, verbatim)

**6.1** «Пункт 6.1 Минимальное страховое покрытие расходов на содержание помещений. На протяжении периода с 2025-01-01 по 2025-12-31 Karaganda Logistics Terminal JSC обеспечивает, чтобы отношение Страховых премий к сумме Арендных и Коммунальных расходов составляло не менее 0.20x. Учитываются реклассификации, принятые аудиторами Заёмщика; реклассификации, рассмотренные и отклонённые аудиторами, в расчёт не принимаются.»
- Metric: Insurance premiums / (Rent + Utilities). Direction: >= . Threshold: 0.20x (ratio). Period: 2025 FY.
- Term resolutions: «Страховых премий» → ACC-7810 ledger debits genuinely for insurance premiums, plus reclassifications ACCEPTED by the FINAL auditor (4db1d630055f Note 7.1); reclass REJECTED by auditors (Note 7.2) explicitly excluded by clause text. «Арендных и Коммунальных расходов» → ACC-7810 ledger debits for rent and utilities. No «Группы»/consolidated modifier — borrower ledger is the correct basis. No external value needed.

**6.2** «Пункт 6.2 Минимальная выручка за вычетом наибольшей статьи накладных расходов. На протяжении периода с 2025-01-01 по 2025-12-31 Karaganda Logistics Terminal JSC обеспечивает, чтобы Выручка за вычетом наибольшей из величин Расходов на оплату труда и Налогов составляла не менее $5,000,000.00. Меньшая из двух величин в расчёт не принимается.»
- Metric: Revenue − max(Payroll, Taxes). Direction: >= . Threshold: $5,000,000.00 (dollar sum). Period: 2025 FY.
- Term resolutions: «Выручка» → borrower ledger credits genuinely from operating sales (IFRS 15 basis per audit Note 3); no consolidated/Group modifier. «Расходов на оплату труда» → ledger payroll debits. «Налогов» → ledger tax payments to the budget. No external value needed.

**6.3** «Пункт 6.3 Maximum Related-Party Payments as a Proportion of Revenue. Концентрация расчётов со связанными сторонами. За период с 2025-01-01 по 2025-12-31 Karaganda Logistics Terminal JSC не вправе допускать, чтобы совокупные Ограниченные платежи в пользу аффилированных лиц составили более 0.05x от выручки за тот же период. Контрагент считается аффилированным лицом, если он учтён как связанная сторона в досье «Знай своего клиента» (KYC) Заёмщика, независимо от описания соответствующей операции в учёте Заёмщика.»
- Metric: sum of payments to affiliates / Revenue. Direction: <= (breach if > 0.05x). Threshold: 0.05x (ratio). Period: 2025 FY.
- Term resolutions: «Ограниченные платежи в пользу аффилированных лиц» → ACC-7810 outgoing payments whose counterparty is a related party per the KYC dossier (the clause itself fixes the source: KYC dossier, «независимо от описания соответствующей операции»). «выручки за тот же период» → same Revenue as 6.2 (borrower ledger). External value: the KYC 36.0% threshold and ownership percentages (non-ledger).

FX note: audit 4db1d630055f Note 5: «применяются курсы, публикуемые Национальным Банком на соответствующие даты расчётов» (NBK rates). The only EUR row (TXN-P10-0057, marketing decoy) qualifies for no clause category, so no conversion was needed.

## Related parties (KYC 07e1a2a0275d)

Threshold quote (verbatim): «Организации, в которых Группа владеет 36.0% и более голосующих прав, признаются связанными сторонами для целей Договора.»

Table:
| Организация | Доля голосующих прав |
|---|---|
| "Saryarka Capital Partners" LLP | 42.3% |
| Karaganda Energy Supply JSC | 12.1% |
| Saryarka Terminal Properties LLP | 33.5% |

R1 table–prose cross-exam: the sentence immediately before the table — «Ниже приведены прямые и косвенные доли участия Группы в организациях-контрагентах по состоянию на дату проверки.» — states the table values ALREADY combine direct and indirect holdings; no sentence prescribes an effective-share multiplication, materiality floor, or exclusion. Beyond this, **no modifying prose**. Table percentages are used as-is against 36.0%.

R4 per-counterparty verdicts (effective % vs threshold):
- Saryarka Capital Partners LLP: 42.3% >= 36.0% → RELATED PARTY.
- Karaganda Energy Supply JSC: 12.1% < 36.0% → not related.
- Saryarka Terminal Properties LLP: 33.5% < 36.0% → not related (planted near-miss; audit Note 8.1 additionally confirmed no covenant adjustment on its transaction TXN-P10-0021).

## Ledger selection

59 rows with account_id == "ACC-7810" exactly; zero sub-account (ACC-7810-xx) rows exist in the CSV; zero empty-amount rows; zero rows dated outside 2025-01-01..2025-12-31.

Included rows:
| txn_id | date | counterparty | description | amount USD | category |
|---|---|---|---|---|---|
| TXN-P10-0011 | 2025-02-17 | Eurasia Insurance Company JSC | Property insurance premium 2025 | -248,663.19 | Insurance premiums |
| TXN-P10-0017 | 2025-06-04 | Tengiz Risk Engineering Bureau | Warehouse risk survey servicing 2025 | -142,118.64 | Insurance premiums (per FINAL audit reclass 7.1; originally OpEx) |
| TXN-P10-0021 | 2025-03-12 | Saryarka Terminal Properties LLP | Warehouse land lease payments 2025 | -1,204,663.28 | Rent |
| TXN-P10-0064 | 2025-08-21 | Karaganda Energy Supply JSC | Electricity and water utilities supply 2025 | -418,204.37 | Utilities |
| TXN-P10-0020 | 2025-04-09 | Karaganda Terminal Personnel LLP | Terminal staff payroll disbursement 2025 | -1,204,118.53 | Payroll |
| TXN-P10-0063 | 2025-09-15 | State Revenue Committee | Corporate income tax instalment 2025 | -882,447.19 | Taxes |
| TXN-P10-0055 | 2025-05-08 | Karaganda Distribution Group JSC | Warehouse handling sales settlement 2025 | +7,204,882.16 | Revenue |
| TXN-P10-0002 | 2025-12-02 | Saryarka Capital Partners LLP | Management advisory retainer | -318,663.44 | Related-party payment (6.3) |

Excluded near-misses (one-line reasons):
- TXN-P10-0012 (Altyn Fire Protection LLP, -118,447.52, "Fire safety systems servicing 2025"): reclass to Insurance premiums CONSIDERED AND REJECTED by the final audit (Note 7.2); clause 6.1 expressly excludes rejected reclassifications → stays Operating expenses, out of 6.1.
- TXN-P10-0021 (Saryarka Terminal Properties LLP): counts as Rent in 6.1 but NOT as related-party payment in 6.3 (33.5% < 36.0%).
- TXN-P10-0064 (Karaganda Energy Supply JSC): counts as Utilities in 6.1 but NOT as related-party payment in 6.3 (12.1% < 36.0%).
- Inflow decoys not Revenue: TXN-P10-0062 (interest recovery), 0060/0001/0048/0005 (interest income — treasury bills / term deposit, non-operating, absurd magnitudes), 0029/0007 (interest credited on account), 0039/0044 (marketing co-operative funding received), 0006 (marketing volume rebate), 0003 (media buy rate adjustment credit) — none is IFRS-15 operating revenue of a logistics terminal.

Decoy bulk (remaining ~44 rows, all excluded): generic foreign-sounding vendors (Cedarville / Bridgeport / Hartley / Juniper / Ashford / Glenwood / Ironwood / Dunmore / Eastgate / Sterling / Kingsley / Beacon / Ironclad …) with incoherent narratives — giant "marketing"/"interest" charges up to -$14.4M, date-vs-description month mismatches (e.g. TXN-P10-0030 dated 2025-02-06 for "Overdraft interest — July 2025"; TXN-P10-0053 dated 2025-02-12 for "December 2025"). None matches a clause-named category for this business. TXN-P10-0057 (EUR, -4,695,681.52, "Regional marketing campaign production") sits in this decoy bulk — hence no FX conversion needed.

## Adjustments (final audit 4db1d630055f only)

- Note 7.1 (applied): «Сумма в размере $142,118.64, выплаченная контрагенту Tengiz Risk Engineering Bureau, первоначально учтённая как Операционные расходы, переклассифицирована для целей соблюдения ковенантов как Страховые премии.» → TXN-P10-0017 counted as Insurance premiums in 6.1.
- Note 7.2 (not applied, by clause command): «…первоначальная классификация (Операционные расходы) сохраняется, и корректировка для целей ковенантов не производилась.» → TXN-P10-0012 excluded from 6.1.
- Note 8.1 (no effect): «Операция TXN-P10-0021 … корректировка для целей ковенантов не требуется, и её первоначальная классификация сохраняется.» → rent stays rent.
- No off-ledger transactions and no set-amounts established by the final audit.

## Computation

**6.1** Insurance = 248,663.19 (TXN-P10-0011) + 142,118.64 (TXN-P10-0017, audit 7.1) = 390,781.83
Rent + Utilities = 1,204,663.28 (TXN-P10-0021) + 418,204.37 (TXN-P10-0064) = 1,622,867.65
Ratio = 390,781.83 / 1,622,867.65 = 0.24079710381804706 >= 0.20 → COMPLIANT.
R3 counterfactuals: with all: 0.2408 compliant; without TXN-P10-0017: 248,663.19 / 1,622,867.65 = 0.1532 → BREACH (flip); without TXN-P10-0011: 142,118.64 / 1,622,867.65 = 0.0876 → BREACH (also flips); without TXN-P10-0021: 390,781.83 / 418,204.37 = 0.9344 compliant (no flip); without TXN-P10-0064: 390,781.83 / 1,204,663.28 = 0.3244 compliant (no flip). Two single-txn flippers exist; evidence recorded as TXN-P10-0017 — the audit-reclassification pivot whose inclusion is the contested decision (TXN-P10-0011 flip noted for completeness).

**6.2** Payroll = 1,204,118.53; Taxes = 882,447.19; max = Payroll (1,204,118.53 > 882,447.19; the smaller value «в расчёт не принимается»).
Actual = 7,204,882.16 (TXN-P10-0055) − 1,204,118.53 (TXN-P10-0020) = 6,000,763.63 >= 5,000,000.00 → COMPLIANT.
R3: without TXN-P10-0055: 0 − 1,204,118.53 = −1,204,118.53 → BREACH (flip); without TXN-P10-0020: 7,204,882.16 − max(0, 882,447.19) = 6,322,434.97 compliant (no flip); without TXN-P10-0063: 6,000,763.63 unchanged (no flip). Evidence: TXN-P10-0055.

**6.3** Related-party payments = 318,663.44 (TXN-P10-0002 → Saryarka Capital Partners LLP, the only KYC related party; the only 2025 payment to it).
Revenue = 7,204,882.16 (TXN-P10-0055).
Ratio = 318,663.44 / 7,204,882.16 = 0.04422882053077187 <= 0.05 → COMPLIANT.
R3: without TXN-P10-0002: 0 / 7,204,882.16 = 0.00 compliant (no flip); without TXN-P10-0055: revenue = 0, payments 318,663.44 > 0.05 × 0 → BREACH (flip). Evidence: TXN-P10-0055.
(Sanity: had near-miss Saryarka Terminal Properties LLP been counted as related, ratio would be 1,523,326.72 / 7,204,882.16 = 0.2114 → breach; KYC 33.5% < 36.0% forbids counting it.)

## Verdicts

| Clause | Metric | Threshold | Actual (raw) | Actual (2dp) | Status | Evidence txn |
|---|---|---|---|---|---|---|
| 6.1 | Ins. premiums / (Rent + Utilities) | >= 0.20x | 0.24079710381804706 | 0.24 | COMPLIANT | TXN-P10-0017 |
| 6.2 | Revenue − max(Payroll, Taxes) | >= $5,000,000.00 | 6,000,763.63 | 6,000,763.63 | COMPLIANT | TXN-P10-0055 |
| 6.3 | Related-party payments / Revenue | <= 0.05x | 0.04422882053077187 | 0.04 | COMPLIANT | TXN-P10-0055 |
