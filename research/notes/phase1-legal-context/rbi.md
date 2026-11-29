# RBI instruments applicable to a non-bank online PA + BNPL LSP (context only)
Run: phase1-legal-context | Date: 2026-11-29 | Mode: track | Confidence: high (items 1-4 read directly on rbi.org.in; gaps flagged)

## Objective
Verify the CURRENT RBI instruments for a fictional Indian fintech SaaS ("Acme Corp"): online payment acceptance (likely a PA-Online) and BNPL via a regulated NBFC (Acme = Lending Service Provider). RBI is context only (ISMS cl. 4.2). All facts below were read on rbi.org.in via Firecrawl scrape on 2026-11-29. Not legal advice.

## Headline
Three of the four things the brief assumed have moved. (a) The 17 Mar 2020 PA Guidelines are REPEALED, replaced by the PA Master Direction of 15 Sep 2025 (page "Updated as on November 11, 2026"). (b) The Sep 2022 Digital Lending Guidelines are REPEALED, replaced by the Digital Lending Directions, 2025 (8 May 2025). (c) The July 2024 cyber MD for non-bank PSOs was REISSUED/consolidated on 5 Nov 2026 as a new Master Directions (RBI/DPSS/2026-27/475), which applies to PAs as "Large" PSOs. The 6 Apr 2018 storage circular is still in force (cited as live by the Nov 2026 PA MD).

## Findings

### 1. Payment Aggregators
**Current:** Reserve Bank of India (Regulation of Payment Aggregators) Directions, 2025 ("Master Direction on Regulation of Payment Aggregator (PA)")
- Ref RBI/DPSS/2025-26/141; CO.DPSS.POLC.No.S-633/02-14-008/2025-26; dated 15 Sep 2025; page shows "Updated as on November 11, 2026" and "Last Updated On: Nov 12, 2026". Effective immediately unless a provision says otherwise.
- URL: https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=12896 (PDF: https://rbidocs.rbi.org.in/rdocs/notification/PDFs/141MD7D7F25DEBF1F48449E20D685E4B014E5.PDF). Retrieved 2026-11-29.
- Status: IN FORCE. Its Annexure 3 and Chapter VI repeal: DPSS.CO.PD.No.1810/02.14.008/2019-20 (17 Mar 2020, "Guidelines on Regulation of Payment Aggregators and Payment Gateways"); CO.DPSS.POLC.No.S33/02-14-008/2020-2021 (31 Mar 2021 clarification); CO.DPSS.POLC.No.S-786/02-14-008/2023-24 (31 Oct 2023, PA-Cross Border). Prior authorisations are deemed granted under the MD (para 22). The page links "Previous Versions"; I did not open it, so the content of the 11 Nov 2026 amendment is NOT known.
- Relevant points:
  - Authorisation: non-bank PA must be authorised by RBI (via PRAVAAH portal) and be an Indian-incorporated company; categories PA-P, PA-CB, PA-O (Acme would be PA-O). Net worth Rs 15 crore at application, Rs 25 crore by end of 3rd financial year after authorisation (para 6). Payment Gateway (technology-only, no handling of funds) is outside scope but encouraged to adopt Annexure 1 (para 10g).
  - Security (para 9): Board-approved Information Security Policy; adherence to Annexure 1 baseline technology recommendations (mandatory for PAs); PA must ensure merchant infrastructure complies with PCI-DSS / PCI-SSF as applicable; annual system audit incl. cyber security audit by CERT-In empanelled auditors to the RBI regional DPSS office; PA "shall also be guided by" the Nov 2026 cyber MD (item 4).
  - Annexure 1 includes: PCI-DSS/PCI-SSF and current encryption; security incident and cardholder-data breach reporting to RBI, monthly cyber incident reports; security assessment at merchant onboarding; quarterly internal + annual external audits, bi-annual VAPT, PCI AOC/ROC; Board IT governance and cyber crisis management plan; least-privilege access; vendor SLAs allowing regulatory access; forensic readiness/log collection; "data sovereignty" (avoid infrastructure belonging to external jurisdictions); outsourcing agreements with right-to-audit; payment apps per PCI-SSF.
  - Card data: Annexure 1 para 2.1 says customer card credentials shall not be stored within the database or server accessed by the merchant. NOTE: this is worded about the merchant-accessible environment, not an absolute ban on PA storage; separately the cyber MD says a PSO storing card data must hold PCI-DSS certification. Para 2.2: no ATM PIN as a factor for card-not-present. Para 2.3: payment-data storage instructions (item 3) apply.
  - Merchant KYC (Chapter IV, paras 13-15): CDD per the RBI KYC Master Direction; retrieve CKYCR record with merchant consent; background/antecedent checks; alternative simplified process (PAN verification, contact point verification, OVD) only if annual turnover <= Rs 40 lakh (or export turnover <= Rs 5 lakh); ongoing transaction monitoring; non-bank PA must register with FIU-IND; legacy merchants onboarded to 31 Dec 2025 must comply within one year of the MD (about 15 Sep 2026 on the text, now passed; I did not verify any extension); agents may only do digital KYC / assisted V-CIP.
  - Also: grievance officer and escalation matrix on website; privacy policy disclosed on site/app (para 8c); escrow account rules (Ch. V); PA cannot do marketplace business (para 10b).
- Confidence: high on text; medium on whether anything changed in the 11 Nov 2026 update.

**Superseded (history):** 17 Mar 2020 guidelines (DPSS.CO.PD.No.1810/02.14.008/2019-20) and 31 Mar 2021 clarification (CO.DPSS.POLC.No.S33/02-14-008/2020-2021): https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=11822&Mode=0 and ...Id=12050&Mode=0. Existence, ref numbers and dates taken from the MD's own Annexure 3; I did NOT open those two original documents.

### 2. Digital lending (Acme as LSP)
**Current:** Reserve Bank of India (Digital Lending) Directions, 2025
- Ref RBI/2025-26/36; DOR.STR.REC.19/21.07.001/2025-26; dated 8 May 2025. URL: https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=12848. Retrieved 2026-11-29.
- Status: IN FORCE; the "Last Updated On" field was blank in the scrape, so whether it has been amended since is UNVERIFIED. Effective immediately except para 6 (multi-lender arrangements) from 1 Nov 2025 and para 17 (DLA reporting) from 15 Jun 2025. Annex III repeals: RBI/2019-20/258 DOR(NBFC)(PD) CC.No.112/03.10.001/2019-20 (24 Jun 2020); RBI/2022-23/111 DOR.CRE.REC.66/21.07.001/2022-23 (2 Sep 2022, "Guidelines on Digital Lending"); RBI/2023-24/41 DOR.CRE.REC.21/21.07.001/2023-24 (8 Jun 2023, DLG).
- Applicability: binds Regulated Entities (banks, NBFCs, etc.), NOT the LSP directly; the RE must flow obligations to the LSP by contract. LSP is defined as an RE's agent doing customer acquisition, underwriting/pricing support, servicing, monitoring or recovery. Footnote 1: an entity offering ONLY PA services is outside the Directions, but a PA that also acts as an LSP must comply. Para 16(ii) covers deferred-payment/short-term credit products on a merchant platform (the BNPL case): lender reports to CICs and the LSP follows outsourcing guidelines and these Directions.
- Relevant points for an LSP:
  - Consent (para 12): data collection need-based with prior explicit consent and audit trail; apps may not access files/media, contacts, call logs, telephony; one-time camera/mic/location only for onboarding/KYC; borrower can deny, restrict sharing, revoke consent, and require deletion; purpose disclosed at each stage; explicit consent before third-party sharing unless statutory/regulatory.
  - Storage (para 13): LSP must not store borrower personal information beyond basic minimal data (name, address, contact details) needed within the RE-LSP agreement; RE remains responsible for privacy/security; written data policy (types, retention, use limits, destruction, breach standards) disclosed on RE/LSP website and app; no biometric data unless statute allows; all data only on servers in India, and if processed abroad deleted from foreign servers and returned within 24 hours.
  - Privacy policy (para 14): RE and LSP publish a comprehensive privacy policy; third parties collecting data via the app disclosed. Para 15: RE ensures LSPs comply with RBI cybersecurity standards.
  - Grievance (para 11): RE and customer-facing LSP each designate a nodal grievance redressal officer, details on website, app and the KFS; ultimate responsibility stays with RE.
  - DLAs: RE reports all DLAs (own and LSP's) to RBI's CIMS portal (para 17). Funds: disbursal to borrower's bank account; repayment direct to RE account with no LSP pass-through/pool account (para 9). RE must do enhanced due diligence of the LSP incl. its data-privacy policies and storage systems (para 5).
- Confidence: high on text; medium on "no later amendment".

### 3. Storage of Payment System Data
- Title "Storage of Payment System Data"; RBI/2017-18/153; DPSS.CO.OD No.2785/06.08.005/2017-2018 (the brief's ref number is correct); dated 6 Apr 2018. URL: https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=11244&Mode=0. Retrieved 2026-11-29.
- FAQs: "Storage of Payment System Data", dated 26 Jun 2019 (cites the circular as DPSS.CO.OD.No 2785/06.08.005/2017-18). URL: https://rbi.org.in/Commonman/English/Scripts/FAQs.aspx?Id=2995. Retrieved 2026-11-29.
- Status: IN FORCE as far as the evidence shows. The circular's page carries no withdrawal flag; the PA MD (updated Nov 2026) para 9(c) tells PAs to comply with it "as amended from time to time", and Annexure 1 para 2.3 repeats it. I did not find an amendment; absence of evidence only.
- Relevant points:
  - Issued under s.10(2) r/w s.18 PSS Act 2007. All system providers must store the ENTIRE data of their payment systems in a system only in India, including full end-to-end transaction details; for the foreign leg, data may also be stored abroad. Original deadlines (6 months; compliance report by 15 Oct 2018; Board-approved System Audit Report by CERT-In empanelled auditors by 31 Dec 2018) are historic.
  - FAQ scope: applies to authorised PSOs, banks, and service providers/payment gateways/third-party vendors engaged by them; the PSO is responsible. Data in scope includes customer data (name, mobile, email, Aadhaar, PAN), payment-sensitive data (account details), credentials (OTP, PIN, passwords) and transaction data.
  - FAQ on foreign processing: not barred, but data must be deleted abroad and brought back to India no later than one business day or 24 hours from processing, whichever is earlier; settlement processing abroad must be near real time; chargeback handling can access the India copy. Cross-border transactions: a copy of the domestic component may also be stored abroad. Sharing with overseas regulators needs RBI approval. SAR from a CERT-In empanelled auditor should cover data storage, database maintenance, backup/restoration and data security.
- Interaction with DPDP Act s.16 (observation only): the RBI rule is a sectoral localisation mandate for payment data and operates independently of the DPDP framework. I did NOT read the DPDP Act in this track; s.16 wording (government may restrict transfers to notified countries; stricter existing laws prevail) is from general knowledge and must be confirmed in the DPDP track. Practical read: payment data may stay subject to the stricter RBI localisation even where DPDP allows transfer.
- Confidence: high.

### 4. Cyber-security instrument for non-bank PAs
**Current:** Master Directions on Cyber Resilience and Digital Payment Security Controls for non-bank Payment System Operators (2026 revision; short title "Reserve Bank of India (Cyber Resilience and Digital Payment Security Controls for non-bank PSOs) Master Directions, 2026")
- Ref RBI/DPSS/2026-27/475; CO.DPSS.CSD.No.S825/01-01-078/2026-2027; dated 5 Nov 2026. URL: https://rbi.org.in/scripts/NotificationUser.aspx?Id=13751&fn=9&Mode=0 (PDF: https://rbidocs.rbi.org.in/rdocs/notification/PDFs/475MDA65A2A40240B4510BB6301A33C9ECBFE.PDF). Retrieved 2026-11-29.
- Status: IN FORCE (issued about 3 weeks before retrieval). It consolidates the July 2024 MD plus the 31 Dec 2019 third-party ATM switch ASP cyber controls and the 10 Jan 2020 system-audit scope circular. Its repeal table lists six older circulars (2009-2011 system audit circulars, 31 Dec 2019, 10 Jan 2020) but does NOT list the July 2024 MD; the text calls itself the "revised" Master Directions. So the 2024 MD is treated as superseded by revision, but explicit repeal wording was NOT found. The 2024 page (id=12715) still loads with no withdrawal marker.
- Prior instrument: same title, 30 Jul 2024; RBI/DPSS/2024-25/123; CO.DPSS.OVRST.No.S447/06-26-002/2024-25. URL https://www.rbi.org.in/scripts/BS_ViewMasDirections.aspx?id=12715. Phased dates there: Large non-bank PSOs 1 Apr 2025; Medium 1 Apr 2026; Small 1 Apr 2028. PAs were classed Large (footnote 2).
- Applicability and timelines (2026 text): applies to all authorised non-bank PSOs; effective on the day of publication (5 Nov 2026) for Large and Medium PSOs; small PSOs from 1 Apr 2028. Footnote 1 lists Payment Aggregators among "large" non-bank PSOs. Para 5: PSO must ensure adherence by unregulated linked entities (payment gateways, third-party providers, vendors, ASPs) subject to mutual agreement, with a Board-approved policy. How RBI treats the position between the 2024 phase date (1 Apr 2025 for Large) and the 2026 text is NOT stated in what I read.
- Relevant points: Board-level oversight/sub-committee meeting at least quarterly; annual Board-approved IS policy; distinct Board-approved Cyber Crisis Management Plan; CISO-level accountability; KRIs/KPIs; cyber risk assessment before new products; asset inventory incl. data-flow diagrams; IAM (MFA for privileged accounts, least privilege); network security; secure SDLC and security testing; vendor risk; data security (PSO storing card data must be PCI-DSS certified); patch/change management; incident response with reporting to RBI within 6 hours of detection (and to CERT-In); BCP; API security; cloud policy incl. data localisation; employee awareness. System Audit Report annually within two months of financial-year close (1 June for April-March year) by a CERT-In empanelled auditor, CISA or DISA holder; observations closed within max 3 months.
- Confidence: high on text; medium on exact supersession mechanics of the 2024 MD.

## What is NOT known / contradictions
- Content of the 11 Nov 2026 update to the PA MD (not checked; "Previous Versions" page not opened).
- Whether the Digital Lending Directions 2025 or the 2018 storage circular have been amended; no evidence either way.
- Explicit repeal of the July 2024 cyber MD by the Nov 2026 MD not found; inferred only.
- Original 2020/2021 PA guideline documents not opened; their ref/date come from the 2025 MD text.
- Brief wording differs from the text on card data: Annexure 1 forbids storing card credentials in the merchant-accessible DB/server, not a flat ban on PA storage (PCI-DSS applies to PSOs that store).
- Whether Acme is a PA-O, a PG (no funds handling) or a PA's technology vendor is a fact question; instrument scope turns on it. LSP obligations reach Acme only via the NBFC contract.
- DPDP s.16 wording not verified here.

## Sources (all rbi.org.in, retrieved 2026-11-29, Firecrawl scrape)
- PA MD 2025: https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=12896
- Digital Lending Directions 2025: https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=12848
- Storage of Payment System Data circular: https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=11244&Mode=0
- Storage FAQs: https://rbi.org.in/Commonman/English/Scripts/FAQs.aspx?Id=2995
- Cyber Resilience MD (Nov 2026): https://rbi.org.in/scripts/NotificationUser.aspx?Id=13751&fn=9&Mode=0
- Cyber Resilience MD (Jul 2024): https://www.rbi.org.in/scripts/BS_ViewMasDirections.aspx?id=12715
- Referenced only (not opened): 2020 PA Guidelines https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=11822&Mode=0 ; 2021 clarification https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=12050&Mode=0 ; 2022 digital lending guidelines https://rbi.org.in/Scripts/NotificationUser.aspx?Id=12382&Mode=0

## Summary table
| Instrument | Ref | Date | Status | URL | Confidence |
|---|---|---|---|---|---|
| RBI (Regulation of Payment Aggregators) Directions, 2025 | RBI/DPSS/2025-26/141; CO.DPSS.POLC.No.S-633/02-14-008/2025-26 | 15 Sep 2025 (updated 11 Nov 2026) | In force; replaces 2020/2021/2023 PA circulars | https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=12896 | High (update content unknown) |
| Guidelines on Regulation of PAs and PGs | DPSS.CO.PD.No.1810/02.14.008/2019-20 | 17 Mar 2020 | Repealed by PA MD | https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=11822&Mode=0 | Medium (via MD Annex 3, not opened) |
| PA/PG clarification | CO.DPSS.POLC.No.S33/02-14-008/2020-2021 | 31 Mar 2021 | Repealed by PA MD | https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=12050&Mode=0 | Medium (same) |
| RBI (Digital Lending) Directions, 2025 | RBI/2025-26/36; DOR.STR.REC.19/21.07.001/2025-26 | 8 May 2025 | In force; repeals Sep 2022 guidelines | https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=12848 | High (later amendments unverified) |
| Guidelines on Digital Lending | RBI/2022-23/111; DOR.CRE.REC.66/21.07.001/2022-23 | 2 Sep 2022 | Repealed | https://rbi.org.in/Scripts/NotificationUser.aspx?Id=12382&Mode=0 | Medium (via Annex III) |
| Storage of Payment System Data | RBI/2017-18/153; DPSS.CO.OD No.2785/06.08.005/2017-2018 | 6 Apr 2018 | In force (cited live Nov 2026) | https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=11244&Mode=0 | High |
| FAQs on Storage of Payment System Data | n/a (FAQ) | 26 Jun 2019 | In force (no withdrawal seen) | https://rbi.org.in/Commonman/English/Scripts/FAQs.aspx?Id=2995 | High |
| Master Directions Cyber Resilience, non-bank PSOs (2026) | RBI/DPSS/2026-27/475; CO.DPSS.CSD.No.S825/01-01-078/2026-2027 | 5 Nov 2026 | In force; Large/Medium now, Small 1 Apr 2028 | https://rbi.org.in/scripts/NotificationUser.aspx?Id=13751&fn=9&Mode=0 | High |
| Master Directions Cyber Resilience, non-bank PSOs (2024) | RBI/DPSS/2024-25/123; CO.DPSS.OVRST.No.S447/06-26-002/2024-25 | 30 Jul 2024 | Revised/consolidated by Nov 2026 MD (explicit repeal not found) | https://www.rbi.org.in/scripts/BS_ViewMasDirections.aspx?id=12715 | Medium |

## What this means for Acme (fictional)
RBI is context only, but the ISMS 4.2 register should cite the 2025 PA MD, 2025 Digital Lending Directions, 2018 storage circular and Nov 2026 cyber MD, not the 2020 guidelines or Sep 2022 digital lending guidelines.
