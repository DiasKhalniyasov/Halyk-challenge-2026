# Independent re-derivation — Scenario J4 · Altai Metals Holding B.V. · ACC-7604 · Covenant year 2025

Sources used: `pipeline/data/txt/*.txt` (6 files matched by `grep -l "ACC-7604"`) + `master_ledger_2025.csv` rows with account_id starting `ACC-7604`. Nothing else.

## Documents

| File | Type | Verdict | Proving line (verbatim) |
|---|---|---|---|
| 690dbb5354b8 | Credit Agreement dated 1 Jan 2025 | **ACTIVE** | "THIS CREDIT AGREEMENT ... as of 1 January 2025 ... the Covenant Period, being 2025-01-01 to 2025-12-31" |
| dddab18ec9a9 | Credit Agreement dated 1 Jan 2024 | **STALE** | "SUPERSEDED - PRIOR-YEAR AGREEMENT (2024). Amended and restated by the current-period Agreement. NOT OPERATIVE." |
| ac803c306844 | Auditor report AR-2025-0106 (agreed-upon review procedures) | **FINAL — binds** | "Determinations recorded below are the auditor's final position for covenant-testing purposes." |
| adf42e1bdbf2 | Auditor interim schedule AR-2025-8509 | **DRAFT — establishes nothing** | "DRAFT - INTERIM FIELDWORK SCHEDULE. Circulated for discussion only and superseded by the final report on agreed-upon review procedures. NOT THE AUDITOR'S CONCLUDED POSITION." |
| e3c33c7e933b | Notes to the Financial Statements FY2025 + Covenant Compliance Addendum | **FINAL — binds** | "AUDIT FILE REF ACC-7604/FY2025 ... Year ended 31 December 2025"; Note 8: "The determinations on this matter are set out in report on agreed-upon review procedures No. AR-2025-0106 ... No reclassifications were required for the covenant period." |
| f28adf762355 | KYC file KYC-ACC-7604-2025 (Sary-Arka Bank JSC, Group Compliance) | **Binds for due-diligence designations** | "File Reference | KYC-ACC-7604-2025" |

Account-id match confirmed for every document ("Account ACC-7604" appears in each). Company name never used alone for matching.

## Covenant terms (ACTIVE agreement 690dbb5354b8, Article V)

### 5.1 (verbatim)
> "Section 5.1 Springing Limitation on Transfers to Unrestricted Subsidiaries. The Borrower, Altai Metals Holding B.V., shall not, at any time during the period from 2025-01-01 to 2025-12-31 when its Net Leverage Ratio exceeds 2.50x, sell, transfer, contribute or otherwise dispose of any asset constituting Collateral to any Unrestricted Subsidiary where the aggregate value of all such transfers exceeds $500,000.00. For purposes of this covenant, an Unrestricted Subsidiary means any subsidiary designated as unrestricted and accordingly falling outside the collateral perimeter of this Agreement, as recorded in the Borrower's customer due-diligence records; a transfer to a Restricted Subsidiary shall not be counted. This restriction is suspended at any time when the Net Leverage Ratio does not exceed 2.50x..."

Parsed: dollar threshold → actual is a dollar SUM of transfers to Unrestricted Subsidiaries; direction ≤ $500,000.00; applicability condition NLR > 2.50x. (Stale 2024 agreement had 3.25x trigger — not operative.)

Term resolutions:
- "Net Leverage Ratio" → defined in Section 5.2 of the same active agreement; computed below from ledger = 2.6764 (> 2.50 → restriction ACTIVE).
- "Unrestricted Subsidiary ... as recorded in the Borrower's customer due-diligence records" → KYC file f28adf762355: Entry 1 Oskemen Rolling Mill LLP = RESTRICTED; Entry 2 Altai Ore Processing LLP = UNRESTRICTED.
- "asset constituting Collateral" → Article IX: "The Borrower's obligations are secured by pledges over assets identified in separate security documents". Borrower's processing equipment is Borrower plant; no document carves it out of the security package. Treated as Collateral.

### 5.2 (verbatim)
> "Section 5.2 Maximum Net Debt Leverage. The Borrower ... shall not permit its Net Leverage Ratio to exceed 3.00x as measured over the period from 2025-01-01 to 2025-12-31. For purposes of this covenant, the Net Leverage Ratio means Net Debt divided by EBITDA, where Net Debt means the aggregate principal amount of Financial Indebtedness drawn during the period less all scheduled principal repayments made in that period, and EBITDA means Revenue less Operating Expenses, in each case determined on the basis of the Borrower's audited accounts and converted into United States dollars at the exchange rates the Borrower's auditors adopt for covenant-compliance purposes."

Parsed: ratio; direction ≤ 3.00x; period FY2025.

Term resolutions:
- "Financial Indebtedness drawn during the period" → ledger TXN-J4-0087 (Halyk Bank, "Term loan facility drawdown 2025", +9,738,799.03 USD, 2025-02-05).
- "scheduled principal repayments made in that period" → ledger TXN-J4-0067 (Halyk Bank, "Term loan principal repayment 2025", −1,533,903.69 USD, 2025-12-18).
- "Revenue" / "Operating Expenses" "determined on the basis of the Borrower's audited accounts" → FS notes e3c33c7e933b are the audited FY2025 accounts; they contain no line-item figures, so the audited basis = ledger rows with the FINAL auditor determinations applied. Final report ac803c306844 records exactly one determination (FX, §4.1); FS Note 8 confirms "No reclassifications were required for the covenant period."
- "exchange rates the Borrower's auditors adopt for covenant-compliance purposes" → final report §4: "Non-USD amounts are converted for covenant testing at the rate implicit in the actual settlement of the period's transactions; no separate table of rates is maintained." Implicit rate from §4.1 = 64,322.63 / 57,338.50 = **1.1218052443 USD/EUR**. (FS Note 5's National-Bank rates apply "in the ordinary course of preparation"; the Covenant Compliance Addendum Note 8 expressly routes covenant FX to AR-2025-0106, so the settlement-implicit rate governs covenant testing. Source of rate: doc, not an assumption.)

### 5.3 (verbatim)
> "Section 5.3 Maximum Quarterly Revenue Concentration. The Borrower ... shall not permit Revenue recognised in any single fiscal quarter falling within the period from 2025-01-01 to 2025-12-31 to exceed 0.30x, expressed as a multiple of Revenue for that period taken as a whole. For purposes of this covenant, Revenue shall be attributed to the fiscal quarter in which it is recognised and shall be converted into United States dollars at the exchange rates the Borrower's auditors adopt for covenant-compliance purposes..."

Parsed: coefficient threshold → actual is a RATIO (max single-quarter Revenue / full-period Revenue); direction ≤ 0.30x.

Term resolutions: "Revenue" and FX as in 5.2; "fiscal quarter in which it is recognised" → each genuine sales row's date and its narrative quarter agree (Q1 row dated 2025-03-14, Q2 dated 2025-06-20, Q3 dated 2025-08-22, both Q4 rows dated 2025-11-12 / 2025-12-04).

## Related parties / subsidiary designations (KYC f28adf762355)

This KYC file contains NO ownership-percentage table and states no percentage threshold; its related-party content is two categorical designation entries (quoted verbatim):

> "Entry 1. Counterparty "Oskemen Rolling Mill LLP" is a designated RESTRICTED SUBSIDIARY of the Borrower Relationship: Wholly owned operating subsidiary within the Borrower's Restricted Group: It is a member of the Restricted Group under the Facility:"
>
> "Entry 2. Counterparty Altai Ore Processing LLP" is a designated UNRESTRICTED SUBSIDIARY of the Borrower: Relationship: Operating subsidiary designated as UNRESTRICTED and accordingly outside the collateral perimeter of the Facility: It sits outside the Restricted Group; transfers of assets to this fall outside the Facility's covenant and collateral scope: falling entity"

R1 TABLE–PROSE CROSS-EXAM: the garbled sentence in Entry 2 ("transfers of assets to this fall outside the Facility's covenant and collateral scope") could be misread as exempting transfers to Altai Ore Processing LLP from covenant 5.1. Rejected: clause 5.1 assigns the KYC file exactly one role — recording which subsidiaries are "designated as unrestricted and accordingly falling outside the collateral perimeter". The KYC sentence restates that perimeter fact (the ENTITY is outside the collateral perimeter); reading it as a covenant exemption would nullify 5.1, whose entire purpose is to cap transfers to precisely such out-of-perimeter entities. A bank compliance file cannot amend the credit agreement (Article XIV: amendment only "by written supplemental agreement signed by authorised representatives of both parties"). No other modifying prose.

R4 per-counterparty verdicts (categorical designations; no percentage arithmetic exists in this KYC to apply):
- Oskemen Rolling Mill LLP: designated RESTRICTED → transfers to it "shall not be counted" under 5.1 → not in scope.
- Altai Ore Processing LLP: designated UNRESTRICTED → transfers to it ARE counted under 5.1.
- No other counterparty appears in the due-diligence records → no other counterparty is an Unrestricted Subsidiary.

## Ledger selection (63 rows for ACC-7604; no sub-account rows ACC-7604-0N exist in the ledger)

Borrower's actual business per documents: metals holding — smelting, refining, cathode production, metals export (agreement recitals; counterparties Kazakh Metals Trading JSC, Altai Cathode Buyers LLP, Donau Metallhandel GmbH; subsidiaries Oskemen Rolling Mill / Altai Ore Processing).

INCLUDED — Revenue (5.2, 5.3):
| txn | date | counterparty | description | amount |
|---|---|---|---|---|
| TXN-J4-0029 | 2025-03-14 | Kazakh Metals Trading JSC | Refined metals export sales settlement Q1 | +3,157,036.55 USD |
| TXN-J4-0071 | 2025-06-20 | Kazakh Metals Trading JSC | Refined metals export sales settlement Q2 | +2,450,377.69 USD |
| TXN-J4-0047 | 2025-08-22 | Altai Cathode Buyers LLP | Cathode offtake sales settlement Q3 | +2,959,181.72 USD |
| TXN-J4-0051 | 2025-11-12 | Kazakh Metals Trading JSC | Refined metals export sales settlement Q4 | +585,037.63 USD |
| TXN-J4-0075 | 2025-12-04 | Donau Metallhandel GmbH | European smelter offtake sales settlement Q4 | +2,903,650.09 EUR → ×1.1218052443 = +3,257,329.90 USD |

INCLUDED — Operating Expenses (5.2):
| txn | date | counterparty | description | amount |
|---|---|---|---|---|
| TXN-J4-0026 | 2025-04-09 | Oskemen Plant Services LLP | Smelter servicing and furnace maintenance H1 | −5,926,340.59 USD |
| TXN-J4-0073 | 2025-10-15 | Oskemen Plant Services LLP | Smelter servicing and furnace maintenance H2 | −3,417,033.17 USD |

INCLUDED — Net Debt legs (5.2): TXN-J4-0087 drawdown +9,738,799.03; TXN-J4-0067 scheduled principal repayment −1,533,903.69 (both Halyk Bank of Kazakhstan JSC, the Lender).

INCLUDED — 5.1 transfer population: TXN-J4-0074 (2025-09-18, Altai Ore Processing LLP, "Processing equipment transfer to group entity", −822,266.56 USD) → transfer of Borrower equipment to the UNRESTRICTED subsidiary → counted at $822,266.56.

EXCLUDED near-misses (one-line reasons):
- TXN-J4-0020 (Oskemen Rolling Mill LLP, "Rolling equipment transfer to group entity", −820,899.28): transfer to a RESTRICTED Subsidiary — clause 5.1: "a transfer to a Restricted Subsidiary shall not be counted". Also not opex (asset transfer).
- TXN-J4-0074 as an expense: originally recorded Capital Expenditure (per draft AR-2025-8509 §4.1); the draft's re-characterisation to Marketing Expense is a superseded working paper ("NOT THE AUDITOR'S CONCLUDED POSITION") and FS Note 8 confirms "No reclassifications were required" → stays capex → NOT an Operating Expense in EBITDA.
- TXN-J4-0019, -0014, -0021 (interest on facilities): finance costs, not Operating Expenses; EBITDA = Revenue − Operating Expenses (and interest is definitionally outside EBITDA). -0019 also narrative/date mismatch (posted Sep, says "December") and paid to "Hartley Water Works".
- TXN-J4-0068, -0013, -0061, -0015 (interest income): not Revenue from contracts with customers (FS Note 3 IFRS 15 — goods/services), non-operating.
- TXN-J4-0055, -0022, -0030, -0036, -0079, -0086, -0054, -0070, -0038, -0035, -0049, -0024, -0004 (VAT refunds, tax reversals, insurance/utility rebates, deposits returned, lease incentives, service credits): non-revenue credits; several carry 2026 or wrong-month narratives and incoherent counterparties.
- TXN-J4-0025 (+413,148.28 EUR, "Payroll overfunding returned — October 2026"): future-period narrative, not revenue; decoy — no conversion needed since excluded.
- Decoy debit bulk (34 rows) summarized: payroll/tax/utility/marketing/insurance/rent lines whose counterparties are incoherent with the payment type (payroll paid to "Initech Software Licenses", electricity to "Hartley Security Group", municipal tax to "Glenwood Stationery Associates", social tax to "Ashford Supply Group", sewer levy to "Ironwood Payroll", district heating to "Juniper Office Supplies", compressed air to "Bridgeport Office Supplies", tax penalty to "Kingsley Office Supplies", etc.), absurd magnitudes (−236,749,597.66 "hourly payroll February"; −164,772,925.48 social tax; −37,151,058.29 motor insurance; −22,575,183.76 payroll funding; −22,451,337.23 municipal tax; −19,651,822.86 printed marketing), and/or out-of-period narratives (2024: -0037, -0009, -0062, -0042, -0056(H2 ambig.); 2026: -0063, -0080, -0002, -0001). None matches a clause-named category for this smelting business: excluded from Revenue and Operating Expenses.
- Cut-off: every ledger row is DATED within 2025-01-01..2025-12-31, so no row is excluded on date alone; the 2024/2026 narrative mismatches above are decoy markers, flagged per row.

## Adjustments (final audit only)

- Final report ac803c306844 §2: "Where the documentation supporting a posting was inconsistent with the classification originally applied, the classification has been restated... Where the evidence was inconclusive, the original classification stands and is not reported here." → the ONLY determination recorded is §4/§4.1 (FX). No add-backs, no off-ledger items, no set-amounts, no reclassifications (FS Note 8: "No reclassifications were required for the covenant period.").
- FX determination §4.1 (verbatim): "Settlement with Donau Metallhandel GmbH: an invoice of 57,338.50 EUR was settled by a payment of $64,322.63, stated net of a correspondent bank charge of $1,043.26, which does not form part of the converted amount." → the $64,322.63 payment is already net of the charge; the charge is outside the converted amount, so implicit rate = 64,322.63 / 57,338.50 = 1.12180524429... USD/EUR. R1 check on this prose: the only modifier is the bank-charge exclusion, applied as quoted; no other modifying prose.
- Draft AR-2025-8509 §4.1 (TXN-J4-0074 capex → marketing): DISREGARDED — draft establishes nothing; superseded in its entirety per its own banner and §1.

## Computation

FX rate: 64,322.63 / 57,338.50 = 1.1218052443 USD/EUR.
TXN-J4-0075: 2,903,650.09 EUR × 1.1218052443 = 3,257,329.8986 USD.

Revenue by quarter:
- Q1 = 3,157,036.55
- Q2 = 2,450,377.69
- Q3 = 2,959,181.72
- Q4 = 585,037.63 + 3,257,329.8986 = 3,842,367.5286
- Total Revenue = 12,408,963.4886

Operating Expenses = 5,926,340.59 + 3,417,033.17 = 9,343,373.76
EBITDA = 12,408,963.4886 − 9,343,373.76 = 3,065,589.7286
Net Debt = 9,738,799.03 − 1,533,903.69 = 8,204,895.34

**5.2 — Net Leverage Ratio** = 8,204,895.34 / 3,065,589.7286 = **2.676449** ≤ 3.00 → COMPLIANT.
R3 counterfactuals (base 2.6764 compliant):
- without TXN-J4-0067 (repayment): 9,738,799.03 / 3,065,589.73 = 3.1768 > 3.00 → BREACH → flips. ✅ evidence
- without TXN-J4-0087 (drawdown): −1,533,903.69 / 3,065,589.73 = −0.5004 → still compliant, no flip.
- without TXN-J4-0071: 8,204,895.34 / 615,212.04 = 13.34 → flips; without TXN-J4-0047: 77.11 → flips; without TXN-J4-0051: 3.3077 → flips; without TXN-J4-0029: EBITDA −91,446.82 → ratio −89.72, no numeric flip; without TXN-J4-0075: EBITDA −191,740.17 → ratio −42.79, no numeric flip; without TXN-J4-0026: 0.9125 no flip; without TXN-J4-0073: 1.2657 no flip.
Multiple single-txn removals flip; TXN-J4-0067 chosen as evidence — it is the covenant-defining leg (the scheduled repayment that holds Net Debt below the breach line): with 2.6764 compliant / without 3.1768 breach.

**5.1 — Transfers to Unrestricted Subsidiaries while NLR > 2.50x**
Springing condition: NLR (as measured over the period, the only NLR the documents define) = 2.676449 > 2.50 → restriction ACTIVE for the period. (Note it is active "notwithstanding compliance with the maximum Net Leverage Ratio covenant" — expressly anticipated by the clause.)
Aggregate transfers to Unrestricted Subsidiaries = TXN-J4-0074 = **$822,266.56** > $500,000.00 → BREACH.
R3 counterfactuals:
- with TXN-J4-0074: 822,266.56 > 500,000 → BREACH; without: 0.00 ≤ 500,000 → COMPLIANT → flips. ✅ evidence
- without TXN-J4-0087 (drawdown): NLR = −0.5004 ≤ 2.50 → restriction suspended → COMPLIANT → also flips (secondary; the transfer itself is the primary, direct evidence).
- without TXN-J4-0020: no change (never counted) — 822,266.56 either way, no flip.

**5.3 — Quarterly Revenue Concentration**
Shares: Q1 = 3,157,036.55/12,408,963.4886 = 0.254416; Q2 = 0.197468; Q3 = 0.238471; Q4 = 3,842,367.5286/12,408,963.4886 = **0.309645**.
Max = Q4 = 0.309645 > 0.30 → BREACH.
R3 counterfactuals (base 0.309645 breach):
- without TXN-J4-0051: total 11,823,925.86; shares Q1 0.267004, Q2 0.207239, Q3 0.250271, Q4 0.275486 → max 0.275486 ≤ 0.30 → COMPLIANT → flips. ✅ evidence
- without TXN-J4-0075: max share becomes Q1 = 0.344970 → still BREACH, no flip.
- without TXN-J4-0029: max 0.415305 breach; without TXN-J4-0071: max 0.385835 breach; without TXN-J4-0047: max 0.406609 breach → no flips.
Only TXN-J4-0051 flips → evidence.

## Verdicts

| Clause | Metric | Actual (raw) | Rounded | Threshold | Status | Evidence txn |
|---|---|---|---|---|---|---|
| 5.1 | Aggregate transfers to Unrestricted Subsidiaries while NLR > 2.50x | 822,266.56 | 822,266.56 | ≤ $500,000.00 | **BREACH** | TXN-J4-0074 |
| 5.2 | Net Leverage Ratio (Net Debt / EBITDA) | 2.676449 | 2.68 | ≤ 3.00x | **COMPLIANT** | TXN-J4-0067 |
| 5.3 | Max quarterly Revenue / full-period Revenue | 0.309645 | 0.31 | ≤ 0.30x | **BREACH** | TXN-J4-0051 |
