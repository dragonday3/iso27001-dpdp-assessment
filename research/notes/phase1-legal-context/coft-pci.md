# RBI card-on-file restriction (CoFT) and PCI DSS
Run: phase1-legal-context | Date: 2026-11-29 | Mode: track | Confidence: high (RBI), medium-high (PCI)

## Objective
Verified facts on (A) the RBI restriction on storing actual card data / CoF tokenisation and (B) PCI DSS, for a fictional fintech "Acme Corp" (technology provider to an RBI-authorised PA; separately runs "Acme Rewards", which saves cards outside the partner's tokenisation). Official sources only (rbi.org.in, pcisecuritystandards.org), fetched with Firecrawl on 2026-11-29. Search snippets were used only to locate pages; every fact below was read on the official page unless marked.

## Findings

### A1. Circulars (all read on rbi.org.in)
- Mar 17, 2020, DPSS.CO.PD.No.1810/02.14.008/2019-20, "Guidelines on Regulation of PAs and PGs". Para 10.4: PAs "shall not store the customer card credentials within their database or the server accessed by the merchant". [RBI](https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=11822&Mode=0). Updated Mar 31, 2021 (CO.DPSS.POLC.No.S33/02-14-008/2020-2021).
- Sep 7, 2021, RBI/2021-22/96, CO.DPSS.POLC.No.S-516/02-14-003/2021-22, "Tokenisation - Card Transactions: Permitting Card-on-File Tokenisation (CoFT) Services". Title is "Permitting", not "Extending the Scope" (the expected title was wrong). Para 4(a): from Jan 1, 2022 no entity in the card transaction / payment chain other than issuers and/or card networks shall store actual card data; previously stored data to be purged. Para 4(b): last four digits and issuer name may be stored for tracking/reconciliation. Para 4(c): ongoing compliance is the responsibility of the card networks. Issued under s.10(2) r/w s.18 PSS Act 2007. [RBI](https://rbi.org.in/Scripts/NotificationUser.aspx?Id=12159)
- Dec 23, 2021, RBI/2021-2022/142, CO.DPSS.POLC.No.S-1211/02-14-003/2021-22: deadline extended to Jun 30, 2022. Also says industry may devise "alternate mechanism(s)" for use cases incl. "reward / loyalty programme" that need CoF data. Recites that the Mar 2020 guideline had barred non-bank PAs and their merchants from storing card data from Jun 30, 2021, extended to Dec 31, 2021. [RBI](https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=12211)
- Jun 24, 2022, RBI/2022-23/77, CO.DPSS.POLC.No.S-567/02-14-003/2022-23: extended to Sep 30, 2022; notes the guest-checkout alternate had not been implemented. [RBI](https://rbi.org.in/scripts/FS_Notification.aspx?Id=12345&fn=9&Mode=0)
- Jul 28, 2022, RBI/2022-2023/95, CO.DPSS.POLC.No.S-760/02-14-003/2022-23: effective date fixed at Oct 1, 2022, "no change"; data to be purged before Oct 1, 2022. Interim for guest checkout: merchant or its PA may keep CoF data up to T+4 days or settlement date (earlier of), only for settlement, then purge; acquiring banks may keep data for other post-transaction activity until Jan 31, 2023. Para 4: "Appropriate penal action, including imposition of business restrictions" for non-compliance. [RBI](https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=12363&Mode=0)
- Dec 20, 2023, CO.DPSS.POLC.No.S-919/02-14-003/2023-24: CoFT through card-issuing banks (seen only in the 2026 consolidation's repeal table; not opened).

### A2. Scope in own words
- Who may store actual card data: only card issuers and card networks. Everyone else in the payment chain (merchants, PAs, PGs, acquirers, token requestors) may not; wording is "no entity in the card transaction / payment chain". The 2026 consolidated text adds "for card not present transactions" (see A3).
- What may be kept: last four digits of card number and issuer name, "in compliance with the applicable standards", for tracking/reconciliation.
- Alternative: tokens (CoFT), unique per card + token requestor + merchant, created with customer consent and AFA, with de-registration options (Sep 2021 Annex). Token service providers are card networks and, since Sep 2021, issuers. 2026 Directions: token requestors "shall not store PAN or any other card detail".
- How it reaches a merchant that is not RBI-regulated: RBI does not address merchants directly. Every circular is addressed to "All Payment System Providers and Payment System Participants" and issued under the PSS Act. Para 4(c) puts "complete and ongoing compliance" on card networks. The Dec 2021 circular and the 2020 PA guideline refer to "merchants on-boarded by" PAs. RBI text does not itself spell out a contractual chain to merchants. That it reaches merchants through card-network rules and acquirer/PA contracts is MY INFERENCE, not stated by RBI. Also, read literally, "entity in the payment chain" could include any marketplace that stores cards; this needs a legal reading.

### A3. Current status (as of 2026-11-29)
- Still in force, consolidated: "Reserve Bank of India (Digital Payments - Card-based transaction) Directions, 2026", RBI/DPSS/2026-27/477, CO.DPSS.POLC.No.S910/02-14-001/2026-2027, dated Nov 27, 2026, effective immediately on issuance, applicable to PSPs and participants (banks and non-banks). Consolidates 25 circulars. Chapter V para N "Restriction on storage of actual card data": (a) no entity other than issuers/networks stores actual card data "for card not present transactions"; past data purged; (b) last four digits + issuer name allowed; (c) networks responsible for compliance; (d) system participants "may devise alternate mechanism(s)" to CoF tokenisation for use cases incl. guest checkout, recurring e-mandates, EMI, chargebacks, disputes and "reward / loyalty programme". Para Q repeals circulars 1-25 (incl. Sep 2021, Dec 2021, Jun 2022, Jul 2022, Dec 2023). [RBI MD page](https://www.rbi.org.in/scripts/BS_ViewMasDirections.aspx?id=13760)
- The 2026 Directions are two days old (site shows "last updated Nov 28, 2026"). Para N(d) is permissive ("may devise alternate mechanism(s)") and does not itself authorise storing anything. The Jul 2022 T+4 guest-checkout interim does not appear in the 2026 text (searched the page for "T+4", "settlement date"; only a definition of guest checkout and N(d) matched). Whether that interim survives is unclear; flag for counsel.
- PA Master Direction, Sep 15, 2025 (page shows "Updated as on November 11, 2026"): its Annexure 3 repeals the Mar 2020, Mar 2021 and Oct 2023 PA circulars. Annexure 2.1 still says "customer card credentials shall not be stored within the database or the server accessed by the merchant". It requires PCI-DSS AOC/ROC reporting (1.5) and reviewing PCI-DSS status at merchant onboarding (1.18). [RBI](https://www.rbi.org.in/scripts/NotificationUser.aspx?Id=12896&fn=9&Mode=0)
- A cyber MD for non-bank PSOs dated Nov 5, 2026 is referenced by both Directions; not read here (see the rbi note).

### B4. PCI DSS version (pcisecuritystandards.org)
- Current: v4.0.1, published Jun 11, 2024 (limited revision, no new or deleted requirements; v4.0 published Mar 2022). [PCI SSC blog](https://blog.pcisecuritystandards.org/just-published-pci-dss-v4-0-1)
- v4.0 retired Dec 31, 2024; after that v4.0.1 is "the only active version". Same post: v4.0.1 does not change the 31 March 2025 effective date for the new (future-dated) requirements. That the date has since passed is arithmetic; I did not find a PCI SSC page confirming "now mandatory".
- v3.2.1 retirement (31 Mar 2024): not verified on an official page I read (third-party only). Low-medium.
- Newer version: PCI SSC homepage and PCI DSS page (fetched Nov 2026) still show v4.0.1 / "v4.x"; no v4.1 or v5 announcement seen. Third-party sites speculate about v5.0; unverified. This is absence of evidence, so medium.

### B5. Nature
- PCI SSC: whether an entity must comply or validate "is at the discretion of organizations that manage compliance programs, such as a payment brand, acquirer, or other entity". [PCI DSS page](https://www.pcisecuritystandards.org/standards/pci-dss/). Its data-storage fact sheet says compliance "is enforced by the major payment card brands". [Fact sheet](https://www.pcisecuritystandards.org/pdfs/pci_fs_data_storage.pdf) (undated, old; mentions PA-DSS, now retired). So: industry standard, contract-enforced, not law. In India RBI nonetheless imports it for PAs (A3).
- Applies to entities that store, process or transmit cardholder data or could impact the CDE: "merchants, processors, acquirers, issuers, and service providers".

### B6. Merchant storing PAN (own words)
A merchant that stores PAN needs a business reason and must make it unreadable with strong cryptography (Requirement 3, "protect stored cardholder data"); it must never keep sensitive authentication data (full magnetic stripe/chip data, the 3-4 digit card validation code) after authorisation. Storing none takes Requirement 3 out of scope. Source: PCI SSC fact sheet only (names Requirement 3). I did not read the v4.0.1 PDF, so sub-requirement numbers are not cited, and the fact sheet is old; verify against v4.0.1.

## What is NOT known / contradictions
- Expected Sep 2021 title "Extending the Scope..." is wrong: the card-on-file circular is "Permitting...". "Extending the Scope of Permitted Devices" is the separate Aug 25, 2021 circular (CO.DPSS.POLC.No.S-469/02-14-003/2021-22).
- Expected final date 1 Oct 2022 is right (Jul 2022 circular) after earlier deadlines Jan 1 2022, Jun 30 2022, Sep 30 2022.
- The Sep 2021 text has no "card not present" qualifier; the Nov 2026 consolidation adds it. Whether this narrows or clarifies is not stated.
- Whether Acme Rewards (a non-PA marketplace) is an "entity in the card transaction / payment chain" is a legal question; RBI does not define it. A Sep 2021 footnote treats an e-commerce marketplace as the "merchant" for CoFT.
- The loyalty/rewards references (Dec 2021 and 2026 para N(d)) only invite alternate mechanisms; neither permits storage by non-issuers.
- PSS Act penalty provisions not read; only the Jul 2022 "penal action" sentence.
- PCI v3.2.1 retirement and absence of a newer version not confirmed officially.

## What this means for Acme
Saving cards in Acme Rewards outside tokenisation looks like a direct conflict with the RBI restriction (storage by a non-issuer, non-network) and, for the PA partner, with PA MD Annexure 2.1 and its PCI review at onboarding. A gap finding is warranted; confirm the legal reading with counsel.

## Table
| fact | value | citation | confidence |
|---|---|---|---|
| CoFT circular | RBI/2021-22/96, CO.DPSS.POLC.No.S-516/02-14-003/2021-22, 7 Sep 2021, "Permitting CoFT Services" | rbi.org.in NotificationUser Id=12159 | high |
| Original storage ban date | 1 Jan 2022 (PA guideline had Jun 30 2021, then Dec 31 2021) | Id=12159; Id=12211 | high |
| Extensions | 23 Dec 2021 to 30 Jun 2022; 24 Jun 2022 to 30 Sep 2022 | Id=12211; Id=12345 | high |
| Final effective date | 1 Oct 2022 (RBI/2022-2023/95, 28 Jul 2022) | Id=12363 | high |
| Who may store | Only card issuers and card networks | Id=12159 para 4(a); MD 2026 para N(a) | high |
| Permitted retained data | Last 4 digits + issuer name, for tracking/reconciliation | Id=12159 para 4(b); MD 2026 N(b) | high |
| Guest checkout interim (2022) | Merchant/PA up to T+4 or settlement; acquirers to 31 Jan 2023; absent from 2026 text | Id=12363 para 3(b); MD page 13760 | high (historic), current status unclear |
| Legal basis / reach | PSS Act 2007 s.10(2) r/w s.18; addressed to PSPs and participants; networks responsible for compliance | Id=12159 | high |
| Reach to non-regulated merchant | Not stated by RBI; via networks/PAs/acquirers (inference) | Id=12159 para 4(c) | low-medium |
| Current instrument | Digital Payments - Card-based transaction Directions 2026, RBI/DPSS/2026-27/477, 27 Nov 2026; repeals 25 circulars | rbi.org.in BS_ViewMasDirections Id=13760 | high |
| PA MD | 15 Sep 2025 (updated 11 Nov 2026); repeals Mar 2020/2021 PA-PG circulars; Annexure 2.1 no card credentials in merchant-accessible DB/server | rbi.org.in NotificationUser Id=12896 | high |
| PCI DSS current | v4.0.1, published 11 Jun 2024 | blog.pcisecuritystandards.org just-published-pci-dss-v4-0-1 | high |
| v4.0 retirement | 31 Dec 2024 | same | high |
| Future-dated reqs effective | 31 Mar 2025 (unchanged by v4.0.1) | same | high |
| v3.2.1 retired | 31 Mar 2024 | third-party only | low-medium |
| Newer version than 4.0.1 | None seen on PCI SSC pages as of Nov 2026 | pcisecuritystandards.org home, /standards/pci-dss/ | medium |
| PCI nature | Compliance set by brands/acquirers; not law | PCI DSS page; data-storage fact sheet | high |
| PAN rule | Store only if needed; protect/unreadable (Req 3); never store SAD after authorisation | PCI data-storage fact sheet (old, undated) | medium |

## Sources
- https://rbi.org.in/Scripts/NotificationUser.aspx?Id=12159
- https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=12211
- https://rbi.org.in/scripts/FS_Notification.aspx?Id=12345&fn=9&Mode=0
- https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=12363&Mode=0
- https://www.rbi.org.in/scripts/BS_ViewMasDirections.aspx?id=13760
- https://www.rbi.org.in/scripts/NotificationUser.aspx?Id=12896&fn=9&Mode=0
- https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=11822&Mode=0
- https://blog.pcisecuritystandards.org/just-published-pci-dss-v4-0-1
- https://www.pcisecuritystandards.org/standards/pci-dss/
- https://www.pcisecuritystandards.org/pdfs/pci_fs_data_storage.pdf
- https://www.pcisecuritystandards.org/ (home)
Tooling: Firecrawl CLI throughout; no fallback needed.
