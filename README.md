# ISO/IEC 27001:2022 + DPDP Act 2023 Gap Assessment — Acme Corp (fictional)

> **Fictional organisation. Portfolio exercise. Not a certification audit.**
> "Acme Corp" does not exist. This repository is a self-directed governance, risk and compliance (GRC) exercise. It is not an accredited ISO/IEC 27001 audit, it was not performed by a certified auditor, and it is not legal advice on the Digital Personal Data Protection Act, 2023.

## What this is

A gap assessment of a fictional Indian fintech SaaS company (merchant payments and BNPL, about 200 staff) against:

- **ISO/IEC 27001:2022**: clauses 4–10 and all 93 Annex A controls, with a Statement of Applicability.
- **Digital Personal Data Protection Act, 2023** and the DPDP Rules, with obligations mapped to Acme's gaps and controls. Each obligation is cited by section or rule against official sources, and anything not confirmed is marked as unverified.

It will also include a risk register with a treatment plan, short policies, a vendor-risk questionnaire, a 30/60/90-day roadmap and a board-level executive summary. The assessment, risk register, DPDP mapping and roadmap will be generated from data files in this repo into a PDF report and an Excel workbook.

The assessed "current state" of every control will trace back either to a fact in the Acme profile or to a finding from the companion penetration test. The profile is committed before any assessment, and CI will check that every reference resolves.

ISO/IEC 27001 is copyrighted. This repo uses control numbers and its own short titles and wording only. It does not reproduce text from the standard.

## Status

Work in progress. Planned contents, in build order:

1. Acme profile and ISMS scope
2. Data model, validator, CI and build pipeline
3. Gap assessment (clauses 4–10, 93 Annex A controls) and Statement of Applicability
4. Risk register and treatment plan
5. DPDP Act and Rules obligation mapping
6. Policies, vendor-risk questionnaire, remediation roadmap
7. Executive summary, report and workbook release

## The Acme Corp series

The same fictional company appears across several portfolio projects: attacked, detected, and here, assessed for governance.

- **Penetration test** of Acme's lab environment: vapt-lab-engagement (link added once public)
- **Detection engineering** for the same attack chain: purple-detection-lab (link added once public)
- Tools planned for the pentest (in progress): [fuzzowl](https://github.com/dragonday3/fuzzowl) (API DAST) and [VulnSight](https://github.com/dragonday3/vulnsight) (vulnerability management)

## License

Code: MIT (see `LICENSE`). Written content and data: CC BY 4.0 (see `LICENSE-CONTENT`).
