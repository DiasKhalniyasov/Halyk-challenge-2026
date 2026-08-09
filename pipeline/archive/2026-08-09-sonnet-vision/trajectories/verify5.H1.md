# Independent re-derivation — Scenario H1 · ACC-7501 · Astana City Water Utilities JSC · FY2025

Sources used: /pipeline/data/txt/*.txt (6 files matched by `grep -l "ACC-7501"`) + master_ledger_2025.csv. Nothing else.

## Documents

| File | Type | Verdict | Proving line (verbatim) |
|---|---|---|---|
| 12aca9c750a4 | Credit agreement, 2024 edition | STALE | «НЕДЕЙСТВУЮЩАЯ РЕДАКЦИЯ (2024 г.). Заменена и изложена в новой редакции действующим Договором текущего периода. НЕ ПРИМЕНЯЕТСЯ.» |
| aa0dd5d2c543 | Credit agreement, dated 1 Jan 2025, covenant period «с 2025-01-01 по 2025-12-31» | ACTIVE | «заключён 1 января 2025 года … в течение Ковенантного периода с 2025-01-01 по 2025-12-31» — no supersession banner |
| 27eabd5b4b9c | Agreed-upon-procedures report № AR-2025-0115 (Altyn-Tau Audit LLP) | FINAL audit | «Приведённые ниже выводы являются окончательной позицией аудитора для целей проверки ковенантов.» |
| 2c5ce9024d3d | Notes to FY2025 financial statements (Altyn-Tau Audit LLP, signed 31 Dec 2025) | FINAL audit | «Выводы по данному вопросу изложены в отчёте о выполнении согласованных процедур № AR-2025-0115 … Переклассификаций за ковенантный период не требовалось.» |
| 84fe40feaa4b | KYC dossier KYC-ACC-7501-2025, review date 31 Dec 2025 | BINDING (related-party source) | «Досье «Знай своего клиента» (KYC) … Счёт ACC-7501» |
| e62258086985 | Interim classification worksheet AR-2025-6255 | DRAFT — establishes nothing | «ПРОЕКТ - ПРОМЕЖУТОЧНАЯ ВЕДОМОСТЬ. … НЕ ЯВЛЯЕТСЯ ОКОНЧАТЕЛЬНОЙ ПОЗИЦИЕЙ АУДИТОРА.» |

Draft note: the draft (e62258086985 §4.1) proposed reclassifying TXN-H1-0043 ($268,904.55, Консультационные услуги → Процентные расходы). Its own §1 says «Если поставленный здесь вопрос был впоследствии разрешён … первоначальная классификация сохраняется. Следует руководствоваться исключительно окончательным отчётом». The final report AR-2025-0115 contains no reclassification list, and the final FS notes state «Переклассификаций за ковенантный период не требовалось». Therefore TXN-H1-0043 stays in its original category (consulting = operating expense), not interest.

## Covenant terms (ACTIVE agreement aa0dd5d2c543, Статья 6)

**6.1 (verbatim):** «Пункт 6.1 Минимальный коэффициент покрытия обслуживания долга. Заёмщик … обязуется не допускать снижения Коэффициента покрытия обслуживания долга ниже 1.25x за период с 2025-01-01 по 2025-12-31. Для целей настоящего ковенанта Коэффициент покрытия обслуживания долга означает EBITDA (Выручка за вычетом Операционных расходов), делённую на Обслуживание долга за период, где Обслуживание долга включает Процентные расходы вместе со всеми плановыми погашениями основной суммы Финансовой задолженности, в каждом случае определяемые на основании аудированной отчётности Заёмщика и с учётом валютных курсов, принятых аудиторами Заёмщика для целей соблюдения ковенантов.»
- Metric: ratio EBITDA / Debt service; direction ≥ 1.25x; period 2025-01-01..2025-12-31.
- Term resolutions: «Выручка» → ledger revenue rows genuinely in category (TXN-H1-0041); «Операционные расходы» → genuine opex rows (TXN-H1-0011, TXN-H1-0043); «Процентные расходы» → TXN-H1-0039, TXN-H1-0044; «плановые погашения основной суммы Финансовой задолженности» → TXN-H1-0034; «аудированной отчётности Заёмщика» → final audit docs 27eabd5b4b9c + 2c5ce9024d3d (result: zero reclassifications); «валютных курсов, принятых аудиторами» → settlement rate from 27eabd5b4b9c §4.

**6.2 (verbatim):** «Пункт 6.2 Минимальная выручка по категории. Заёмщик … обязуется обеспечить, чтобы совокупная выручка по статье «Выручка» за период с 2025-01-01 по 2025-12-31 составляла не менее $6,800,000.00. Суммы, переклассифицированные аудиторами Заёмщика из указанной категории, исключаются из расчёта.»
- Metric: dollar sum of category «Выручка»; direction ≥ $6,800,000.00.
- Term resolutions: «переклассифицированные аудиторами» → final audit: «Переклассификаций за ковенантный период не требовалось» (2c5ce9024d3d, Прим. 7) → nothing excluded.

**6.3 (verbatim):** «Пункт 6.3 Максимальные платежи связанным сторонам. Заёмщик … обязуется не допускать, чтобы совокупный объём платежей в пользу связанных сторон за период с 2025-01-01 по 2025-12-31 превышал $350,000.00. Связанные стороны определяются в соответствии с МСФО (IAS) 24 и сведениями, раскрытыми в досье «Знай своего клиента» (KYC).»
- Metric: dollar sum of payments TO related parties; direction ≤ $350,000.00.
- Term resolutions: «Связанные стороны … досье KYC» → KYC dossier 84fe40feaa4b ownership table + 25.0% threshold (below).

## Related parties (KYC 84fe40feaa4b)

Threshold quote (verbatim): «Организации, в которых Группа владеет 25.0% и более голосующих прав, признаются связанными сторонами для целей Договора.»

Ownership table:

| Организация | Доля голосующих прав |
|---|---|
| Astana Network Maintenance LLP | 24.1% |
| Esil Capital Partners LLP. | 36.5% |
| Nur-Sultan Municipal Services JSC | 3.2% |

R1 table–prose cross-exam: the table header prose says «Ниже приведены прямые и косвенные доли участия Группы» — i.e. the listed percentages are ALREADY combined direct+indirect stakes; no sentence anywhere in the dossier prescribes an effective/indirect multiplication, computation basis change, materiality floor, or exclusion. Beyond the 25.0% threshold sentence quoted above: **no modifying prose**.

R4 per-counterparty verdicts (effective % = table % as-is per R1):
- Astana Network Maintenance LLP: 24.1% < 25.0% → NOT related (planted near-miss; its $5.2M payment TXN-H1-0011 is excluded from 6.3).
- Esil Capital Partners LLP: 36.5% ≥ 25.0% → RELATED.
- Nur-Sultan Municipal Services JSC: 3.2% < 25.0% → NOT related (and its ledger row is an inflow, not a payment).

## Ledger selection (56 rows with account_id == "ACC-7501"; no sub-accounts exist for this borrower)

INCLUDED (6 rows, all dated inside 2025-01-01..2025-12-31):

| txn_id | date | counterparty | description | amount | role |
|---|---|---|---|---|---|
| TXN-H1-0041 | 2025-09-30 | Nur-Sultan Municipal Services JSC | Municipal tariff sales settlement 2025 | +9,512,880.44 USD | Выручка (water-utility tariff sales; year in narrative matches) |
| TXN-H1-0011 | 2025-06-30 | Astana Network Maintenance LLP | Pipeline network servicing and operating costs | −5,204,617.29 USD | Операционные расходы (core water-network opex) |
| TXN-H1-0043 | 2025-08-20 | Esil Capital Partners LLP | Management advisory retainer | −268,904.55 USD | Операционные расходы (final audit: no reclass) + related-party payment for 6.3 |
| TXN-H1-0039 | 2025-07-15 | Halyk Bank of Kazakhstan JSC | Loan interest payment 2025 | −1,503,442.18 USD | Процентные расходы |
| TXN-H1-0044 | 2025-05-18 | Alpen Infrastruktur Finanz GmbH | Cross-border facility interest payment | −602,415.90 EUR | Процентные расходы (counterparty validated by final audit §4.1) |
| TXN-H1-0034 | 2025-12-20 | Halyk Bank of Kazakhstan JSC | Term loan principal repayment 2025 | −1,298,776.53 USD | Плановое погашение основной суммы |

EXCLUDED near-misses (one-line reasons):
- TXN-H1-0011 for 6.3: counterparty 24.1% < 25.0% → not a related party (included in opex only).
- TXN-H1-0013 (−6,005,150.35, "Municipal water charge — Turkistan point, August", dated 2025-05-30): borrower IS the water utility; paying a "municipal water charge" to foreign "Hartley Power Associates" is incoherent; month/date mismatch → decoy.
- TXN-H1-0004 (+400,286.02, "Water charge adjustment credit — … August 2026"): cost-adjustment credit, not tariff revenue; narrative year 2026 outside period → decoy.
- TXN-H1-0023 (−458,769.24 EUR, "D&O insurance — June", dated 2025-04-14, Trident Power Cooperative): generic foreign vendor, month mismatch → decoy; not opex, not debt service.
- TXN-H1-0018/0055/0030/0054/0003/0035/0050/0053: tax/customs/penalty payments — not «Операционные расходы» for EBITDA purposes and all carried by generic foreign vendors and/or wrong-year narratives (2024/2026) → decoys.

DECOY BULK (remaining 45 rows, summarized): payroll/rent/marketing/insurance/telecom/tax rows to generic foreign-sounding vendors (Ashford, Cedarville, Dunmore, Hartley, Foxridge, Bridgeport, Juniper, Eastgate, Ironwood, Glenwood, Evergreen, Trident) with absurd magnitudes (e.g. TXN-H1-0027 −$312.1M "district heating 2026"; TXN-H1-0048 +$285.6M "payroll advance recovered 2024"; TXN-H1-0026 −$44.6M insurance) and/or narrative years 2024/2026 or narrative months contradicting the posting date. None matches a clause-named category for this water utility. All excluded.

## Adjustments (final audit only)

1. FX: 27eabd5b4b9c §4 (verbatim): «Суммы в валютах, отличных от доллара США, пересчитываются для целей проверки ковенантов по курсу фактического расчёта по операциям соответствующего периода; отдельная таблица курсов не ведётся.» §4.1: «Расчёты с контрагентом «Alpen Infrastruktur Finanz GmbH»: счёт на сумму 92,415.50 EUR урегулирован платежом в долларах США в размере $105,353.67.» → settlement rate = 105,353.67 / 92,415.50 = **1.14 USD/EUR exactly**. Applied to TXN-H1-0044: 602,415.90 EUR × 1.14 = $686,754.126. (FS notes Прим. 5 mentions NBK rates for ordinary preparation, but the covenant-specific FX conclusion is expressly delegated to AR-2025-0115 by Прим. 7 — the settlement rate governs covenant testing.)
2. Reclassifications: none — «Переклассификаций за ковенантный период не требовалось» (2c5ce9024d3d Прим. 7). The draft's proposed reclass of TXN-H1-0043 to interest is void (draft establishes nothing).
3. Off-ledger / set-amounts: the final audit's 92,415.50 EUR invoice is cited solely as FX-rate evidence under the FX section; it names no covenant category, so it is not added to any metric.

## Computation

**6.1 DSCR (≥ 1.25x):**
- Выручка = 9,512,880.44 (TXN-H1-0041)
- Операционные расходы = 5,204,617.29 (TXN-H1-0011) + 268,904.55 (TXN-H1-0043) = 5,473,521.84
- EBITDA = 9,512,880.44 − 5,473,521.84 = 4,039,358.60
- Процентные расходы = 1,503,442.18 (TXN-H1-0039) + 602,415.90 × 1.14 = 1,503,442.18 + 686,754.126 = 2,190,196.306
- Плановые погашения = 1,298,776.53 (TXN-H1-0034)
- Обслуживание долга = 2,190,196.306 + 1,298,776.53 = 3,488,972.836
- DSCR = 4,039,358.60 / 3,488,972.836 = **1.1577500857** → 1.16 < 1.25 → **BREACH**

R3 counterfactuals (with: 1.157750 breach):
- without TXN-H1-0011: (9,512,880.44 − 268,904.55) / 3,488,972.836 = 2.6495 → compliant — FLIP
- without TXN-H1-0043: 4,308,263.15 / 3,488,972.836 = 1.2348 → still breach — no flip
- without TXN-H1-0039: 4,039,358.60 / 1,985,530.656 = 2.0344 → compliant — FLIP
- without TXN-H1-0044: 4,039,358.60 / 2,802,218.71 = 1.4415 → compliant — FLIP
- without TXN-H1-0034: 4,039,358.60 / 2,190,196.306 = 1.8443 → compliant — FLIP
- without TXN-H1-0041: negative EBITDA → still breach — no flip
Multiple single-txn flips exist; evidence_txn_id = TXN-H1-0011 (largest single driver: removal swings 1.1578 → 2.6495).

**6.2 Revenue (≥ $6,800,000.00):**
- Sum of «Выручка» = 9,512,880.44 (TXN-H1-0041 only); reclassified exclusions = 0.
- 9,512,880.44 ≥ 6,800,000.00 → **COMPLIANT**
R3: with TXN-H1-0041: 9,512,880.44 compliant; without: 0.00 < 6,800,000 breach → FLIP → evidence_txn_id = TXN-H1-0041.

**6.3 Related-party payments (≤ $350,000.00):**
- Related parties: Esil Capital Partners LLP only (R4 above).
- Payments to Esil Capital Partners LLP in 2025: TXN-H1-0043 = 268,904.55. Total = 268,904.55.
- 268,904.55 ≤ 350,000.00 → **COMPLIANT**
R3: with TXN-H1-0043: 268,904.55 compliant; without: 0.00 compliant → no flip → evidence_txn_id = null.

## Verdicts

| Clause | Metric | Threshold | Actual (raw) | Actual (2dp) | Status | Evidence txn |
|---|---|---|---|---|---|---|
| 6.1 | DSCR = EBITDA / Debt service | ≥ 1.25x | 1.1577500857 | 1.16 | BREACH | TXN-H1-0011 |
| 6.2 | Revenue «Выручка» | ≥ $6,800,000.00 | 9,512,880.44 | 9,512,880.44 | COMPLIANT | TXN-H1-0041 |
| 6.3 | Related-party payments | ≤ $350,000.00 | 268,904.55 | 268,904.55 | COMPLIANT | null |
