# Supplier Security Policy

*Fictional organisation. Portfolio exercise. Not a certification audit.*

- **Status:** Draft v0.1, proposed by the gap assessment on 2026-11-29. Not yet approved by Acme.
- **Owner:** ROLE-CFO (Chief Financial Officer, owns procurement). Security assessments by ROLE-ITH (IT Head).
- **Approver:** ROLE-CEO
- **Review cycle:** Every 12 months, and after any supplier incident that affects Acme.
- **Scope:** Every supplier whose service handles Acme information or connects to the platform, the legacy environment (P-045) or corporate IT. This includes SaaS bought on a company card.

Time targets in this draft are proposals for Acme to confirm.

## Why this policy

Procurement onboards suppliers with a commercial checklist and no security checks (P-077). Only three contracts carry security terms, all on the other party's paper, and none gives Acme audit rights (P-078). No one reviews suppliers or keeps a list of critical ones (P-079). Teams buy SaaS with a company card; IT found 14 unknown tools in 2026 (P-080). This policy answers gaps 5.19 to 5.23 and 8.21, risks R-14, R-15 and R-24, and the DPDP processor-contract duty (D-08).

## Supplier tiers

Each supplier gets the criticality tier recorded in the supplier register. The tiers below follow the criticality field in the company profile.

| Tier | Meaning | Suppliers today |
|---|---|---|
| Critical | Holds all production data or identities, or is a regulated partner Acme depends on | V-01 cloud provider, V-02 office suite and SSO, V-04 payment partner, V-05 partner NBFC |
| High | Holds large volumes of personal data or code, or access to production | V-03 Git and CI, V-06 KYC provider, V-09 ticketing SaaS, V-11 SMS and email gateway |
| Medium | Limited or pseudonymous data, or an indirect service | V-07 screening, V-10 analytics SaaS, V-12 accounting SaaS, V-13 office ISP |
| Low | No current access to Acme data | V-08 former development agency |

V-04 and V-05 are partners whose contracts put obligations on Acme (P-078). For them, Acme reviews their assurance and meets their flow-down terms, rather than imposing its own clauses.

## Rules

### Register and approval

1. ROLE-CFO keeps a supplier register listing each supplier's business owner, tier, the data it holds, where the data is stored, its contract terms and the date of its last review.
2. No supplier is paid, and no SaaS tool is used with company data, until it is in the register and IT has approved it.
3. SaaS tools are connected to SSO before use (access control policy).
4. Company cards are blocked for SaaS purchases that IT has not approved. Finance checks card spend for new SaaS every quarter.
5. The 14 unknown tools found in 2026 (P-080) are each approved and connected to SSO, or retired, within 60 days of approval of this policy.

### Due diligence before onboarding

6. **Critical:** security questionnaire, an independent assurance report (such as an ISO/IEC 27001 certificate with its scope), a data-location check and an exit plan.
7. **High:** security questionnaire plus an assurance report or equivalent evidence, and a data-location check.
8. **Medium:** short questionnaire and a data-location check.
9. **Low:** the two low-tier questions only (supplier questionnaire Q-02.1, data held and where, and Q-09.4, nothing left over from earlier work), confidentiality terms and a check of what access the supplier needs.

### Contract terms

10. Contracts with critical, high and medium suppliers that handle Acme data include:
    - **Security:** safeguards proportionate to the data, including access control, encryption and logging.
    - **Processor terms** where the supplier processes personal data for Acme (Act s.8(2); Rule 6(1)(f)): act only on Acme's instructions; keep data secure; stop processing on withdrawal; erase on instruction; support rights requests; keep processing logs for at least one year (Rule 8(3)); name sub-processors and get Acme's approval for changes.
    - **Audit rights:** Acme, or an auditor it names, may audit or obtain assurance evidence.
    - **Breach notice:** tell Acme's named security contact within 2 hours of becoming aware, and send a written report within 48 hours, with the facts Acme needs for its CERT-In and DPDP notices (same as supplier questionnaire Q-04).
    - **Data location:** payment data stays in India (L-03 via V-04, P-095) and borrower data stays in India (P-096). Any other location is recorded and approved.
    - **Exit:** return or deletion of Acme data, with written confirmation.
11. Existing contracts get these terms at renewal, or within 12 months, whichever is sooner. V-09 and V-10 come first, within 60 days (roadmap RM-16; R-14).
12. Where Acme acts as processor for V-04 or V-05, contracts with its own suppliers for that data (for example V-06 for KYC) carry the partner's flow-down terms (D-22).

### Ongoing review

13. Each supplier is reviewed at the frequency its tier sets: critical every year and after any incident; high every year; medium every 2 years; low once, at re-engagement or exit.
14. A review checks assurance reports, incidents, changes in service or data location, and open actions. The result is recorded in the register.
15. Supplier incidents are handled under the incident management policy.

### Ending a relationship

16. When a supplier leaves, Acme removes its access and obtains written confirmation that Acme data has been returned or deleted. For V-08, ROLE-HOE-LEGACY confirms within 30 days of approval that the agency has no remaining access or data.

## Compliance and exceptions

ROLE-CFO reports register coverage and overdue reviews to the CEO each quarter. An exception, such as a critical supplier that refuses audit rights, needs a written reason, compensating evidence and an end date. The policy owner approves it, with the residual risk accepted at the level set in methodology §5.4.

## Related

- Controls: 5.19, 5.20, 5.21, 5.22, 5.23, 8.21
- Risks: R-14, R-15, R-24
- DPDP: D-08, D-20, D-22
- Legal register: L-03
