# Incident Management Policy

*Fictional organisation. Portfolio exercise. Not a certification audit.*

- **Status:** Draft v0.1, proposed by the gap assessment on 2026-11-29. Not yet approved by Acme.
- **Owner:** ROLE-CTO (Chief Technology Officer). External notices: ROLE-HOC (Head of Compliance).
- **Approver:** ROLE-CEO
- **Review cycle:** Every 12 months, after every High incident, and when a reporting law or partner contract changes.
- **Scope:** The full ISMS scope: the platform, the legacy environment (P-045) and corporate IT.

Time targets in this draft are proposals for Acme to confirm.

## Why this policy

Acme has no incident policy, plan or playbook (P-081). There is no reporting route (P-035), security monitoring (P-063), evidence procedure (P-084) or CERT-In point of contact (P-083). The 2025 customer list emailed to the wrong merchant was never logged or reported (P-082). The NBFC's 2026 audit flagged the missing plan (P-023). This policy answers gaps 5.5, 5.24 to 5.28, 6.8, 8.15 and 8.17, and risks R-06, R-07, R-08 and R-13.

## Key terms

- **Personal data breach:** any unauthorised processing, loss or accidental disclosure of personal data. A misdirected email counts (DPDP Act s.2(u)).

## Roles

- **Incident Manager:** IT Head (ROLE-ITH); deputy ROLE-HOE-PLATFORM. Runs triage and response, and escalates to the CTO.
- **CERT-In point of contact and all external notices:** Head of Compliance (ROLE-HOC); deputy IT Head.
- **Customer and merchant messages:** ROLE-HOOPS, approved by ROLE-HOC.
- **Board, investors, media:** CEO (P-101).

## Rules

### Report and triage

1. Anyone who suspects an event reports it at once through the security reporting channel (a monitored mailbox and chat channel), not by private message.
2. Record the time Acme first noticed the event or was told about it. Legal clocks start then.
3. The Incident Manager triages within 1 hour and records a severity (High, Medium, Low) in the incident register, including for events that are not incidents. Outside working hours, reports go to the platform on-call engineer (P-063), who pages the Incident Manager and ROLE-HOC at once, so the 1-hour triage and the 6-hour CERT-In clock still hold.
4. An incident at a supplier holding Acme data (for example V-09 or V-11) is handled as Acme's own.

### Respond

5. Contain, remove the cause and recover, using playbooks for: stolen credentials or VPN misuse; intrusion into Acme Rewards or the legacy segment; ransomware; misdirected or leaked personal data; card data exposure; supplier breach.
6. High incidents go to the CTO at once and the CEO within 2 hours.

### Notify

7. ROLE-HOC sends these notices. Where no legal limit applies, the time is a proposal or set by contract.

| Who | When | Trigger | Source |
|---|---|---|---|
| CERT-In | Within 6 hours of noticing or being told | An Annexure I incident type, such as a data breach or leak, or an attack on cloud or digital payment systems | CERT-In Directions No. 20(3)/2022-CERT-In, direction (ii) |
| Affected Data Principals | Without delay | Any breach of data Acme is Fiduciary for (PD-01 to PD-03, PD-06 to PD-09) | DPDP Act s.8(6); Rule 7(1) |
| Data Protection Board | Without delay; detailed report within 72 hours of becoming aware (longer only if the Board allows on written request) | Same | DPDP Act s.8(6); Rule 7(2) |
| Partner NBFC (V-05) | Promptly, so V-05 can meet Rule 7; as the contract requires (to be confirmed) | Any breach of borrower data (PD-04) or incident affecting Acme Later | D-22; outsourcing contract (P-096) |
| Payment partner (V-04) and affected merchants | Promptly, so they can meet Rule 7 and V-04 can make its 6-hour report to RBI; as the contract requires (to be confirmed) | Any breach of payer data (PD-05) or incident affecting Acme Pay | D-22; L-05 via the V-04 contract (P-095) |

8. Acme names a CERT-In point of contact and deputy and sends their details in the Annexure II format within 30 days of approval. They are kept current, and Acme complies with CERT-In orders (direction (iii)).
9. If facts are incomplete at 6 hours, Acme reports what it knows and follows up (CERT-In FAQs, Q30). No supplier contract moves this duty away from Acme (FAQs, Q13).
10. For PD-04 and PD-05 Acme acts mainly as a Data Processor and does not notify the Board or Data Principals itself unless the Fiduciary asks. This holds unless counsel finds Acme a Data Fiduciary or joint Data Fiduciary for that data (D-22); in that case Acme gives the Rule 7 notices itself. Either way, Acme gives the Fiduciary what Rule 7 needs: nature, extent, timing, likely impact and mitigation.
11. The DPDP notices apply from 13 May 2027. Until then Acme follows the same steps as practice. Rule 7 has no size threshold: every personal data breach is notified.

### Evidence, logs and time

12. Preserve evidence (snapshots, logs, chain-of-custody record) before changing affected systems.
13. Keep logs of all ICT systems for a rolling 180 days in India (direction (iv)). From 13 May 2027, keep logs of personal-data processing for at least one year (DPDP Rule 6(1)(e)). Legacy host logs move to the central log store in the India region (P-062).
14. Synchronise clocks to an NIC or NPL source, or one traceable to them (direction (i)). The cloud provider's time service is acceptable for cloud hosts (FAQs, Q42). Legacy VMs move off the public NTP pool (P-066).

### Learn

15. Hold a post-incident review within 10 working days of closing every High or Medium incident. Track actions to closure with owners and due dates (P-105).
16. Run a tabletop exercise twice a year, including a 6-hour CERT-In drill and a breach-notice drill.
17. Teach every joiner, and all staff each year, how to report an event.

## Compliance and exceptions

The CTO reviews the incident register each quarter and reports trends to the CEO. An exception needs a written reason and an end date. The policy owner approves it, with the residual risk accepted at the level set in methodology §5.4. No exception can waive a legal time limit.

## Related

- Controls: 5.5, 5.24, 5.25, 5.26, 5.27, 5.28, 6.8, 8.15, 8.16, 8.17
- Risks: R-06, R-07, R-08, R-13
- DPDP: D-11, D-13, D-22
- Legal register: L-01, L-02, L-05
