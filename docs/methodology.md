# Assessment methodology

> Fictional organisation. Portfolio exercise. Not a certification audit.

This method was fixed **before** any control was assessed or any risk was scored. It is committed in the same commit as the Acme profile v1, so scores cannot be tuned to fit a story afterwards. Any later change is logged in the changelog at the end of this file, with a date and a reason.

All scales and definitions below are written for this exercise in our own words. They follow the general approach of ISO/IEC 27001:2022 (requirements), ISO/IEC 27005:2022 (risk management) and common capability-maturity practice, without reproducing text from those standards.

## 1. Evidence basis

Every assessed "current state" must cite at least one basis ID:

- `P-NNN`: a fact in [`data/profile.yml`](../data/profile.yml). Profile facts stand in for what an assessor would learn from interviews, document review and walkthroughs at a real client.
- `F-NN`: a finding from the companion penetration test of Acme's legacy environment, taken from a snapshot with its source commit recorded.

If no fact supports a statement, the statement is not made. A missing fact is recorded as "not evidenced", which scores as maturity 0 (see §2). It is not filled in with an assumption.

## 2. Control maturity scale (0–5)

Used for clauses 4–10 and for each applicable Annex A control.

| Level | Name | Meaning in this assessment |
|---|---|---|
| 0 | Absent | Nothing is in place, or nothing is evidenced. |
| 1 | Ad hoc | Something happens, but it depends on individuals. It is not documented, not repeatable, and not applied consistently. |
| 2 | Partial | Some documentation or practice exists, but it covers only part of the scope (for example, the new platform but not the legacy environment), or it is out of date. |
| 3 | Defined | Documented, approved, communicated and applied across the whole ISMS scope. Records exist that show it operating. |
| 4 | Managed | As 3, plus measured: there are metrics or regular reviews, and deviations are detected and acted on. |
| 5 | Optimised | As 4, plus continually improved from measured results and lessons learned. |

Rules:

1. A level is awarded only if **every** condition of that level and of all lower levels is met. When in doubt, take the lower level.
2. Level 3 needs evidence that the control operates, not just a document. A policy that exists but is not followed is level 2 at most.
3. A control that covers the new platform but not the legacy environment (or the reverse) is level 2 at most, because the ISMS scope includes both.
4. **Target maturity** is 3 for every applicable control and for every clause. This is the baseline for a first certification-ready ISMS at a company of Acme's size. A different target needs a written reason in the assessment data.

## 3. Applicability

Every Annex A control is applicable unless one of these is true, and the Statement of Applicability says which:

- the risk or requirement the control addresses does not exist within the ISMS scope (for example, Acme does no in-house software development of a given kind), or
- the control is fully carried by a provider under a shared-responsibility model **and** Acme has no part of it to operate (Acme's own part of a shared control keeps the control applicable).

An exclusion needs a justification that cites a basis ID. A control is never excluded merely because it is not implemented.

## 4. Gap severity

Severity is **computed by the build** from the data. It is never typed by hand.

1. `shortfall = target − maturity`. If `shortfall ≤ 0` there is no gap.
2. Base severity from the shortfall: 1 → **Low**, 2 → **Medium**, 3 or more → **High**.
3. Legal escalation: severity goes up one level (Low → Medium, Medium → High, High → **Critical**) if the control is **legally driven**. That is decided mechanically, never per control: the control number is listed in the `controls` of a legal entry in the profile whose `applies` is `direct` (the law binds Acme itself).

   These control lists were fixed from the legal text in profile v1, before any control was scored. They change only through the profile changelog. The DPDP obligation mapping in `data/dpdp.yml` (Phase 5) links obligations to controls for reporting, but it does not drive escalation, because it is written after scoring.

   Requirements that reach Acme only by contract (`applies: contract`, the RBI instruments) never escalate severity. They stay context, as the scope decision requires.

A control is counted as a "gap" when it is applicable and `shortfall > 0`. Clauses 4–10 use the same shortfall rule and base severity, without legal escalation, and are counted separately as "clause gaps". The report and README counts come from these rules.


## 5. Risk assessment

### 5.1 Likelihood (1–5)

| Score | Name | Guide |
|---|---|---|
| 1 | Rare | Not expected in the next 3 years; needs an unusual combination of events. |
| 2 | Unlikely | Could happen once in 3 years. |
| 3 | Possible | Could happen about once a year. Known weaknesses exist, but exploiting them takes effort or insider access. |
| 4 | Likely | Expected several times a year, or a known weakness is reachable by an external attacker with common tools. |
| 5 | Almost certain | Expected within months, or a weakness has already been shown to be exploitable (for example, by the penetration test). |

### 5.2 Impact (1–5)

Score each dimension and take the **highest**.

| Score | Financial (INR) | Personal data | Regulatory / legal | Operations | Reputation |
|---|---|---|---|---|---|
| 1 | Under 5 lakh | None affected | None | < 1 hour degraded | Not visible outside Acme |
| 2 | 5 lakh to under 25 lakh | Under 100 Data Principals, low-sensitivity data | Minor finding in an audit | 1 to under 4 hours of one service down | Some complaints from a few merchants |
| 3 | 25 lakh to under 1 crore | 100 to under 10,000 Data Principals, or any financial or KYC data | Reportable incident (for example to CERT-In) without a penalty | 4 to under 24 hours of one service down | Local media coverage, merchant churn |
| 4 | 1 crore to 10 crore | 10,000 to 1,00,000 Data Principals | Regulator inquiry, likely penalty, or conditions placed on a licence or partnership | 24 hours or more, or payments down | National media coverage, loss of a partner |
| 5 | > 10 crore | > 1,00,000 Data Principals | Major penalty, suspension of authorisation | Business continuity at risk | Lasting loss of trust |

### 5.3 Risk score and levels

`score = likelihood × impact` (1–25). Computed by the build, never typed.

| Score | Level |
|---|---|
| 1–4 | Low |
| 5–9 | Medium |
| 10–16 | High |
| 20–25 | Critical |

### 5.4 Acceptance criteria and treatment

- **Low**: may be retained by the risk owner. Reviewed annually.
- **Medium**: retained only with the risk owner's sign-off and the CTO's (the CEO's when the CTO owns the risk), or treated. Reviewed every 6 months.
- **High** and **Critical**: must be treated. Retaining one needs a written rationale accepted by the CEO and reported to the board.

Treatment options:

| Option | Meaning |
|---|---|
| Modify | Add or improve controls to reduce likelihood and/or impact. |
| Retain | Accept the risk as it is, within the acceptance criteria above. |
| Avoid | Stop the activity that gives rise to the risk. |
| Share | Transfer part of the risk to another party, for example through insurance or a contract. Accountability stays with Acme. |

Each risk has one named owner (a role, not a person), at least one linked asset, and at least one linked Annex A control for treatment. **Residual risk** is the risk re-scored as if the planned treatment were complete. Residual scores may not exceed inherent scores.

### 5.5 Risk sources

- Asset and profile-based: built from the asset register and profile facts.
- Penetration-test-based: a risk that comes from a pentest finding cites its `F-NN` ID. Its likelihood reflects the demonstrated exploitability (§5.1, score 5 where the finding shows exploitation).

## 6. DPDP obligation mapping

Each obligation records the section and/or rule number, the official source URL, the date the citation was verified, and the commencement date as verified. Anything not confirmed from an official source is marked `unverified` and reported as such. Obligations that apply only to a notified Significant Data Fiduciary are marked "if notified" (see the profile).

## Changelog

| Date | Change | Reason |
|---|---|---|
| 2026-11-29 | v1, fixed before assessment | — |
| 2026-11-29 | Interpretation notes for §2, added during Phase 3, after the first scoring pass (see below). Level definitions and rules 1–4 are unchanged. | The first pass showed cases the level wording did not name. The notes say how they were scored, so they are scored the same way everywhere. |
| 2026-11-29 | Interpretation notes for §5, added during Phase 4, after the first risk-scoring pass (see below). Scales, bands and acceptance criteria are unchanged. | The first draft of the risk register relied on scoring conventions that were only written in a data-file comment. Review found them unlogged and unevenly applied. |

### Interpretation notes for §2 (2026-11-29, Phase 3)

Written after the first scoring pass, then applied to every control and clause. Each note either narrows a level or settles a tie downwards, in line with rule 1. None of them adds a new way to reach a higher level.

1. **Partial coverage is wider than environments.** Covering only part of the ISMS scope counts as partial under rule 3, so the item scores 2 at most. Part of the scope can mean part of the environments, the people (for example, employees but not contractors), the sites, or the kinds of assets and devices (for example, laptops in MDM, or the UPS but not other equipment). A practice that covers the whole scope but leaves out part of what the control requires is not partial scope. Rule 1 applies to it.
2. **Side effects score 1.** A measure that exists only as a by-product of another control, with no rule of its own, scores 1. Examples: a screen lock that exists only where MDM pushes it, or dependency scanning that comes with the CI pipeline.
3. **Defaults and third-party measures score 1.** This covers measures Acme relies on but does not manage: provider or operating-system default settings (for example, default log retention or default time sources) and landlord facilities such as lobby CCTV. Higher levels depend on what Acme itself sets and runs.

A draft of these notes had two more. One gave level 2 to documents whose content falls short, and to consistent practice that is not written down. The other counted platform outage handling as incident management. Both were dropped in review. The first added a way to reach level 2 that the scale does not have, and the second was not applied evenly. The items they affected were re-scored with rule 1. A later draft of note 1 brought the first case back as "part of what a control requires". That wording was removed too.

**Scores changed after the first pass.** There are 16 changes, 2 up and 14 down. The last two rows are listed only for traceability. All other items keep their first-pass score.

| Item | First pass | Final | Severity effect | Reason |
|---|---|---|---|---|
| 5.9 | 1 | 2 | Medium → Low | §2 level 2 wording: partial asset lists exist (spreadsheets, cloud tags) |
| 5.34 | 1 | 2 | High → Medium (legal driver) | §2 level 2 wording: a privacy notice exists but is out of date (2023) |
| 5.27 | 2 | 1 | Low → Medium | Outage post-mortems are operations, not learning from security incidents; rule 1 |
| 6.2 | 2 | 1 | Low → Medium | Contracts exist but omit security duties; not partial scope or out of date, so rule 1 |
| 6.4 | 2 | 1 | Low → Medium | Disciplinary procedure exists but does not cover security breaches; rule 1 |
| 5.10 | 2 | 1 | Low → Medium | Acceptable-use section covers all staff but has no handling rules; not partial scope; rule 1 |
| 5.31 | 2 | 1 | Low → Medium | Register covers regulatory and partner items but not IT or data-protection law; not partial scope; rule 1 |
| 6.5 | 2 | 1 | Low → Medium | Contract clause survives exit, but leavers are not reminded and role changes are not covered; rule 1 |
| 7.1 | 2 | 1 | Low → Medium | Consistent badge and lock practice with nothing written down is not partial scope; rule 1 |
| 7.3 | 2 | 1 | Low → Medium | Same reasoning as 7.1 |
| 7.8 | 2 | 1 | Low → Medium | Equipment is sited in a locked room, but there is no cooling monitoring and failed disks are kept there; not partial scope; rule 1 |
| 7.12 | 1 | 0 | Medium → High | Not evidenced (§1) |
| 8.15 | 2 | 1 | Medium → High (legal driver) | Note 3: provider and OS default retention, nothing Acme set |
| 8.17 | 2 | 1 | Medium → High (legal driver) | Note 3: default time sources |
| Clause 4.2 | 2 | 1 | Low → Medium | Same register as 5.31; rule 1 |
| Clause 6.1.2 | 1 | 0 | Medium → High | No method exists; the six unscored entries are not a process; rule 1 |
| Clause 8.2 | 0 | 0 | — | Unchanged (listed because it was checked against 6.1.2) |
| 5.21, 5.26 | 1 | 1 | — | Raised in the draft, returned to the first-pass score in review |

### Interpretation notes for §5 (2026-11-29, Phase 4)

Written after the first risk-scoring pass, then applied to every risk.

1. **Compliance-gap risks score likelihood 3.** For a risk with no attacker, the event is the gap being found and acted on through a complaint, audit, inquiry or incident. That scores 3 whether or not the law is in force yet. Likelihood 4 stays as §5.1 defines it: a weakness an external attacker can reach with common tools.
2. **Personal-data impact uses only the numbers the profile states**, for example about 1.3 million Rewards accounts (P-006) and about 85,000 borrowers (P-005). "Affected" Data Principals means people whose data would be breached and people whose data is processed unlawfully. Where no number is stated, another dimension sets the impact.
3. **Likelihood 5 is reserved** for weaknesses shown to be exploitable, as by the penetration test (§5.5).
4. **Residual scores must follow from the plan.** Residual impact is lowered only when the plan limits how many people or how much data one event can expose. Otherwise only likelihood comes down.
5. **Residual acceptance.** The build works out who must accept each residual risk from §5.4: the risk owner for Low; the owner and the CTO for Medium (the CEO when the CTO owns the risk); the CEO, with a report to the board, for High or Critical. Acme has no risk acceptance process yet (P-020, P-021), so no residual risk is recorded as accepted. The register shows what acceptance each one still needs.

The first pass used likelihood 4 for three compliance-gap risks (R-06, R-07, R-15) and likelihood 2 for one (R-12). All four were rescored to 3 under note 1. Two risks were rescored for impact under note 2: R-11 from 4 to 5, and R-18 from 3 to 5, because R-18's legacy access path reaches the CRM. Residuals were rescored under note 4: R-06, R-13 and R-23 went from likelihood 1 to 2, and R-08 kept impact 5. Four residual impacts stay below inherent under note 4, because the plan limits what one event can expose or lose: R-01 (stored cards deleted), R-21 and R-25 (encryption), and R-05 (its plan sets daily backups with quarterly restore tests, a one-day data-loss limit and recovery under 24 hours). R-26 (Acme Pay application compromise) was added because review found the core product had no application-security risk.
