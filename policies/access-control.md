# Access Control Policy

*Fictional organisation. Portfolio exercise. Not a certification audit.*

- **Status:** Draft v0.1, proposed by the gap assessment on 2026-11-29. Not yet approved by Acme.
- **Owner:** ROLE-CTO (Chief Technology Officer). Run day to day by ROLE-ITH (IT Head).
- **Approver:** ROLE-CEO
- **Review cycle:** Every 12 months, and after a major incident or a significant change to either environment.
- **Scope:** The full ISMS scope: the platform, the legacy environment (P-045) and corporate IT (A-10 to A-13). It applies to all employees, contractors and supplier staff who hold an Acme account.

Time targets in this draft are proposals for Acme to confirm.

## Why this policy

Acme has no access control policy (P-017). Access is granted on a chat or ticket request, with no role matrix and no review (P-053; gaps 5.15, 5.18, 8.3). The legacy environment has no SSO, its VPN takes only a password (P-110) and some accounts are shared (P-052; gaps 5.16, 5.17, 8.5). Six engineers hold standing cloud admin rights, and the root credentials sit in a shared vault (P-054, P-106; gap 8.2). Leaver accounts are closed with no deadline (P-032). Every engineer can read every repository (P-076; gap 8.4). The NBFC's 2026 finding on borrower-data access reviews is still open (P-023, P-105). This policy treats R-03, R-16, R-18, R-19 and R-23, and covers the access-control safeguard in DPDP Rule 6 (D-10).

## Rules

### Authentication

1. Each person uses one named account. Shared accounts are not allowed. The shared legacy accounts (P-052) are replaced with named accounts within 30 days (RM-07).
2. Every system that can use it signs in through the office-suite SSO (V-02) with MFA. This includes the legacy VPN, which gets MFA within 30 days of approval (P-110), and the legacy back-office apps.
3. A system that cannot use SSO needs its own MFA, or an approved exception with a compensating control. Its accounts are listed in the access register.
4. No SaaS tool holds company data until it is connected to SSO (P-080). The supplier security policy covers approval.

### Role-based access

5. Each asset owner keeps a role matrix for their systems, based on need to know and least privilege. For example, ROLE-HOE-LEGACY owns it for A-01 to A-04.
6. Access is granted only through a ticket that names the role and is approved by the person's manager and the asset owner. A chat message is not an approval.
7. Access to borrower data (PD-04) and payer data (PD-05) is limited to the roles in the matrix, in line with the partner contracts (P-095, P-096) and the NBFC audit's access-review observation (P-023).

### Joiners, movers and leavers

8. Joiners get only the access their role matrix gives.
9. Movers lose the access of their old role within 5 working days of the move.
10. Leavers lose all access on their last working day, and at once if dismissed. This covers SSO, SaaS tools outside SSO, VPN, legacy and cloud accounts. ROLE-HOP raises the leaver ticket at least 2 working days ahead when the date is known.
11. Each month, the IT Head reconciles the HR leaver list against the SSO directory, the SaaS register, and the VPN and legacy account lists. Any live leaver account is closed the same day.

### Privileged access

12. Cloud administrator rights (P-054) are not standing. An engineer requests time-limited elevation of up to 8 hours, approved by the CTO or another administrator, with the reason recorded.
13. The cloud root account is break-glass only. Each use needs CTO or IT Head approval, raises an alert, and is reviewed within 1 working day.
14. Every production change made outside the pipeline (P-106) is logged and reviewed by a second engineer within 2 working days.
15. Legacy engineers use named admin accounts with logged privilege elevation, not standing full shell rights (P-112).
16. Privileged actions in both environments are sent to the central log store described in the incident management policy.

### Service accounts

17. Every database, application and pipeline service account (P-075) has a named owner, a written purpose and only the rights it needs. It cannot be used for interactive login.
18. Service account secrets, including legacy and CI secrets (P-114), are kept in the provider's secrets manager and rotated when someone who knew them leaves.

### Source code

19. Access in the Git service (V-03) follows teams. Engineers and contract developers get access only to the repositories they work on (P-076).
20. Main branches are protected and need review before merge, in legacy repositories too. Repository admin rights are limited to named leads.

### Access reviews

21. Asset owners review access and record the result:
    - **quarterly** for privileged accounts (cloud admins, root, legacy admins, repository admins), service accounts, and systems holding borrower data (PD-04);
    - **annually** for all other systems.
22. Rights no longer needed are removed within 5 working days of the review. The first borrower-data review is shared with the NBFC to close its observation (P-023).

## Compliance and exceptions

The IT Head checks compliance each quarter and reports to the CTO. Breaches of this policy go through the HR disciplinary procedure. An exception needs a written reason, a compensating control and an end date. The policy owner approves it, and the residual risk is accepted at the level set in methodology §5.4: High or Critical needs the CEO, with a report to the board. Exceptions are reviewed at least every 6 months.

## Related

- Controls: 5.15, 5.16, 5.17, 5.18, 8.2, 8.3, 8.4, 8.5
- Risks: R-03, R-16, R-18, R-19, R-23
- DPDP: D-10, D-22
