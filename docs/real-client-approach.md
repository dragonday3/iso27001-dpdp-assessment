# How I would run this at a real client

> Fictional organisation. Portfolio exercise. Not a certification audit.
> I do not hold an ISO/IEC 27001 auditor or implementer certification. This note describes how I would approach the same work with a real company, and where this desk exercise falls short of it.

## What this exercise is, and is not

Acme Corp's "evidence" is a profile I wrote and committed before scoring anything. Each profile fact stands in for something a real assessor would have to establish. The method was fixed before the scoring and the traceability is real, but the facts themselves were never tested. At a real client, most of the time goes into confirming facts, not into scoring them.

## Gathering evidence

1. **Plan and scope with the sponsor.** Agree the ISMS scope, sites, systems and suppliers in a short kickoff with the sponsor (here, the CEO). Get a document request list out early.
2. **Interviews.** Talk to the owners of each area: CTO, IT Head, Head of Compliance, engineering leads for each environment, HR, support, finance and procurement. Ask people to describe what they actually do, then ask to see it. Interviews explain how things work. They are not evidence on their own.
3. **Document review.** Policies, procedures, risk register, asset lists, contracts and DPAs, previous audit reports (such as the NBFC's 2026 observations), incident and change records. Check versions, approval and review dates, not just whether a document exists.
4. **Sampling.** Test controls against records, choosing the samples myself:
   - **Leavers:** pick a sample from the HR leaver list and check every account each person had, including VPN, legacy and SaaS accounts.
   - **Joiners:** check screening records, including contractors.
   - **Access reviews and privileged access:** sample a quarter's records.
   - **Changes:** sample from both the platform pipeline and the legacy environment.
   - **Backups:** ask to watch a restore.
   - **Logs:** check the retention settings on a sample of systems against the 180 days in India that CERT-In requires.
5. **Observation and walkthroughs.** Walk the office and the network room. Watch a deployment, an on-call handover and how a support agent handles a data request.
6. **Technical checks, with written authorisation.** Read-only configuration exports (cloud IAM, MFA enforcement, logging, encryption settings), plus the results of an authorised penetration test or vulnerability scan where one exists.

Each finding cites the evidence it rests on, as this repository does with profile fact IDs (and will with pentest finding IDs once they are added), and is confirmed with the owner before the report is issued.

## Stage 1 and Stage 2 audits

These are the two stages of the initial certification audit, run by an accredited certification body. They come after the company has built its ISMS, not at the gap-assessment stage.

- **Stage 1** is a documentation and readiness review. Does the ISMS exist on paper and fit the company? That covers scope, context, risk method and assessment, Statement of Applicability, policies, objectives, internal audit and management review. It ends in a conclusion on whether the company is ready for Stage 2. Acme today would not be found ready: there is no approved scope, risk method, SoA, internal audit or management review.
- **Stage 2** tests whether the ISMS operates and is effective, through interviews, sampling and observation across the scope over a period of time. Records of the ISMS running for a few months are needed first.
- After certification, surveillance audits follow each year and recertification every three years.

A gap assessment like this one prepares a company for Stage 1. The 90-day roadmap aims at the Stage 1 prerequisites: scope, risk method, SoA, policies, an internal audit plan and a first management review.

## What a desk review cannot judge

- Whether people follow the documented process. Only sampling and observation show that.
- Whether technical controls work as configured. Configuration, logs and testing show that, not interviews.
- The real state of the legacy environment, which is why the companion penetration test exists.
- Legal conclusions. Points such as whether the RBI card-storage ban reaches Acme Rewards, and Acme's DPDP role for BNPL and payer data, need counsel.
- Culture, workload and capacity, which shape whether the roadmap is achievable.
