# Data Protection Policy

*Fictional organisation. Portfolio exercise. Not a certification audit.*

- **Status:** Draft v0.1, proposed by the gap assessment on 2026-11-29. Not yet approved by Acme.
- **Owner:** ROLE-HOC (Head of Compliance), who also acts as Acme's data-protection lead.
- **Approver:** ROLE-CEO
- **Review cycle:** Every 12 months, and when DPDP law or a partner contract changes.
- **Scope:** All personal data in the ISMS scope: the platform, the legacy environment (P-045) and corporate IT, including data held for Acme by suppliers.

Time targets in this draft are proposals for Acme to confirm.

## Why this policy

Nobody at Acme has a privacy role (P-012). The 2023 privacy policy gives no purposes, rights or contact (P-085). Rewards bundles consent into its terms, sends opt-out marketing (P-086), keeps data with no retention limit (P-088), has unowned export and erasure pages (P-089) and does not check age (P-087). Support tickets sit outside India (P-091). Rewards stores saved cards outside the payment partner's tokenisation (P-098). This policy answers gaps 5.34, 8.10 and 8.11, and risks R-01, R-09 to R-12, R-14 and R-15.

Most DPDP duties apply from 13 May 2027 (L-01). This policy prepares Acme for that date, with every rule working by 31 March 2027.

## Rules

### Roles

1. Acme is the **Data Fiduciary** for PD-01 to PD-03 and PD-06 to PD-09 and meets the DPDP duties for them directly.
2. For borrower data (PD-04) and payer data (PD-05), Acme acts mainly as a **Data Processor** for the NBFC (V-05), the payment partner (V-04) and merchants (D-22). Acme uses that data only on their instructions. Any use for Acme's own purposes, such as linking payer data to Rewards accounts, would make Acme a Fiduciary for that use and needs ROLE-HOC's prior approval. Counsel is to confirm both roles, including whether Acme is a joint Data Fiduciary with the NBFC for PD-04, since Acme brands Acme Later, chooses the KYC provider V-06 and holds PD-04 on its own platform (D-22).
3. Acme is not a Significant Data Fiduciary (P-094). ROLE-HOC checks for any notification each quarter.

### Notice, consent and withdrawal

4. Each product has a stand-alone notice that lists the personal data, each purpose and how to withdraw consent, use rights and complain to the Board. It is available in English or any Eighth Schedule language, at the person's choice (Act s.5; Rule 3).
5. Marketing needs separate opt-in consent. Rewards accounts that have not opted in receive no marketing after 13 May 2027 (P-086).
6. Acme records, per person, the notice version shown and each consent and withdrawal, so it can prove them (Act s.6(10)).
7. Withdrawal is as easy as giving consent. Processing stops within 5 working days, and ROLE-HOC tells the processors that hold the data (V-09, V-10, V-11) to stop too (Act s.6(6)).
8. Each data category has a recorded lawful ground before it is used (D-07).

### Data Principal rights

9. ROLE-HOC owns the handling of all rights requests. ROLE-HOE-LEGACY owns the Rewards export and erasure pages (P-089) and makes sure every request from them reaches the tracked queue.
10. All requests (Rewards pages, email, support) go into one tracked queue. Acme answers within 30 days.
11. Acme publishes a data-protection contact (Rule 9) and a grievance route with a published response period of no more than 90 days (Rule 14(3); how that limit applies is not yet confirmed, see D-15). The lending grievance officer (ROLE-GRO) passes any data-protection request to the queue (P-090).
12. A request about PD-04 or PD-05 goes to the Fiduciary within 2 working days, and Acme carries out its instruction.

### Retention and erasure

13. ROLE-HOC keeps a retention schedule for every PD category, including dormant Rewards accounts, the CRM copy held since 2021, and support tickets (P-088).
14. Personal data, related traffic data and processing logs are kept for at least one year from processing, then erased unless another law needs longer (Rule 8(3)).
15. Subject to rule 14, data is erased once consent is withdrawn or the purpose is served, whichever is first (Act s.8(7)). Erasure covers the CRM copy, backups and processors, and is logged.

### Children

16. Rewards sign-up asks for date of birth. Under-18s are blocked until a verifiable parental-consent flow exists (Act s.9; Rule 10).
17. Accounts flagged as minors get no marketing, tracking or analytics events (P-087).

### Support tickets and data outside India

18. Payer data, card data, PAN and KYC details stay out of V-09 tickets. The tool redacts payer fields and transaction references, existing payer data is purged, and payment investigations move to an India-hosted tool, as the V-04 India-only term requires (P-095, L-03).
19. V-09 and V-10 sign data-processing terms within 60 days (roadmap RM-16; supplier security policy). Every transfer outside India is listed in the notice. ROLE-HOC watches for any restriction notified under Act s.16.

### Saved cards in Acme Rewards

20. Acme Rewards stops storing card data within 30 days of roadmap start (RM-05; the roadmap starts when the ISMS sponsor approves it). Stored card numbers and any verification data are purged from its datastore and backups.
21. Saved-card checkout returns only through the payment partner's (V-04) tokenisation. Acme keeps no more than the last four digits and the issuer name (L-08), which also keeps Rewards out of PCI DSS storage scope (L-09). Acme confirms the result with V-04 in writing (R-01).

### Safeguards and new processing

22. Personal data is protected under the access control policy, and breaches are handled under the incident management policy (D-11). Production data is masked before it is copied to staging (P-050).
23. A privacy review, signed off by ROLE-HOC, is completed before any new product or new use of personal data (P-093).

## Compliance and exceptions

ROLE-HOC reports rights requests, missed deadlines and erasure runs to the CEO each quarter. An exception needs a written reason and an end date. The policy owner approves it, with the residual risk accepted at the level set in methodology §5.4. No exception can override a legal duty.

## Related

- Controls: 5.14, 5.34, 8.10, 8.11
- Risks: R-01, R-09, R-10, R-11, R-12, R-13, R-14, R-15
- DPDP: D-01, D-03, D-04, D-05, D-07, D-12, D-13, D-14, D-15, D-16, D-17, D-18, D-20, D-22
- Legal register: L-01, L-03, L-08, L-09
