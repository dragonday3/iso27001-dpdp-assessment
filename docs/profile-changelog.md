# Acme profile changelog

> Fictional organisation. Portfolio exercise. Not a certification audit.

[`data/profile.yml`](../data/profile.yml) was committed before any control was assessed. Every change after v1 is logged here with a date and a reason, so the assessment cannot be quietly fitted to a changed profile.

| Date | Version | Change | Reason |
|---|---|---|---|
| 2026-11-29 | v1 | Initial profile, committed before any assessment | — |
| 2026-11-29 | v1.1 | Legal register only: added L-08 (RBI Digital Payments – Card-based transaction Directions, 2026, which carry the card-on-file tokenisation ban on storing card data) and L-09 (PCI DSS v4.0.1). Linked them to the interested parties. **No fact (P-NNN) was added or changed.** | P-098, in profile v1 before any scoring, already said that Acme Rewards saves payment cards outside the payment partner's tokenisation. The legal mapping for that fact was missed in v1 and was pointed out in review after Phase 3. Both entries are `applies: contract`: RBI is context only under the scope decision, and PCI DSS is contractual by nature. Contract entries never raise gap severity (methodology §4), so **no control score or severity changed**. This was checked by recomputing (control gaps before and after: High 22, Medium 43, Low 28). The saved-cards issue is carried into the risk register instead. |
| 2026-11-29 | v1.2 | Legal register only. L-01's open point on Acme's DPDP role for PD-04 and PD-05 is resolved: Acme is mainly a Data Processor for both, with reasoning from P-005, P-095 and P-096. Added an open point that s.16(2) keeps stricter Indian law; whether it covers the RBI storage rule was not researched. **No fact (P-NNN) was added or changed.** | Phase 5 mapping, from the official Act and Rules text. The role is the assessor's legal analysis of existing facts, so it is recorded in the legal register and the DPDP mapping (D-22), not as a new fact. No control score changed: legal escalation uses L-01's fixed `controls` list, which did not change. |
