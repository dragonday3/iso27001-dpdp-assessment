# DPDP basics (Act, Rules, commencement, Board, SDF, section/rule map)
Run: phase1-legal-context | Date: 2026-11-29 | Mode: track | Confidence: high (text/citations), medium (Board staffing status)

## Objective
Basic verified DPDP facts for the Acme Corp (fictional Indian fintech SaaS) profile and ISMS scope. Not an obligation-by-obligation mapping.
Retrieval date for every source below: 2026-11-29. Tool: firecrawl (search/scrape) plus direct download of official PDFs, read with pdftotext. Section and rule numbers below were read in the official PDFs unless marked otherwise.

## Findings

### 1. The Act
- Title: The Digital Personal Data Protection Act, 2023 (No. 22 of 2023). Assent of the President: 11 August 2023 (the gazette says it "received the assent of the President on the 11th August, 2023"). Published in The Gazette of India, Extraordinary, Part II, Section 1, No. 25, New Delhi, Friday, 11 August 2023, Ministry of Law and Justice (Legislative Department). Gazette file id 248045.
  - Sources (official): [eGazette PDF](https://egazette.gov.in/WriteReadData/2023/248045.pdf) (surfaced by search; the text I read is the identical MeitY-hosted copy) and [MeitY copy](https://www.meity.gov.in/static/uploads/2024/06/2bf1f0e9f04e6fb4f8fef35e82c42aa5.pdf), 2023. Evidence: the document itself.
- Act s.1(2): commences on dates the Central Government appoints by notification; different dates may be set for different provisions.
- indiacode.nic.in was not opened (search only returned listing pages). Not needed, since the Gazette text was read.

### 2. The DPDP Rules
- Title: Digital Personal Data Protection Rules, 2025. Notification **G.S.R. 846(E)**, MeitY, dated **13 November 2025**, Gazette of India Extraordinary, Part II Sec 3(i), No. 760 (file CG-DL-E-14112025-267650; digital-signature stamp 14 Nov 2025). Made under s.40(1) and (2) of the Act. Draft was G.S.R. 02(E), 3 January 2025.
  - [eGazette PDF](https://egazette.gov.in/WriteReadData/2025/267650.pdf) and [MeitY copy](https://www.meity.gov.in/static/uploads/2025/11/53450e6e5dc0bfa85ebd78686cadad39.pdf), 2025. English part read.
- DATE DISCREPANCY (flag): the notification text says 13 Nov 2025; the PIB explainer says "notified ... on 14 November 2025" ([PIB, 17 Nov 2025](https://static.pib.gov.in/WriteReadData/specificdocs/documents/2025/nov/doc20251117695301.pdf)). The Gazette is the authority, so use 13 Nov 2025. The 14 Nov stamp is the upload/signature time.
- Corrigendum: G.S.R. 892(E), dated 10 Dec 2025 (Gazette No. 806, 11 Dec 2025) corrects typos and line references in G.S.R. 846(E) (for example "(18 or 2013)" to "(18 of 2013)"; "(a) to (f)" to "(a) to (g)" on p.38). Source: [eGazette 268455](https://egazette.gov.in/WriteReadData/2025/268455.pdf). I did not map the p.38 correction to a specific Schedule entry.
- Related official instrument: S.O. 5458(E), "Digital Personal Data Protection (Removal of Difficulties) Order, 2026", dated 5 Oct 2026, under s.43(1) of the Act. It changes only Act text: s.9(1) "child or a person with disability" becomes "child or of a person with disability"; s.10(2)(c)(ii) "audit" becomes "data audit". Effective on publication. Source: [eGazette 276885](https://egazette.gov.in/WriteReadData/2026/276885.pdf) (also [MeitY copy](https://www.meity.gov.in/static/uploads/2026/10/daf495a7b5798a3dfa72a944b51fc176.pdf)). Textual only; no substantive change.

### 3. Commencement (phases)
Act commencement: **G.S.R. 843(E)**, 13 Nov 2025, under s.1(2) ([eGazette 267647](https://egazette.gov.in/WriteReadData/2025/267647.pdf)). Rules commencement: Rule 1(2) to (4) of G.S.R. 846(E).

| Phase | Date | Act provisions | Rules | In effect on 2026-11-29? |
|---|---|---|---|---|
| 1 | 13 Nov 2025 (date of publication) | s.1(2), s.2, ss.18 to 26 (Board), ss.35, 38, 39, 40, 41, 42, 43, and s.44(1) and (3) | Rules 1, 2, 17 to 21 | Yes |
| 2 | "one year from the date of publication", so 13 Nov 2026 (PIB confirms 13 Nov 2026) | s.6(9) (consent manager registration), s.27(1)(d) | Rule 4 (consent managers) | Yes |
| 3 | "eighteen months from the date of publication", so 13 May 2027 (PIB 14 Nov 2026 confirms 13 May 2027) | ss.3 to 5, s.6(1) to (8) and (10), ss.7 to 10, ss.11 to 17, s.27 except (1)(d), ss.28 to 34, 36, 37, and s.44(2) (which omits IT Act s.43A) | Rules 3, 5 to 16, 22, 23 | **No. About 5.5 months away** |

- PIB confirmation of phases 2 and 3: [PIB PRID 2336151, 14 Nov 2026](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2336151). It says the consent manager registration framework "came into effect on 13 November 2026", MeitY Secretary launched portal dpbi.gov.in, and "Other key provisions concerning the rights of Data Principals, the obligations of Data Fiduciaries, and the Board's inquiry and penalty processes are scheduled to come into effect on 13 May 2027." Read in full.
- Compression of the 18 months to 12 was reported by trade press (Legal500 citing Financial Express and Moneycontrol; snippet only, unofficial). The 14 Nov 2026 PIB release still says 13 May 2027, and I found no amending commencement notification. Treat as not adopted, but verify before sign-off.
- Practical effect for Acme: s.8(5) security safeguards, s.8(6) breach intimation, Rules 3, 6, 7, 8, 13 to 15 and the penalty regime (s.33) are not yet enforceable. The Board exists, but inquiry and penalty powers (ss.27 to 34) start 13 May 2027.
- Open point: the Third Schedule periods run to "the commencement of the Digital Personal Data Protection Rules, 2025, whichever is latest". Because commencement is staggered, which date counts is unclear. No official guidance found.

### 4. Data Protection Board of India
- Established: **G.S.R. 844(E)**, 13 Nov 2025, under s.18(1) and (3), with effect from publication; head office in the National Capital Region. [eGazette 267648](https://egazette.gov.in/WriteReadData/2025/267648.pdf). Read in full.
- Size: **G.S.R. 845(E)**, 13 Nov 2025, under s.19(1): the Board "shall consist of four members". [eGazette 267649](https://egazette.gov.in/WriteReadData/2025/267649.pdf). Read in full.
- Staffing: MeitY circular F. No. 2(1)/2026-Pers.I dated 6 May 2026 invites applications for Chairperson (1 post) and Member (4 posts) ([MeitY PDF](https://www.meity.gov.in/static/uploads/2026/05/cd481c027470b420b4cb85fb40a91c53.pdf)). Inconsistency: G.S.R. 845(E) says four members; the circular says 1 Chairperson plus 4 Members. Whether "four members" includes the Chair is not stated, and I did not resolve it.
- Appointments: no official source found showing a Chairperson or Members appointed. Press (Hindustan Times; TechTimes, mid-Nov 2026; snippets only) reports none appointed as of 14 Nov 2026, citing an anonymous ministry official. Medium confidence, secondary only, unverified after 14 Nov.
- Official portal: https://dpbi.gov.in (named by PIB). A direct scrape returned 403, so its content was not read.

### 5. Significant Data Fiduciary (SDF)
- Empowering section: **Act s.10(1)**. The Central Government may notify any Data Fiduciary or class as SDF "on the basis of an assessment of such relevant factors as it may determine, including": (a) volume and sensitivity of personal data processed; (b) risk to rights of Data Principal; (c) potential impact on sovereignty and integrity of India; (d) risk to electoral democracy; (e) security of the State; (f) public order. Read in the Act.
- Rules: Seventh Schedule item 3 names an MeitY officer to carry out the assessment for notifying SDFs (Rule 23(1)).
- Notified SDFs: **none found on official sources as of 2026-11-29** (searched MeitY, PIB, eGazette via firecrawl; no notification surfaced). Absence of search hits is not proof, so check the MeitY and eGazette listings directly before the final report. SDF obligations (s.10(2), Rule 13) start 13 May 2027 anyway.
- Fintech angle: the Act names no sector or threshold. Whether Acme could be assessed an SDF is a government determination on the s.10(1) factors.

### 6. Section and Rule map (read in the official text)
Act sections:

| Topic | Section | Short note |
|---|---|---|
| Grounds for processing | s.4 | consent or "certain legitimate uses", for a lawful purpose |
| Notice | s.5 | notice accompanies or precedes each consent request; s.5(2) legacy-consent notice "as soon as reasonably practicable"; s.5(3) English or Eighth Schedule language |
| Consent | s.6(1) to (6), (10) | free, specific, informed, unconditional, unambiguous; withdrawal as easy as giving; the fiduciary bears the burden of proving notice and consent (s.6(10)) |
| Consent managers | s.6(7) to (9) | s.6(9) registration with Board (commenced 13 Nov 2026) |
| Legitimate uses | s.7 | clauses (a) to (i): voluntarily provided data, State functions, legal duty to disclose, court orders, medical emergency, disasters, employment |
| General obligations of Data Fiduciary | s.8 | 8(1) responsible even for processors; 8(2) valid contract with processor; 8(3) accuracy; 8(4) technical and organisational measures; **8(5) reasonable security safeguards**; **8(6) breach intimation to Board and each affected Data Principal**; 8(7) to (8) erasure and retention; 8(9) publish contact of DPO or other person; 8(10) grievance redress mechanism |
| Children / persons with disability under guardian | s.9 | 9(1) verifiable parent/guardian consent; 9(2) no processing detrimental to well-being; 9(3) no tracking, behavioural monitoring or targeted advertising to children (9(2) and 9(3) summarised from my read of the text; Rule 12 confirms ss.9(1) and (3) are the exemptable ones) |
| SDF obligations | s.10 | 10(1) notification power; 10(2) India-based DPO, independent data auditor, periodic DPIA and data audit |
| Right to access information | s.11 | summary of data, processing, recipients |
| Right to correction and erasure | s.12 | correction, completion, updating, erasure |
| Right of grievance redressal | s.13 | |
| Right to nominate | s.14 | death or incapacity |
| Duties of Data Principal | s.15 | |
| Cross-border transfer | s.16 | government may restrict transfer to notified countries; s.16(2) preserves stricter laws |
| Exemptions | s.17 | |
| Board | ss.18 to 26 | |
| Penalties | s.33 | Board penalises after inquiry; factors in s.33(2) |
| Penalty Schedule | The Schedule | (1) s.8(5) security safeguards: up to INR 250 crore; (2) s.8(6) breach notice: up to 200 crore; (3) s.9 children: up to 200 crore; (4) s.10 SDF: up to 150 crore; (5) s.15 duties of Data Principal: up to INR 10,000; (6) breach of voluntary undertaking (s.32): up to amount applicable to the original breach; (7) any other provision: up to 50 crore |
| Omission of IT Act s.43A | s.44(2)(a) | commences 13 May 2027 (phase 3) |

Rules (G.S.R. 846(E)):

| Topic | Rule | Notes |
|---|---|---|
| Notice | Rule 3 | itemised data, specified purposes, links to withdraw consent, exercise rights, complain to Board |
| Consent manager registration and obligations | Rule 4 plus First Schedule | Part A conditions incl. net worth of at least INR 2 crore; Part B obligations. In force since 13 Nov 2026 |
| Security safeguards | Rule 6 | encryption/obfuscation/masking/tokens; access control; logs, monitoring, review; backups for continuity; **retain logs and personal data for one year** for detection and investigation; processor contract; technical and organisational measures |
| Breach intimation | Rule 7 | each affected Data Principal "without delay"; Board "without delay", then detailed report **within 72 hours** (longer period on written request) |
| Retention / erasure | Rule 8, Third Schedule, Seventh Schedule | 8(1) plus Third Schedule: 3-year inactivity erasure applies only to three classes (e-commerce entity with at least 2 crore registered users in India; online gaming intermediary with at least 50 lakh; social media intermediary with at least 2 crore). **A fintech is not a Third Schedule class as written.** 8(2): 48-hour pre-erasure notice. 8(3): minimum one-year retention of personal data, traffic data and logs for Seventh Schedule purposes, then erase unless another law requires otherwise |
| Contact of DPO / answerable person | Rule 9 | publish on website or app |
| Children's verifiable consent | Rule 10 (Rule 11 persons with disability; Rule 12 and Fourth Schedule exemptions) | |
| SDF obligations | Rule 13 | yearly DPIA and audit with report to Board; due diligence on algorithmic software; 13(4) data-localisation of data the Government specifies on committee recommendation |
| Data Principal rights and grievance | Rule 14 | publish request means; grievance response within a period "not exceeding ninety days"; nomination |
| Cross-border transfer | Rule 15 | allowed subject to requirements the Central Government specifies by general or special order for making data available to a foreign State or entities under its control. No such order found |
| Appeal | Rule 22 | to the Appellate Tribunal (digital filing) |
| Calling for information | Rule 23 and Seventh Schedule | |

## What is NOT known / contradictions
- Board Chair and Members appointed? No official source found; press says no as of 14 Nov 2026. Re-check.
- "Four members" (G.S.R. 845(E)) vs "Chairperson plus 4 Members" (MeitY circular, 6 May 2026): unresolved.
- Rules notification date 13 vs 14 Nov 2025 (Gazette vs PIB): use 13 Nov.
- Possible shortening of the 18-month phase to 12 months: trade-press proposal only; PIB of 14 Nov 2026 contradicts it. No amending notification found.
- No SDF notification, Rule 15 cross-border order or Rule 13(4) localisation specification found. Absence in search is weak evidence.
- Corrigendum G.S.R. 892(E) p.38 "(a) to (f)" to "(a) to (g)": which Schedule it fixes was not mapped.
- Interaction with RBI/SEBI sectoral rules (localisation, incident reporting) not researched. Act s.16(2) and s.17 preserve stricter or other laws, so this matters for a fintech.
- indiacode.nic.in and dpbi.gov.in not read (listing only / 403).

## Sources
Official:
- DPDP Act 2023: https://egazette.gov.in/WriteReadData/2023/248045.pdf ; https://www.meity.gov.in/static/uploads/2024/06/2bf1f0e9f04e6fb4f8fef35e82c42aa5.pdf
- G.S.R. 843(E) commencement: https://egazette.gov.in/WriteReadData/2025/267647.pdf
- G.S.R. 844(E) Board establishment: https://egazette.gov.in/WriteReadData/2025/267648.pdf
- G.S.R. 845(E) Board size: https://egazette.gov.in/WriteReadData/2025/267649.pdf
- G.S.R. 846(E) DPDP Rules 2025: https://egazette.gov.in/WriteReadData/2025/267650.pdf ; https://www.meity.gov.in/static/uploads/2025/11/53450e6e5dc0bfa85ebd78686cadad39.pdf
- G.S.R. 892(E) corrigendum: https://egazette.gov.in/WriteReadData/2025/268455.pdf
- S.O. 5458(E) Removal of Difficulties Order, 5 Oct 2026: https://egazette.gov.in/WriteReadData/2026/276885.pdf
- PIB, "DPDP Rules, 2025 Notified", 17 Nov 2025: https://static.pib.gov.in/WriteReadData/specificdocs/documents/2025/nov/doc20251117695301.pdf
- PIB, "Consent Manager Registration Framework Comes into Effect", 14 Nov 2026: https://www.pib.gov.in/PressReleasePage.aspx?PRID=2336151
- MeitY circular F. No. 2(1)/2026-Pers.I, 6 May 2026: https://www.meity.gov.in/static/uploads/2026/05/cd481c027470b420b4cb85fb40a91c53.pdf
Secondary, snippet only, used only to flag: Legal500 (12-month proposal); Hindustan Times and TechTimes (Board unstaffed as of 14 Nov 2026).

## Summary table
| Fact | Value | Citation | Confidence |
|---|---|---|---|
| Act | Digital Personal Data Protection Act, 2023, No. 22 of 2023 | Gazette Extraordinary Pt II Sec 1 No. 25, 11 Aug 2023 | High |
| Assent | 11 Aug 2023 | Act gazette header | High |
| Rules | DPDP Rules, 2025, G.S.R. 846(E), 13 Nov 2025 | eGazette 267650 | High (PIB says 14 Nov; Gazette says 13) |
| Act commencement notification | G.S.R. 843(E), 13 Nov 2025 | eGazette 267647 | High |
| Phase 1 (13 Nov 2025), in effect | Act s.1(2), 2, 18-26, 35, 38-43, 44(1),(3); Rules 1, 2, 17-21 | G.S.R. 843(E); Rule 1(2) | High |
| Phase 2 (13 Nov 2026), in effect | Act s.6(9), s.27(1)(d); Rule 4 | G.S.R. 843(E); Rule 1(3); PIB 14 Nov 2026 | High |
| Phase 3 (13 May 2027), NOT in effect | Act ss.3-5, 6(1)-(8),(10), 7-17, 27 (rest), 28-34, 36, 37, 44(2); Rules 3, 5-16, 22, 23 | G.S.R. 843(E); Rule 1(4); PIB 14 Nov 2026 | High on text; medium on no later change |
| Board established | G.S.R. 844(E), 13 Nov 2025; size G.S.R. 845(E) "four members" | eGazette 267648, 267649 | High |
| Board members appointed | Not found officially; press says none as of 14 Nov 2026 | MeitY circular 6 May 2026; HT/TechTimes | Medium-low |
| SDF power | Act s.10(1), factors (a) to (f) | Act | High |
| SDFs notified | None found on official sources as of 2026-11-29 | search of MeitY/PIB/eGazette | Medium |
| Notice / consent / consent managers / legitimate uses | ss.5 / 6 / 6(7)-(9) / 7 | Act | High |
| Security safeguards / breach intimation (Act) | s.8(5) / s.8(6) | Act | High |
| Children / SDF / rights / cross-border / penalties | s.9 / s.10 / ss.11-14 / s.16 / s.33 + Schedule | Act | High |
| Rules: notice / CM / security / breach / retention / child consent / SDF / cross-border | 3 / 4 / 6 / 7 / 8 (+Third, Seventh Sch.) / 10 (11, 12) / 13 / 15 | G.S.R. 846(E) | High |
| Third Schedule classes | e-commerce (2 crore users), online gaming (50 lakh), social media (2 crore); not fintech | Rules, Third Schedule | High |
| Breach reporting | Data Principal: without delay; Board: without delay plus 72 hours detailed | Rule 7 | High |
| Log retention | 1 year (Rule 6(1)(e); Rule 8(3)) | Rules | High |
| Removal of Difficulties Order | S.O. 5458(E), 5 Oct 2026; textual edits to s.9(1), s.10(2)(c)(ii) | eGazette 276885 | High |

## What this means for Acme Corp
Acme is likely a Data Fiduciary (and a Data Processor for its customers, role to be confirmed). The main substantive duties (ss.5 to 10, Rules 3, 6, 7, 8, 13) bite from 13 May 2027, so the gap assessment is a readiness assessment against a date still ahead. ISO 27001 work maps to Rule 6 (safeguards, one-year logs) and Rule 7 (72-hour Board report). Third Schedule retention does not apply to a fintech as drafted. SDF status is unassessed.
