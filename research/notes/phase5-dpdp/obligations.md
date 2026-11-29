# DPDP obligations (Act + Rules, obligation level)
Run: phase5-dpdp | Date: 2026-11-29 | Mode: track | Confidence: high (text read), medium (absence-of-notification items)

## Objective
Obligation-level mapping of the DPDP Act 2023 and DPDP Rules 2025 for a private Indian fintech ("Acme Corp", fictional). Builds on `research/notes/phase1-legal-context/dpdp-basics.md` (identifiers, phases, Board).

## Method and sources
All section and rule text below was read in the official PDFs, downloaded 2026-11-29 and read with pdftotext (firecrawl was used only for two web searches):
- ACT = DPDP Act 2023, MeitY copy of the Gazette, 21 pages: https://www.meity.gov.in/static/uploads/2024/06/2bf1f0e9f04e6fb4f8fef35e82c42aa5.pdf (eGazette copy: https://egazette.gov.in/WriteReadData/2023/248045.pdf)
- RULES = G.S.R. 846(E), MeitY copy, English part is pages 24 to 41 of the PDF: https://www.meity.gov.in/static/uploads/2025/11/53450e6e5dc0bfa85ebd78686cadad39.pdf (eGazette: https://egazette.gov.in/WriteReadData/2025/267650.pdf)
- COMM = G.S.R. 843(E) commencement notification, page 2: https://egazette.gov.in/WriteReadData/2025/267647.pdf
- "p." below = printed Gazette page number, which equals the PDF page for both documents. Where one provision spans a page break, both pages are given.
- Not checked: the corrigendum G.S.R. 892(E) was not re-read for this note. Companion note says it fixes typos only; I did not map its p.38 change to a clause (open, see end). The Rules text I read is the original, so wording could differ in a corrected clause if the corrigendum touched one.

Commencement per COMM and Rule 1(2) to (4) (p.24): Rules 1, 2, 17 to 21 on 13 Nov 2025; Rule 4 one year after publication (13 Nov 2026); Rules 3, 5 to 16, 22, 23 eighteen months after publication (13 May 2027). COMM clause (c): Act ss.3 to 5, s.6(1) to (8) and (10), ss.7 to 10, 11 to 17, s.27 except (1)(d), ss.28 to 34, 36, 37, s.44(2) at 18 months. Clause (b): s.6(9) and s.27(1)(d) at one year. "Phase 3" below = 13 May 2027. As of 2026-11-29, Phase 3 is NOT in force. Dates computed from "eighteen months from the date of publication" (13 Nov 2025); the notification itself states the period, not the calendar date. PIB (14 Nov 2026, per companion note) states 13 May 2027.

## Findings

### 1. Notice (s.5, Rule 3)
- s.5(1): every request for consent must be accompanied or preceded by a notice telling the Data Principal (i) what personal data and for what purpose, (ii) how she can exercise s.6(4) (withdrawal) and s.13 (grievance) rights, (iii) how to complain to the Board. ACT p.4. Includes a KYC video-identification illustration relevant to fintech.
- Rule 3 (RULES p.24 to 25): the notice must stand alone (understandable independent of other information), use clear plain language, and at minimum give an itemised description of the personal data, the specified purposes and a specific description of goods or services or uses enabled; and give the link to the website or app plus other means to withdraw consent (as easily as it was given), exercise rights, and complain to the Board.
- s.5(2) legacy consent (ACT p.4 to 5): where consent was given before commencement of the Act, the fiduciary must give the same content of notice "as soon as it is reasonably practicable" and may keep processing until the Data Principal withdraws consent (s.5(2)(b)). No fixed time limit in the Act or Rules. Note "date of commencement of this Act" is ambiguous given staggered phases: s.5 itself commences in Phase 3 (13 May 2027), so the practical trigger is most likely 13 May 2027, but no official text says so. UNCERTAIN.
- s.5(3) (ACT p.5): notice must be accessible in English or any Eighth Schedule language, at the Data Principal's option.
- Time limit: none (only "before or at" the consent request; "reasonably practicable" for legacy). Commencement: Phase 3 (13 May 2027) for s.5 and Rule 3. Applies if: any consent-based processing. Confidence: high.

### 2. Consent (s.6(1) to (6), (10))
- s.6(1) (ACT p.5): consent must be free, specific, informed, unconditional, unambiguous, with a clear affirmative action; it signifies agreement for the specified purpose and is limited to personal data necessary for that purpose. Illustration: a contact-list request unnecessary for the service falls outside valid consent.
- s.6(2): any part of consent that infringes the Act, Rules or other law is invalid to that extent (illustration: waiver of the right to complain to the Board is invalid).
- s.6(3): every consent request must be in clear plain language, offered in English or Eighth Schedule languages, and carry contact details of a DPO "where applicable" or another authorised person. (ACT p.5). Note: "itemised" is a Rule 3 notice requirement (itemised description of data), not stated in s.6 itself.
- s.6(4): right to withdraw at any time; ease of withdrawal comparable to ease of giving. s.6(5): consequences of withdrawal are borne by the Data Principal; processing before withdrawal remains lawful. s.6(6): on withdrawal the fiduciary must, within "a reasonable time", stop processing and make its processors stop, unless processing is required or authorised under the Act, Rules or other Indian law. ACT p.5 to 6.
- s.6(10) (ACT p.6): in any proceeding where a question arises, the fiduciary must prove notice was given and consent obtained in accordance with the Act and Rules. Implication: keep consent and notice records (the consent artefact must be provable).
- Time limit: "reasonable time" on withdrawal (no fixed number). Commencement: Phase 3 (COMM clause (c): s.6(1) to (8) and (10)); s.6(9) is Phase 2. Confidence: high.

### 3. Consent managers (s.6(7) to (9), Rule 4, First Schedule)
- s.6(7): the Data Principal "may" give, manage, review or withdraw consent through a Consent Manager. s.6(8): the Consent Manager is accountable to the Data Principal and acts on her behalf under prescribed obligations. s.6(9): every Consent Manager must register with the Board. ACT p.6.
- Rule 4 (RULES p.25): application to the Board against Part A conditions (First Schedule, p.32: Indian company; sufficient capacity; sound finances; net worth at least INR 2 crore; independent certification of the platform, among others); Board may register, reject, direct compliance, suspend or cancel. Part B obligations (p.32 to 34): enable consent to be given directly or routed through another fiduciary; content of shared data not readable by the Consent Manager; keep records of consents, notices and sharing for at least seven years; act in a fiduciary capacity; no sub-contracting; conflict-of-interest and audit duties.
- Is a Data Fiduciary required to use one? No obligation found. The text says the Data Principal "may" use one (s.6(7)); no section or rule I read obliges a fiduciary to onboard onto a Consent Manager. Rule 14(1) and (3) and Act s.13 mention Consent Managers "where applicable". Confidence: high that it is optional on the face of the text. Caveat: sectoral regimes (RBI Account Aggregator framework) are separate and not researched here.
- Commencement: s.6(9) and Rule 4 on 13 Nov 2026 (COMM clause (b); Rule 1(3)), already in force; s.6(7) to (8) on 13 May 2027. Confidence: high.

### 4. Legitimate uses without consent (s.7, ACT p.6 to 7)
Clauses, in own words, with fintech relevance:
- 7(a): purpose for which the Data Principal voluntarily provided data, unless she has indicated she does not consent to that use. Relevant (for example data given to request a quote or service). Narrower than it looks: it is tied to the "specified purpose", and an objection removes it.
- 7(b), 7(c): State benefit or State function uses. Relevant only if acting for the State; not for a private fintech in its own right.
- 7(d): fulfilling an obligation under Indian law to disclose information to the State or its instrumentalities (subject to the other law's disclosure rules). Relevant: regulatory and tax reporting.
- 7(e): compliance with a judgment, decree or order under Indian law, or a foreign judgment or order on contractual or civil claims. Relevant.
- 7(f) to (h): medical emergency, epidemic and public health, disaster or public-order breakdown. Not relevant to a typical fintech.
- 7(i): employment purposes and safeguarding the employer from loss or liability (examples: espionage, trade secrets, IP, services sought by an employee). Relevant to employee data.
- Related, outside s.7: s.17(1)(a) enforcing a legal right or claim; s.17(1)(c) prevention, detection, investigation or prosecution of offences; s.17(1)(f) ascertaining financial information, assets and liabilities of a loan defaulter of a "financial institution" (IBC definitions) in line with other laws. These switch off most of Chapter II (except s.8(1) and s.8(5)) and Chapter III and s.16. ACT p.11. Note s.8(1) and 8(5) still apply under s.17(1). Confidence: high on text. Whether Acme counts as a "financial institution" under the IBC definition is not assessed.
- Fraud and KYC are not named as a legitimate use as such; they must fit 7(d), 7(e), s.17(1)(c) or consent. No "contract performance" or "legitimate interest" ground exists. Confidence: high (absence read in text).
- Commencement: Phase 3 (13 May 2027).

### 5. General obligations (s.8)
All commence Phase 3 (13 May 2027) for the Act (ss.7 to 10) and for Rules 6 to 9 (Rule 1(4)). Source ACT p.7 to 8, RULES p.26 to 27.
- s.8(1): the fiduciary is responsible for compliance for processing it does, or that a Data Processor does on its behalf, regardless of contrary agreement or Data Principal default.
- s.8(2): a processor may be engaged for activities related to offering goods or services to Data Principals "only under a valid contract". Rule 6(1)(f) requires that contract to contain appropriate security-safeguard provisions.
- s.8(3) accuracy: where data is likely to be used to decide something affecting the Data Principal, or disclosed to another Data Fiduciary, ensure completeness, accuracy and consistency. s.17(3) lets the Government exempt notified classes (including startups) from this; see item 12. No such notification found (only secondary sources, snippet level; see below).
- s.8(4): implement appropriate technical and organisational measures to ensure effective observance of the Act. (Not in the brief but relevant.)
- s.8(5) + Rule 6 (RULES p.26): reasonable security safeguards, to prevent personal data breach, including processing by processors. Rule 6(1) minimum measures: (a) encryption, obfuscation, masking or virtual tokens; (b) access control over computer resources of the fiduciary and processor; (c) logs, monitoring and review enabling detection of unauthorised access, investigation and remediation; (d) continued processing if confidentiality, integrity or availability is compromised, for example backups; (e) retain such logs and personal data for one year, unless another law requires otherwise; (f) processor contract provisions on safeguards; (g) technical and organisational measures. Rule 6(2): "computer resource" has the IT Act 2000 meaning. Penalty cap for breach of s.8(5): INR 250 crore (Schedule p.21).
- s.8(6) + Rule 7 (RULES p.26): on becoming aware of a breach, (1) tell each affected Data Principal "without delay", via user account or registered communication mode, in clear plain language covering: nature, extent, timing; likely consequences; mitigation measures; protective steps she can take; and a business contact. (2) Tell the Board "without delay" with a description (nature, extent, timing, location, likely impact), and within 72 hours of becoming aware (or a longer period the Board allows on written request) give updated detailed information, broad facts and reasons, mitigation, findings on who caused it, remedial measures, and a report on the intimations to Data Principals. There is no materiality threshold in the text: any "personal data breach" triggers both notices. Penalty cap s.8(6): INR 200 crore. The Act's definition of "personal data breach" (s.2) was not re-read; companion note covers the section map only. Flag.
- s.8(7)-(8), (11) + Rule 8 (ACT p.7 to 8; RULES p.27): erase personal data (and have processors erase) when the Data Principal withdraws consent or when it is reasonable to assume the specified purpose is no longer served, whichever is earlier, unless retention is necessary for compliance with law (illustration: a bank must retain identity records for ten years after closing an account). s.8(8): the purpose is deemed no longer served if the Data Principal neither approaches the fiduciary nor exercises rights for a prescribed period, which may differ by class and purpose. Rule 8(1) with the Third Schedule (RULES p.35 to 36): the only prescribed period is three years of inactivity, and only for e-commerce entities with at least 2 crore registered users in India, online gaming intermediaries with at least 50 lakh, and social media intermediaries with at least 2 crore. A fintech is not one of these classes as written (unless it is itself an e-commerce entity at that scale). Rule 8(2): at least 48 hours before such erasure, notify the Data Principal that erasure will occur unless she logs in, contacts the fiduciary or exercises rights. Rule 8(3): irrespective of the above, retain personal data, associated traffic data and other logs of processing (also by processors) for a minimum of one year from the date of processing "for the purposes as specified in the Seventh Schedule", then erase unless another law requires longer or the Government notifies otherwise. Observation: the Seventh Schedule (RULES p.40 to 41) lists State uses (sovereignty, performance of legal functions or disclosure to State) and the SDF-assessment purpose, so the one-year floor is tied to State information demands under Rule 23.
- s.8(9) + Rule 9 (ACT p.8; RULES p.27): publish the business contact information of the DPO (if applicable; only SDFs have a statutory DPO) or a person who can answer questions. Rule 9: publish prominently on website or app, and mention it in every response to a Data Principal rights communication.
- s.8(10) (ACT p.8): establish an effective mechanism to redress Data Principal grievances. Time: see item 8 (Rule 14(3), not exceeding 90 days).
- Applies_if: all Data Fiduciaries (no size threshold), except any class exempted under s.17(3) (not found).

### 6. Children and persons with disability (s.9, Rules 10 to 12)
- s.9(1) (ACT p.8): before processing a child's data, or the data of a person with disability who has a lawful guardian, obtain verifiable consent of the parent or lawful guardian. s.9(2): no processing likely to harm the child's well-being. s.9(3): no tracking, behavioural monitoring or targeted advertising directed at children. s.9(4): s.9(1) and (3) may be switched off for prescribed classes or purposes. s.9(5): Government may notify an age above which a fiduciary is exempt, if satisfied that its processing is verifiably safe. The Act does not define "child" in s.9; the definition clause (s.2(f)) was not re-read here. Flag: age of 18 appears in Rule 10(2)(a) ("adult" is 18 or over). I did not confirm the s.2(f) text for this note.
- Rule 10 (RULES p.27 to 28): adopt technical and organisational measures to ensure verifiable parental consent; check that the person claiming to be the parent is an identifiable adult, by reference to reliable identity and age details already held, or details voluntarily provided directly or through a virtual token issued by an authorised entity (including via DigiLocker). Rule 11 (p.28 to 29): for a guardian of a person with disability, check that the guardian was appointed by a court, designated authority or local level committee under the applicable guardianship laws.
- Rule 12 and Fourth Schedule (RULES p.29, 36 to 37): exemptions from s.9(1) and (3) for clinical and mental health establishments, healthcare and allied professionals, educational institutions, crèches, and child transport providers (Part A, each with narrow conditions) and for purposes (Part B), including State functions, benefits under s.7(b), creating an email-only account, real-time location for child safety, blocking harmful content, and confirming that the Data Principal is not a child. No fintech class is listed. Confidence: high. Part B item 6 (age confirmation) is the only item that a fintech onboarding flow could use.
- Penalty cap for s.9: INR 200 crore. Commencement: Phase 3. Applies_if: the fiduciary processes data of a child or a person with disability under a lawful guardian. Note: S.O. 5458(E) (companion note) only corrects the wording of s.9(1).

### 7. Significant Data Fiduciary (s.10, Rule 13), all "if notified"
- s.10(1) (ACT p.8 to 9): the Central Government may notify a Data Fiduciary or class as SDF on factors including volume and sensitivity of data, risk to Data Principals, and sovereignty, electoral democracy, State security and public order.
- s.10(2) (ACT p.9): an SDF must (a) appoint a DPO who represents it, is based in India, is responsible to the board of directors or similar body, and is the point of contact for grievance redressal; (b) appoint an independent data auditor to evaluate compliance; (c) undertake periodic Data Protection Impact Assessment (DPIA), periodic audit and other prescribed measures.
- Rule 13 (RULES p.29): (1) DPIA and audit once in every 12 months from the notification date; (2) the person doing the DPIA and audit sends the Board a report of significant observations; (3) due diligence that technical measures, including algorithmic software, used for hosting, display, uploading, modification, publishing, transmission, storage, updating or sharing of personal data are not likely to pose a risk to Data Principals' rights; (4) measures to ensure that personal data (and related traffic data) the Central Government specifies, on a committee's recommendation, is processed with no transfer outside India (data localisation). Rule 13(5): the committee includes MeitY officials. No Government specification under 13(4) found in the files I read (and I did not find one in a web search; weak evidence).
- Penalty cap for s.10: INR 150 crore. Commencement: Phase 3. Applies_if: notified as SDF; none found notified as of 2026-11-29 (companion note, absence of hits only). Rule 13 is stated to apply once notified; the time to first DPIA runs from the notification date.
- Fintech angle: nothing in the text names or excludes fintech. Judgement is the Government's (Seventh Schedule item 3 names the MeitY officer who assesses).

### 8. Data Principal rights (ss.11 to 14, Rule 14)
- s.11 (ACT p.9 to 10) access: on request, a summary of personal data processed and activities; the identities of other Data Fiduciaries and Data Processors with whom data is shared plus a description of data shared; other prescribed information. Exceptions (s.11(2)): sharing with another fiduciary authorised by law that asked in writing for prevention, detection or investigation of offences or cyber incidents or prosecution. Right applies where she previously gave consent, including under s.7(a).
- s.12 (ACT p.10) correction, completion, updating, erasure: s.12(2) correct inaccurate or misleading data, complete incomplete data and update on request. s.12(3) erase on request unless retention is necessary for the specified purpose or for compliance with law. No response time in the Act.
- s.13 (ACT p.10): right to readily available grievance redress; the fiduciary or Consent Manager must respond within the period prescribed; exhaust this before approaching the Board (s.13(3)).
- s.14 (ACT p.10): right to nominate another individual to exercise rights on death or incapacity.
- Rule 14 (RULES p.29 to 30): publish prominently on website or app how a request can be made and which identifier is needed; Data Principals use the fiduciary's means; publish the period for responding to grievances, which must be a reasonable period "not exceeding ninety days", and implement technical and organisational measures to meet it; nomination follows the terms of service and applicable law. Reading note: the 90 days is a cap on the period the fiduciary publishes for grievance responses. The text sets no response time for access, correction or erasure requests as such, only the grievance route. Flag as an interpretive reading.
- Commencement: Phase 3 (ss.11 to 14, Rule 14). Applies_if: all fiduciaries; s.17(3) may exempt notified classes from s.11 (none found).

### 9. Cross-border transfer (s.16, Rule 15)
- s.16(1) (ACT p.11): the Central Government may, by notification, restrict transfer of personal data by a Data Fiduciary for processing to such country or territory outside India as it notifies. This is a negative-list model: no restriction unless a country is notified.
- s.16(2): nothing in s.16 restricts the application of any Indian law that provides a higher degree of protection for, or restriction on, transfer of personal data by a Data Fiduciary outside India, for any data, fiduciary or class. Gist for mapping: a stricter sectoral rule (for example an RBI localisation or storage direction) continues to apply on its own terms; DPDP does not displace or relax it. The interaction itself is NOT researched here.
- Rule 15 (RULES p.30): transfers are allowed subject to the fiduciary meeting requirements the Central Government specifies by general or special order for making data available to any foreign State, or to a person or entity under its control or an agency of that State. Rule 15 on its face is not a negative list of countries; it is a conditions-by-order mechanism aimed at foreign-State access.
- Notification status as of 2026-11-29: I did not find any s.16(1) notification restricting a country, or any Rule 15 order. One web search surfaced no such notification (search results were irrelevant blogs). Absence of hits is not proof; check MeitY and eGazette listings. Confidence: medium.
- Note s.17(1): s.16 does not apply to the processing categories in s.17(1) (for example processing of non-Indian-resident data under a contract with a person outside India by a person based in India, s.17(1)(d)). Relevant for a fintech SaaS processing foreign clients' data.
- Commencement: Phase 3 (s.16, Rule 15).

### 10. Fiduciary vs Processor (ACT p.2, p.7)
- s.2(i) Data Fiduciary: any person who alone or with others decides the purpose and means of processing personal data.
- s.2(k) Data Processor: any person who processes personal data on behalf of a Data Fiduciary.
- s.8(1): the fiduciary stays responsible for compliance for processing done by it or on its behalf by a processor, whatever the contract says. s.8(2): processor engagement needs a valid contract. s.8(5) and Rule 6(1)(f): the fiduciary's safeguards duty extends to processors. s.6(6): fiduciary must make processors cease processing on consent withdrawal. s.8(7)(b): fiduciary must make its processor erase. Rule 8(3) illustration (RULES p.27): a cloud provider hosting customer records is a Data Processor, and the fiduciary must ensure it also retains logs for one year.
- Not found: the Act places no direct statutory duty on a Data Processor other than via the contract and the fiduciary's responsibility; I did not search every section to prove none exists, only that none of the sections read here names one. Flag.
- Mapping point: a SaaS vendor is a Processor for customer-controlled data and a Fiduciary for its own customer or employee data. Confidence: high on definitions; the role of Acme is a factual question.

### 11. Penalties Schedule (ACT p.21; s.33 on p.16 to 17)
Confirmed: s.8(5) up to INR 250 crore; s.8(6) up to 200 crore; s.9 up to 200 crore; s.10 up to 150 crore; s.15 (Data Principal duties) up to INR 10,000; breach of a voluntary undertaking (s.32) up to the amount for the breach that started the proceedings; any other provision of the Act or Rules up to 50 crore. s.33(1): Board imposes a penalty after inquiry if the breach is "significant" and after a hearing; s.33(2) factors: nature, gravity, duration; type of data; repetition; gain or loss avoided; mitigation; proportionality; impact on the person. Penalty ceilings are per the text "may extend to"; whether per breach or per instance is not stated. Commencement: s.33 Phase 3. Confidence: high.

### 12. State processing and research (skip detail)
- Rule 5 and Second Schedule: standards for State processing for subsidies, benefits and licences under s.7(b). Not relevant to a private fintech unless it acts as an agent of the State. RULES p.25.
- Rule 16 (RULES p.30): the Act does not apply to processing necessary for research, archiving or statistical purposes if done to the Second Schedule standards. The statute side is s.17(2)(b) (ACT p.12): only where data is not used for decisions specific to a Data Principal. Relevant only to analytics products.
- s.17(2)(a) State instrumentality exemption, s.17(3) startup or volume-based exemptions, and Rule 22 and 23 are unrelated to day-one obligations. Rule 23 (RULES p.32): the Central Government may require any Data Fiduciary or intermediary to furnish information for Seventh Schedule purposes, and may require non-disclosure to the Data Principal where national security is likely to be prejudiced. This is relevant to a fintech: a State information demand tied to the one-year retention in Rule 8(3).
- s.17(3) (ACT p.12): Government may notify classes (including startups, with a definition tied to DPIIT recognition) as exempt from s.5, s.8(3), s.8(7), s.10 and s.11. Secondary sources (a pandaone.dev blog, "as of November 2026"; search snippets only, unverified against official gazette) say no such notification exists. UNVERIFIED; check eGazette.

## What is NOT known / contradictions
- Which date counts as "commencement of this Act" for the s.5(2) legacy-consent notice: Act s.1(2) provisions commenced in phases; s.5 itself on 13 May 2027. Not resolved by any official guidance I read.
- Whether the corrigendum G.S.R. 892(E) changes the clause wording relied on here: not re-read. The p.38 "(a) to (f)" to "(a) to (g)" correction is not mapped.
- "Personal data breach" definition (s.2) and "child" definition (s.2) not re-read for this note.
- No s.16(1) restricted-country notification, Rule 15 order, Rule 13(4) localisation specification, or SDF notification found. Weak evidence (absence).
- Whether s.33 caps are per breach or per proceeding: text silent.
- Whether the Rule 14(3) 90-day cap applies to a published response period (my reading) or to a fixed deadline per grievance: text says "publish ... within a reasonable period not exceeding ninety days". Interpretive.
- Rule 8(3)'s one-year retention duty applies "for the purposes as specified in the Seventh Schedule": the Seventh Schedule lists State uses, so the relationship with Rule 6(1)(e) (security logs, also one year) is not fully clear. Both point to one year; treat both as applicable.
- s.7 has no contract or legitimate-interest ground: relevant to the fraud/credit analytics mapping.
- RBI/SEBI sectoral interaction (s.16(2), s.17) not researched.

## Summary table
| Obligation | Citation | Time limit | Commencement | Applies if | URL / page | Confidence |
|---|---|---|---|---|---|---|
| Notice before or at consent | Act s.5(1), (3); Rule 3 | none | Phase 3: 13 May 2027 | consent-based processing | Act p.4 to 5; Rules p.24 to 25 | High |
| Legacy-consent notice | Act s.5(2) | "as soon as reasonably practicable" | Phase 3 (trigger ambiguous) | consent given before commencement | Act p.4 to 5 | Medium |
| Consent standard, withdrawal | Act s.6(1) to (6) | "reasonable time" to stop on withdrawal | Phase 3 | consent is the ground | Act p.5 to 6 | High |
| Burden of proof | Act s.6(10) | none | Phase 3 | consent is the ground | Act p.6 | High |
| Consent manager | Act s.6(7) to (9); Rule 4; First Sch. | none | s.6(9), Rule 4: 13 Nov 2026 (in force); s.6(7) to (8): 13 May 2027 | optional for the Data Principal | Act p.6; Rules p.25, 32 to 34 | High |
| Legitimate uses | Act s.7 (a), (d), (e), (i) relevant; s.17(1) | none | Phase 3 | when ground fits | Act p.6 to 7, 11 | High |
| Processor contract; responsibility | Act s.8(1), (2); Rule 6(1)(f) | none | Phase 3 | uses a processor | Act p.7; Rules p.26 | High |
| Accuracy | Act s.8(3) | none | Phase 3 | data used for decisions or disclosed | Act p.7 | High |
| Security safeguards, 1-year logs | Act s.8(5); Rule 6(1)(a) to (g) | logs and data 1 year | Phase 3 | all fiduciaries | Act p.7; Rules p.26 | High |
| Breach intimation | Act s.8(6); Rule 7 | Principals and Board "without delay"; Board detail 72 h (extendable on written request) | Phase 3 | any personal data breach | Act p.7; Rules p.26 | High |
| Erasure on withdrawal or purpose served | Act s.8(7), (8), (11); Rule 8(1), (2); Third Sch. | 3 years inactivity and 48 h notice (Third Schedule classes only) | Phase 3 | Third Schedule classes; erasure duty itself applies to all | Act p.7 to 8; Rules p.27, 35 to 36 | High (fintech not in Third Sch.) |
| Minimum log and data retention | Rule 8(3); Seventh Sch. | at least 1 year | Phase 3 | all fiduciaries, incl. processors' processing | Rules p.27, 40 | High on text, medium on purpose link |
| Publish DPO or contact | Act s.8(9); Rule 9 | none | Phase 3 | all | Act p.8; Rules p.27 | High |
| Grievance redress | Act s.8(10), s.13; Rule 14(3) | published response period not above 90 days | Phase 3 | all | Act p.8, 10; Rules p.30 | High (reading medium) |
| Children / guardians | Act s.9; Rules 10, 11, 12; Fourth Sch. | none | Phase 3 | processes data of a child or a person with a disability under a guardian | Act p.8; Rules p.27 to 29, 36 to 37 | High |
| SDF obligations | Act s.10(2); Rule 13 | DPIA and audit every 12 months | Phase 3 | only if notified as SDF (none found) | Act p.8 to 9; Rules p.29 | High on text; medium on none notified |
| Access | Act s.11; Rule 14 | none stated | Phase 3 | fiduciary where consent given (incl. s.7(a)) | Act p.9 to 10; Rules p.29 to 30 | High |
| Correction, erasure | Act s.12; Rule 14 | none stated | Phase 3 | same | Act p.10 | High |
| Nomination | Act s.14; Rule 14(4) | none | Phase 3 | all | Act p.10; Rules p.30 | High |
| Cross-border | Act s.16; Rule 15 | none | Phase 3 | all; s.16(2) preserves stricter sectoral law | Act p.11; Rules p.30 | High on text; medium on no notification |
| Fiduciary vs Processor | Act s.2(i), (k); s.8(1) | none | s.2 in force 13 Nov 2025 (Phase 1) | role test | Act p.2, 7 | High |
| Penalties | Act s.33, Schedule | caps: 250 / 200 / 200 / 150 crore; INR 10,000; 50 crore | Phase 3 (s.33) | Board inquiry finds significant breach | Act p.16 to 17, 21 | High |
| Research / State | Rules 5, 16; Act s.17(2) | none | Phase 3 | rarely | Rules p.25, 30 | High |
| Calling for information | Rule 23; Seventh Sch. | per Government's notice | Phase 3 | State demand | Rules p.32, 40 to 41 | High |

## Sources
- DPDP Act 2023: https://www.meity.gov.in/static/uploads/2024/06/2bf1f0e9f04e6fb4f8fef35e82c42aa5.pdf ; https://egazette.gov.in/WriteReadData/2023/248045.pdf
- DPDP Rules 2025 (G.S.R. 846(E)): https://www.meity.gov.in/static/uploads/2025/11/53450e6e5dc0bfa85ebd78686cadad39.pdf ; https://egazette.gov.in/WriteReadData/2025/267650.pdf
- G.S.R. 843(E): https://egazette.gov.in/WriteReadData/2025/267647.pdf
- Secondary, snippet only, unverified: pandaone.dev/blog/dpdp-startup-exemption-section-17-3 (says no startup exemption notified as of Nov 2026)
- Companion: research/notes/phase1-legal-context/dpdp-basics.md

## What this means for Acme Corp
For a fintech, the heavy items are Rule 6 (logs for one year, encryption, access control, processor contracts), Rule 7 (breach: Board "without delay" plus 72-hour detailed report), consent and notice records (s.6(10)), and s.16(2) keeping stricter sectoral localisation in force. Acme need not use a Consent Manager, is not a Third Schedule class for 3-year inactivity erasure, and has no SDF duties unless notified. All of this is enforceable only from 13 May 2027.

## Addendum (2026-11-29, review)

Checked during review against the official Act text (eGazette PDF listed above, retrieved 2026-11-29):
- s.2(u): "personal data breach" includes accidental disclosure of personal data (so a misdirected email counts).
- s.2(f): "child" means an individual who has not completed eighteen years of age.
