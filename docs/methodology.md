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
