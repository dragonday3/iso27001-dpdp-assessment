# CERT-In Directions of 28 April 2022 (IT Act s.70B(6))
Run: phase1-legal-context | Date: 2026-11-29 | Mode: track | Confidence: high (text read directly from official PDFs; two flagged ambiguities)

## Objective
Verified facts on the CERT-In Directions of 28.04.2022 for the Acme Corp (fictional Indian fintech SaaS, cloud-hosted, payments + BNPL) ISMS context (cl. 4.2), logging controls and incident policy. Only official cert-in.org.in documents used (fetched as full PDFs via curl, text extracted with pdftotext; Firecrawl used for the index page). MeitY / PIB / eGazette were NOT searched (see gaps).

Official documents read in full (retrieved 2026-11-29):
- D1 = Directions, No. 20(3)/2022-CERT-In, 28 April 2022, 8 pp: https://www.cert-in.org.in/PDF/CERT-In_Directions_70B_28.04.2022.pdf
- D2 = FAQs on Cyber Security Directions of 28.04.2022, May 2022, 44 Qs + Annexure-I: https://www.cert-in.org.in/PDF/FAQs_on_CyberSecurityDirections_May2022.pdf (self-described as "not a legal document"; does not replace or amend the Act/Rules/Directions)
- D3 = Extension notice, No. 20(3)/2022-CERT-In, 27 June 2022, 4 pp: https://www.cert-in.org.in/PDF/CERT-In_directions_extension_MSMEs_and_validation_27.06.2022.pdf
- Index page listing all three: https://www.cert-in.org.in/Directions70B.jsp (page footer "Last Updated On November 29, 2026")

## Findings

### 1. Document number, date, legal basis
- No. 20(3)/2022-CERT-In, dated 28 April 2022, MeitY / CERT-In, Electronics Niketan, New Delhi. Subject: "Directions under sub-section (6) of section 70B of the Information Technology Act, 2000 relating to information security practices, procedure, prevention, response and reporting of cyber incidents for Safe & Trusted Internet." (D1 p.1)
- Legal basis: s.70B(6) IT Act 2000 (CERT-In may call for information and give directions to service providers, intermediaries, data centres, body corporate and any other person for the s.70B(4) functions) (D1 p.2). Non-compliance: s.70B(7) punitive action (D1 p.4). D2 para 4 quotes s.70B(7) as imprisonment up to one year, or fine up to one lakh rupees, or both. D2 Q23: power "will be exercised reasonably and on occasions when the non-compliance is deliberate."
- Addressees (D1 directions (i)-(iv)): service providers, intermediaries, data centres, body corporate and Government organisations. D2 Q25 quotes s.43A "body corporate" = any company, firm, sole proprietorship or other association engaged in commercial or professional activities. Acme (a company) is therefore a body corporate; it is likely also a "service provider" to merchants. Individual citizens excluded (D2 Q7).
- Confidence: high.

### 2. Incident reporting window and reportable types
- Window: 6 hours "of noticing such incidents or being brought to notice about such incidents" (D1 direction (ii), p.2). Channels (email, phone, fax) are named in D1; formats/methods published on the CERT-In website and "updated from time to time". D2 Q30 points to the form https://www.cert-in.org.in/PDF/certinirform.pdf (form itself not read).
- Partial information: D2 Q30 says report what is available at the time; additional information may follow "within reasonable time". Same Q lists criteria (severe DoS/DDoS/intrusion/ransomware on public information infrastructure; data breaches or leaks; large-scale/frequent intrusion; incidents affecting human safety).
- Not transferable: D2 Q13 - any entity noticing the incident must report; the reporting obligation is "neither transferrable nor indemnified or dispense with" (relevant to Acme's outsourced/cloud vendors: contract cannot shift it). D2 Q22: statutory duty overrides contractual confidentiality (via s.81). D2 Q24: clock starts at noticing, not at occurrence.
- Reportable types: Annexure I of D1 (pp.5-6), 20 items (i-xx), referencing Rule 12(1)(a) of the CERT-In Rules 2013. Summary in my words: targeted scanning of critical systems; compromise of critical systems/data; unauthorised access; website defacement/intrusion; malware incl. ransomware; attacks on DB/mail/DNS servers and routers; identity theft/spoofing/phishing; DoS/DDoS; attacks on critical infrastructure/SCADA/OT/wireless; attacks on applications (e-governance, e-commerce); data breach; data leak; IoT attacks; incidents affecting digital payment systems (item xiv - directly relevant to Acme); malicious/fake mobile apps; unauthorised social-media account access; attacks on cloud systems (item xviii); attacks on big data/blockchain/virtual assets/robotics/drones etc.; attacks on AI/ML systems (item xx). D2 Annexure-I gives explanations of each type (p.16 onward; only items i-ix read in detail).
- Confidence: high.

### 3. Point of Contact (PoC)
- Entities "shall designate a Point of Contact to interface with CERT-In"; details sent to CERT-In in the Annexure II format and "updated from time to time"; all CERT-In communications go to that PoC (D1 direction (iii), p.3). Annexure II (p.7): sent to CERT-In by email; fields: name, designation, organisation name, office address, email ID, mobile no., office phone, office fax.
- D2 Q29: entities offering services to users in India must designate a PoC even without physical presence in India.
- Also in direction (iii): on CERT-In order, entity must take action / provide information / assistance, in the format and within the timeframe specified (up to near real-time); failure = non-compliance.
- Confidence: high.

### 4. Clock synchronisation
- Direction (i), D1 p.2: all ICT system clocks synchronised to NTP server of NIC or NPL, or NTP servers traceable to them. Entities with infrastructure across multiple geographies may use another accurate, standard time source "however it is to be ensured that their time source shall not deviate from NPL and NIC."
- Server names (D2 Q43, "currently as follows", May 2022): NIC: samay1.nic.in, samay2.nic.in; NPL: time.nplindia.org. (Names are from the FAQ, not the Directions; re-verify before operational use.)
- D2 Q40: IST not mandatory; NTP delivers UTC; time zone info must be recorded with timestamps.
- D2 Q42 (cloud customers): may keep using the cloud provider's native time service; if running own NTP synced to other sources, use NPL/NIC or another accurate source that does not deviate from them.
- Ambiguity: "shall not deviate" has no numeric tolerance in any document read. Confidence: high on text, medium on how an auditor would test it.

### 5. Log retention
- Direction (iv), D1 p.3: all service providers, intermediaries, data centres, body corporate and Government organisations "shall mandatorily enable logs of all their ICT systems and maintain them securely for a rolling period of 180 days and the same shall be maintained within the Indian jurisdiction." Logs to be provided to CERT-In with an incident report or on order.
- Requisition authority: officer of CERT-In not below Deputy Secretary rank (D2 Q38).
- Log types (illustrative, not exhaustive; D2 Q37): firewall, IPS, SIEM, web/DB/mail/FTP/proxy logs, critical-system event logs, application logs, SSH, VPN logs etc.; both successful and unsuccessful events.
- CONTRADICTION / UNCERTAINTY inside the official docs: D1 says logs "within the Indian jurisdiction"; D2 Q35 says "The logs may be stored outside India also as long as the obligation to produce logs to CERT-In is adhered to ... in a reasonable time"; D2 Q36 says any provider offering services to users in India "needs to enable and maintain logs and records of financial transactions in Indian jurisdiction." The FAQ is expressly non-binding. Recommend treating India-resident storage as the safe reading for Acme (financial transaction records at minimum) - this is my inference, not an official statement. Confidence: high on the 180 days; low-medium on whether offshore log copies are acceptable.

### 6. Applicability to a cloud-hosted fintech SaaS (Acme)
Apply (all entities incl. body corporate): (i) NTP sync; (ii) 6-hour reporting; (iii) PoC + comply with CERT-In orders; (iv) 180-day logs in India. D2 Q28/Q31: for reporting, directions apply to all entities, including incidents affecting data held in third-party systems (Q31).
Do not apply to Acme as a customer: (v) subscriber/customer registration with 5-year retention applies to Data Centres, VPS providers, Cloud Service providers, VPN Service providers (i.e. Acme's hyperscaler, not Acme - unless Acme itself rents infrastructure to customers, which the brief does not suggest; D2 Q34 also excludes enterprise VPNs). (vi) KYC + transaction-record 5-year retention applies to virtual asset service providers, virtual asset exchange providers, custodian wallet providers - not to payment/BNPL entities as such (BNPL KYC/records come from RBI rules, out of scope here). Annexure III (KYC OVDs) supports (vi) only.
Flag: whether Acme is a "service provider" under (v) is a legal judgement; text reads as applying to cloud providers, not their tenants. Confidence: medium-high.

### 7. Effective date and extension
- D1 p.4: "This direction will become effective after 60 days from the date on which it is issued." D2 Q44 repeats this. No calendar date is printed in D1/D2; 28 April + 60 days = 27 June 2022 (my calculation, not stated in the official text).
- D3 (27 June 2022): for MSMEs (as classified by MSME Ministry notification S.O. 1702(E) of 1 June 2020) the Directions become effective on 25 September 2022. Also, para (v)(a) validated names and (v)(f) validated address/contact numbers of subscribers for data centres/VPS/cloud/VPN providers also effective 25 Sep 2022.
- Acme: ~200 staff; MSME status depends on investment/turnover thresholds (not verified here). Either way, 25 Sep 2022 has long passed, so the Directions are fully in force for Acme as of 2026-11-29.
- Confidence: high.

### 8. Later amendment or supersession
- None found on the official site as of 2026-11-29. The index page https://www.cert-in.org.in/Directions70B.jsp lists only three items: the Directions (28.04.2022), the FAQs (May 2022) and the extension (27.06.2022). No amendment/rescission notice found. Not searched: eGazette, PIB, MeitY.
- Related newer CERT-In documents found on cert-in.org.in (guidance, not amendments; they do not change the Directions):
  - Blueprint for Reducing Exposure and Defending against AI-Assisted Vulnerabilities Exploitation, v1.0, 25.05.2026, https://www.cert-in.org.in/PDF/Blueprint_for_Defending_against_AI_Assisted_Exploitation.pdf - p.28 tells entities to report incidents "in accordance with the directions issued by CERT-In from time to time, including reporting of cyber incidents within 6 hours" (indicates 6h still current as of May 2026).
  - AI Security Auditing Guidelines v1.0, 04 November 2026, https://www.cert-in.org.in/PDF/AI_Security_Auditing_Guidelines.pdf (107 pp) - repeats 6-hour reporting of reportable AI incidents and 180-day log retention with synchronised time (p.76 and elsewhere; NOT read in full; whether binding on Acme unknown - its stated scope appears to be AI-system audits).
  - Indian Express, 5 Nov 2026, covers the AI guidelines (secondary news; used only to locate the official doc).
- Confidence: medium-high ("none found" is absence of evidence; only the official index page and site search were checked).

## What is NOT known / contradictions
- Log location: D1 (India) vs D2 Q35 (outside India permitted if producible in reasonable time) - see item 5.
- No numeric NTP tolerance defined.
- Penalty text (1 year / Rs 1 lakh) is quoted via D2, not read from the IT Act itself.
- MeitY, PIB, eGazette not searched; no check for a gazette notification of the Directions or any court challenge/stay.
- Reporting form (certinirform.pdf) and live CERT-In reporting page not read; contact numbers/emails may have changed since 2022.
- MSME classification of Acme not determinable.
- D2 Annexure-I explanations only partially read (items i-ix).

## Summary table
| Fact | Value | Citation | Confidence |
|---|---|---|---|
| Directions ref/date | No. 20(3)/2022-CERT-In, 28 Apr 2022 | D1 p.1 | high |
| Legal basis | s.70B(6) IT Act 2000; penalty s.70B(7) | D1 pp.2,4 | high |
| Reporting window | 6 hours from noticing/being notified | D1 direction (ii) | high |
| Reportable types | 20 categories, Annexure I (incl. digital payment systems, cloud, data breach/leak) | D1 Annex I pp.5-6 | high |
| Reporting channels | email, phone and fax as listed in D1 | D1 (ii) | high (may be outdated) |
| PoC | Must designate; send Annexure II details to CERT-In; keep updated | D1 (iii), Annex II | high |
| Reporting not transferable to vendors | Yes | D2 Q13 | high (FAQ, non-binding) |
| NTP | NIC or NPL or traceable servers; samay1.nic.in, samay2.nic.in, time.nplindia.org | D1 (i); D2 Q43 | high |
| IST required? | No; record time zone | D2 Q40 | high |
| Log retention | Rolling 180 days, all ICT systems, "within Indian jurisdiction" | D1 (iv) | high (duration), medium (location) |
| Offshore logs allowed? | FAQ Q35 says yes if producible reasonably; FAQ Q36 says financial-transaction logs in India | D2 Q35, Q36 | low-medium (conflict) |
| 5-year customer registration | Data centres/VPS/cloud/VPN providers only | D1 (v) | high |
| 5-year KYC/transaction records | VASPs/exchanges/custodian wallets only | D1 (vi) | high |
| Effective date | 60 days after issue (= 27 Jun 2022, calculated) | D1 p.4; D2 Q44 | high / medium for calculated date |
| MSME extension | 25 Sep 2022 | D3 p.2 | high |
| Amendments | None found on cert-in.org.in as of 2026-11-29 | Directions70B.jsp | medium-high |

## Sources
- D1, D2, D3, index page (URLs above); Blueprint (25.05.2026) and AI Security Auditing Guidelines (04.11.2026) on cert-in.org.in; Indian Express https://indianexpress.com/article/business/cert-in-reporting-deadline-ai-security-incidents-10951358/ (locator only). All retrieved 2026-11-29.

What this means for Acme: it is an in-scope body corporate; the 6h clock, India-resident 180-day logs (safest reading), NIC/NPL-traceable time sync and a named PoC are binding control requirements, while the customer-registration duties belong to its cloud provider, not Acme.
