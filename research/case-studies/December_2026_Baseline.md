# December 2026 Baseline: Case Files on the Accord Implementation Dispute and the Hatichhara Para Incident

Agent A10 (Conflict Chronology). Sub-question SQ6. Prepared 2026-12-09. Research cut-off 2026-12-08. Companion files: `evidence/sources/December_2026_Baseline.sources.json` (52 sources), `evidence/claims/December_2026_Baseline.claims.json` (66 claims), `evidence/events/December_2026_Baseline.events.json` (16 events).

> Reading note. This document separates (1) what happened, (2) what different actors say happened, (3) what the evidence establishes and (4) what remains unknown. Official statements are recorded as statements. Where a statement makes a factual claim that no independent evidence supports (for example, foreign backing of an armed group), the content is marked `unverified` in a separate claim. No finding on responsibility for the 3 December 2026 attack is made beyond what the sources document. Under methodology §6, victims, hostages and private individuals are not named, no unit positions or operational details are given, and locations stay at upazila or district level.

## 1. Executive summary

**Case A: the implementation dispute.** Two figures dominate public discussion of the 1997 Chittagong Hill Tracts (CHT) Accord in late 2026, and they measure different things.

- **The government figure.** The government says 65 of the Accord's 72 clauses are "fully implemented". The Minister for CHT Affairs, Sa Ching Prue, said so in Parliament on 10 September 2026 [SRC-BASE-003]. The Ministry's Secretary gave a fuller version at the UN Permanent Forum in April 2026: 65 fully implemented, 3 partially implemented and 4 under implementation [SRC-BASE-004].
- **The PCJSS figure.** The Parbatya Chattagram Jana Samhati Samiti (PCJSS), the Accord's non-government signatory, published *A Brief Report on Implementation of the CHT Accord*, dated 2 December 2026 [SRC-BASE-001]. It says "two-thirds of its terms--including fundamental aspects--remain unimplemented". The report gives no numeric tally.
- **A10's count from the PCJSS report.** A10 counted the report's section-by-section verdicts using the project tracker (`accord_provisions.json`). PCJSS discusses 44 of the 72 clauses individually. Of those 44, it rates 23 not implemented, 11 partially implemented, 4 implemented, and 6 in mixed or qualified categories. For the same 44 clauses, the government's position as quoted by PCJSS is 29 implemented, 7 under implementation, 6 partially implemented and 2 mixed or unclear. The two sides agree on only four clauses.
- **The 25/18/29 breakdown.** A breakdown of 25 implemented, 18 partially implemented and 29 unimplemented circulates in coverage. On the evidence of this run, it is the figure given by a *different* organisation, the PCJSS (MN Larma faction), at a press conference in Khagrachhari on 30 November [SRC-BASE-006]. It does not appear in the 2 December PCJSS report. *(A11 audit note, 2026-12-12: three other directly opened reports attribute 25/18/29 to the Santu Larma-led PCJSS, including the Daily Star of 2 October 2025 [SRC-COMM-050] and two Bangla reports of 2 December 2026 [SRC-STATE-037, SRC-STATE-038]. The attribution is therefore contested, not settled; A11 recommends CLM-BASE-015 be regraded contested/low. Original text retained.)*
- **Verification.** No independent clause-level audit exists. Neither headline figure can be verified.

**Case B: the Hatichhara Para incident.** The core facts are corroborated by official and independent reporting:

- On the afternoon of Thursday 3 December 2026, Army and Border Guard Bangladesh (BGB) personnel escorting supplies for a border road project were attacked near the Bangladesh–India–Myanmar tri-junction.
- One Army corporal was killed on 3 December. The bodies of three BGB members were recovered on 4 December.
- One BGB member and two civilian drivers were taken captive. As of 8 December they were still held, and community negotiators reported them alive [SRC-BASE-047].

Several other points are not settled:

- **Location.** Reports place the attack in Ruma upazila (Bandarban), at "Dhupani Chhara" near the district border, in Bilaichhari upazila (Rangamati), or at "Betchhari, Bilaichhari". The official ISPR release was not located, and outlets disagree about what it said.
- **Attribution.**
  - The ISPR attribution to the Kuki-Chin National Front (KNF) is repeated by many outlets. Methodologically it counts as one source.
  - The KNF has not, in any source found, claimed or explained the attack. It has circulated videos of the captives and conditions for their release.
  - Allegations that a section of the United People's Democratic Front (UPDF) and members of the Arakan Army took part come only from unnamed intelligence, security or local sources. They are unverified.
  - Home Minister Salahuddin Ahmed's statement that "two countries" support the KNF is verified as a statement. Its content is unverified: the countries are unnamed and no evidence has been published.
- **The Bawm community.** The Bawm Social Council rejected collective responsibility for the KNF's actions. It demanded the hostages' unconditional release and set up a committee to contact the group [SRC-BASE-040, SRC-BASE-041, SRC-BASE-044].

## 2. Research scope

- **Question (SQ6).** What do primary and independent sources establish about (a) the December 2026 dispute over Accord implementation and (b) the 3 December 2026 Hatichhara Para incident?
- **Period.** The main window is 1 November to 8 December 2026. It extends back to April and September 2026 for the government figures, and to 2022 for background on the KNF.
- **Geography.** Rangamati (Bilaichhari) and Bandarban (Ruma) districts, with Dhaka and Khagrachhari for political statements.
- **Sources.**
  - Opened directly: the PCJSS report PDF (downloaded and converted to text); 45 news articles from the Daily Star, Prothom Alo English, Dhaka Tribune, bdnews24, the Financial Express, UNB, BSS, TBS, AFP (via Khaleej Times), PTI (via Daily Excelsior) and tob.news; and one Narinjara item, of which only the headline could be retrieved.
  - Not opened: Jagonews24 English returned HTTP 403 on every attempt. Its coverage is listed [SRC-BASE-049] but not used.
  - Not found: no BenarNews article on the incident appeared in searches. The original ISPR and BGB releases and the KNF videos were not seen. They are recorded as sources known only through reporting (`accessed_directly: false`).
- **Languages.** English only. Bangla-language coverage, including the Bangla edition of the PCJSS report if one exists, is a gap (§10).
- **Exclusions.** No operational detail. No names of the dead, the hostages, their families or other private individuals. Village-level and border-pillar references are not reproduced.

## 3. Historical background

The Accord was signed on 2 December 1997 between the government's National Committee on CHT and the PCJSS. It has four parts with 72 clauses in total:

- Part A (general): 4 clauses.
- Part B (Hill District Councils): 35 clauses.
- Part C (CHT Regional Council): 14 clauses.
- Part D (rehabilitation, amnesty and other matters): 19 clauses.

The PCJSS report itself sets out this structure [SRC-BASE-001, p.8]. The official English translation it reprints (pp.53–66) is held in the project as `CHT_Accord_1997_English_text.txt`. The Bangla text is authoritative.

For almost three decades, the two signatories have published competing accounts of implementation. The government reports aggregate clause counts. PCJSS publishes section-by-section critiques. The 2026 round has three features that make it sharper than earlier years.

1. **A new government.** The BNP government took office after the 12 February 2026 election. PCJSS acknowledges the BNP's role in the 1991–95 dialogues. It also accuses the government of failing to act and of continuing "extensive militarization" [SRC-BASE-001, pp.5–7].
2. **The September committees.** On 10 September 2026 the government formed three committees: national, executive and consultative. PCJSS argues that the executive committee's terms of reference cover terrorism, separatism, border security, and review of "the existing laws, terms and conditions of the Accord". On that reading, the committees could amount to revising the Accord [SRC-BASE-001, p.7]. The Home Minister says the committees aim at a mutually acceptable solution, and that reassessing the Accord was a BNP election pledge [SRC-BASE-002].
3. **Security incidents.** The anniversary came one day before the deadliest attack on security forces in the CHT in recent years. Prothom Alo counts 12 security personnel killed in CHT armed attacks over five years, including the four of 3 December, nine of them in attacks attributed to the KNF [SRC-BASE-034].

The KNF first appeared publicly on Facebook in 2022. Its armed wing is called the Kuki-Chin National Army (KNA) [SRC-BASE-031, SRC-BASE-052].

- It has claimed to represent six communities. Leaders of the other five communities have denied any connection with it [SRC-BASE-034].
- Talks with a Peace Establishment Committee in 2023–24 ended after bank robberies in Ruma and Thanchi in April 2024, which law enforcement attributed to the KNF [SRC-BASE-026, SRC-BASE-031].
- Police data reported in December 2026 show 30 cases filed against the KNF over five years, with charge sheets in only four. At least 199 people have been arrested on suspicion of KNF links, and about 76 remain in custody [SRC-BASE-034].

Those detainees are central to the hostage demands in Case B.

## 4. Detailed findings

### 4A. Case file A: the implementation dispute

#### 4A.1 The PCJSS report (SRC-BASE-001)

**Identification.**
- Title: *A Brief Report on Implementation of the CHT Accord, Signed in 1997 between The Government of Bangladesh and the PCJSS*.
- Publisher: PCJSS Information and Publicity Department, Kalyanpur, Rangamati. The colophon gives 2 December 2026 as the date of publication and circulation.
- URL: `https://www.pcjss.org/wp-content/uploads/sites/16/2026/12/A-Brief-Report-on-Implementation-of-the-CHT-Accord-English-2-December-2026.pdf`, the address cited in the project charter.
- A10 downloaded the PDF in this run and converted it with `pdftotext`. It has 67 pages. The PDF metadata records a last modification on 26 November 2026.
- The Daily Star reports that the report was released on 29 November, "ahead of the Accord's 29th anniversary" [SRC-BASE-002]. The difference between the release date and the cover date is noted. It does not affect the content.

**Headline.** The Preface says that "two-thirds of its terms--including fundamental aspects--remain unimplemented to this day" [SRC-BASE-001, p.5] *(CLM-BASE-001)*. The English text contains no numeric tally of implemented, partially implemented and unimplemented clauses *(CLM-BASE-002)*.

**Implemented items PCJSS acknowledges** [SRC-BASE-001, p.5]:
- the CHT Regional Council Act 1998, the three Hill District Council (Amendment) Acts 1998 and the Land Dispute Resolution Commission Act 2001;
- the repatriation of refugees from India;
- the creation of the Ministry of CHT Affairs;
- the withdrawal of "101 camps out of more than 500 temporary military camps";
- some transfers of functions to the Hill District Councils;
- the PCJSS members' surrender of arms.

**Key unimplemented items PCJSS lists:**
- devolving general administration, law and order, police, land, forests and communications to the councils;
- electoral rules, voter lists and elections for the councils;
- a hill district police force;
- land-dispute resolution and rules for the Land Commission;
- cancelling leases granted to non-residents;
- withdrawing all temporary camps, including what it calls the de facto military rule of "Operation Uttoron";
- rehabilitating refugees and internally displaced people;
- priority employment for permanent residents;
- amending the CHT Regulation 1900, the Police Act 1861 and the Forest Act 1927;
- relocating Bengali settlers to the plains.

**Political complaints about 2026:**
- the appointment of a state minister from outside the CHT;
- the forced resignation on 1 June 2026 of the CHT Affairs Minister elected from Rangamati;
- the government's reconstitution of interim Hill District Councils on 20 August 2026 by appointing its own nominees;
- the bypassing of the Regional Council in flood relief;
- the 10 September committees, including the role of the military intelligence directorate (DGFI) in the executive committee's secretariat [SRC-BASE-001, pp.6–7] *(CLM-BASE-017)*.

**PCJSS demands.** PCJSS gave the Home Minister 30 points for urgent action on 30 September 2026. It asks for priority reconstitution of the Accord Implementation and Monitoring Committee, the Land Commission and the Ministry's Advisory Committee [SRC-BASE-001, p.7].

#### 4A.2 Clause-level counts computed from the tracker

`research/military-and-government/accord_provisions.json` contains 72 rows, one per clause. Each row records PCJSS's verdict and the government's position as quoted by PCJSS, in the form produced by `scripts/build_accord_tracker.py`. A10 tallied the rows with Python. For disputed rows, the government and PCJSS labels were read from the `current_status` string.

| Measure | Count |
|---|---|
| Clauses in the Accord | 72 (A 4, B 35, C 14, D 19) |
| Clauses PCJSS discusses individually | 44 |
| Clauses not separately assessed (`not_assessed`) | 28 (B 19, C 8, D 1) |
| Clauses where both sides agree, all "implemented" | 4 (B.4(d), D.12, D.13, D.19) |
| Clauses where the two assessments differ | 39 |
| Unclear | 1 (D.7: government says "under implementation"; no PCJSS verdict parsed) |

**PCJSS's own verdicts (44 clauses discussed):**

| PCJSS label | Count | Share of 44 |
|---|---|---|
| not implemented | 23 | 52% |
| partially implemented | 11 | 25% |
| implemented | 4 | 9% |
| not implemented / partially (mixed sub-clauses) | 2 | 5% |
| inadequately implemented | 2 | 5% |
| not fully implemented | 1 | 2% |
| unclear | 1 | 2% |

**Government position as quoted by PCJSS (same 44 clauses):**

| Government label (as quoted) | Count | Share of 44 |
|---|---|---|
| implemented | 29 | 66% |
| under implementation | 7 | 16% |
| partially implemented | 6 | 14% |
| implemented / under implementation (mixed) | 1 | 2% |
| unclear | 1 | 2% |

**By part, PCJSS's verdicts:**
- Part A (4 discussed): 2 not implemented, 1 partially, 1 not fully implemented.
- Part B (16 discussed): 10 not implemented, 5 partially, 1 implemented.
- Part C (6 discussed): 3 not implemented, 3 partially.
- Part D (18 discussed): 8 not implemented, 3 implemented, 2 mixed, 2 inadequately implemented, 2 partially, 1 unclear.

**How to read these counts** *(CLM-BASE-003, -004, -006, -010)*:

1. **They are A10's arithmetic, not PCJSS's.** The parser takes the first attributed sentence of each section, and A04 overrode two readings by hand. Some labels may be wrong.
2. **The government column is secondary evidence.** It is the government's position *as PCJSS quotes it*. Under condition DA1-2 it must stay labelled that way until a government clause-level document is found.
3. **Even on its own quoted words, the government does not rate every discussed clause "implemented".** It rates 7 "under implementation" and 6 "partially implemented". Together these are about 30% of the 44. That is broadly consistent in direction with the government's own aggregate: 7 of 72 not yet fully implemented.
4. **The 28 clauses PCJSS does not discuss separately** are mostly Part B and C amendments to the council Acts. PCJSS treats these as incorporated into legislation. The government's aggregate presumably counts them as implemented, but no source shows this.

**Does the arithmetic support "two-thirds"?** Of the 44 clauses PCJSS discusses, 39 (89%) carry a PCJSS label other than "implemented", if the "unclear" row is counted with them. Across all 72 clauses, those 39 are 54%, because 28 clauses are not discussed. Two-thirds of 72 is 48 clauses. The report's "two-thirds" is therefore a weighted, qualitative judgement ("including fundamental aspects") rather than a clause count. A10 found no figure in the report that adds up to it *(interpretation)*.

#### 4A.3 The government's figure from direct government or state-media sources

Condition DA1-2 requires the government's position to come from government sources directly. Three items meet it, all as reported by media; no government document was opened.

| Date | Speaker / forum | Figure | Source |
|---|---|---|---|
| 28 Apr 2026 (reported 29 Apr) | Secretary, Ministry of CHT Affairs, at UNPFII 25th session, New York | 65 fully implemented, 3 partially, 4 under implementation | BSS [SRC-BASE-004] |
| 10 Sep 2026 | Minister Sa Ching Prue, reply in Parliament to a Jamaat MP | "Of the 72 clauses ... 65 have been fully implemented at different times" | UNB [SRC-BASE-003] |
| 28 Nov 2026 | Paper at a regional dialogue, Chattogram | 65 of 72 fully implemented | Daily Star [SRC-BASE-002] |

The UNB report records the minister's statement that implementation involves several ministries and that work on the remaining provisions continues. It gives no list of which seven clauses are outstanding *(CLM-BASE-007, -008)*. No source in this run identifies those seven clauses. This is the single most useful missing document for comparing the two positions (§9).

The Ministry's anniversary seminar on 2 December was titled "From Identity Politics to an Inclusive State: Relevance of Bangladeshi Nationalism in Resolving the CHT Crisis". According to BSS, it did not restate implementation percentages. The minister said instead that "the greatest achievement is that the people are all Bangladeshis", credited President Ziaur Rahman's "We are all Bangladeshis" declaration, and cited income-tax exemption for 51 ethnic communities [SRC-BASE-009] *(CLM-BASE-022)*. This framing by national identity differs from the PCJSS framing in "tribe-inhabited region" terms (Accord A.1). It is significant in its own right: the two signatories now describe the region's political subject differently.

#### 4A.4 Other figures in circulation

- **PCJSS (MN Larma faction), 30 November 2026, Khagrachhari:** 25 clauses fully implemented, 18 partially, 29 "still awaiting implementation". The faction rejected the government's 65-of-72 claim, accused it of "deception" and made an eight-point demand [SRC-BASE-006] *(CLM-BASE-014, -015)*. These numbers add up to 72. They are the closest thing in the public record to a full PCJSS-side clause tally. They come from a breakaway organisation, not from the Santu Larma-led PCJSS that issued SRC-BASE-001. Treating them as "the PCJSS figure" would merge two organisations (see the ORG stream).
- **Part-level figures reported by the Daily Star:** Hill District Councils, of 35 provisions, 16 fully, 4 partially and 15 not implemented; Regional Council, of 14 provisions, 4 fully, 6 partially and 4 not implemented [SRC-BASE-002]. These figures are not in the English PDF. They differ from A10's tracker counts and their origin is unknown *(CLM-BASE-005; low confidence)*. *(A11 audit note, 2026-12-12: the figures appear in PCJSS's separate 'Supplementary' statement of 2 December 2026 on pcjss.org [SRC-ORG-002], opened by A03 and re-opened by A11. Their origin is PCJSS. Original text retained.)*
- **Other PCJSS claims reported by the Daily Star:** the Land Commission has not resolved a single dispute; 9,780 India-returnee refugee families have yet to recover their land; 90,208 internally displaced families identified in 2000 have seen no land restoration [SRC-BASE-002] *(CLM-BASE-019)*.

#### 4A.5 Anniversary statements of 2 December 2026

| Actor | Event | Position | Source |
|---|---|---|---|
| PCJSS (Bandarban district committee) with a Regional Council member as chief guest | Rally and discussion, Bandarban | Full implementation "remained pending even 29 years after its signing"; Regional Council bypassed | [SRC-BASE-008] |
| PCJSS and Bangladesh Adivasi Forum, with speakers from Gono Forum, Nagorik Oikya, CPB, BASAD, ALRD, Naripokkho and others | Discussion, Dhaka | Four demands: cancel the three committees; form the monitoring committee; withdraw the non-Indigenous state minister; time-bound plan | [SRC-BASE-007] |
| Bandarban Hill District Council | Separate rally | Not reported in detail | [SRC-BASE-008] |
| Ministry of CHT Affairs | Seminar, Dhaka | Bangladeshi nationalism, development, tax exemption; no implementation figures | [SRC-BASE-009] |
| PCJSS (MN Larma) | Press conference, 30 Nov, Khagrachhari | 25/18/29; eight-point demand | [SRC-BASE-006] |

No anniversary message from the President or Prime Minister was found for 2026, although such messages were issued in earlier years *(CLM-BASE-023)*. Prothom Alo's report on the monitoring committee was found only as a search listing and returned 404 when opened, so it is not used.

#### 4A.6 Positions of UPDF, Bengali organisations and others

- **UPDF.** No 2026 UPDF statement on the anniversary or on implementation was found *(CLM-BASE-024)*. This matters because UPDF has historically rejected the Accord as insufficient. The gap is recorded, not filled from memory.
- **Bengali residents' and settler organisations.** No December 2026 statement was found *(CLM-BASE-025)*. The most recent such statement read directly is from 2 December 2024. A "CHT Citizens' Forum" roundtable then demanded amendment of Accord provisions it considers unconstitutional and discriminatory. One speaker said "No agreement or law can supersede the constitution" [SRC-BASE-010]. Whether that forum represents Bengali residents is not stated in the source. This is a significant gap under DA1-3 and should go to the ORG and COMM streams.
- **Parliamentary context.** The Home Minister's written reply of 11 November 2026 framed the CHT through security statistics: 372 attacks over five years, 194 of them on Bengali people, 81 on ethnic minority communities and 97 on security forces, with 316 killed [SRC-BASE-048] *(CLM-BASE-026)*. These are government figures and have not been independently verified.

### 4B. Case file B: the Hatichhara Para incident, 3 December 2026

#### 4B.1 What the evidence establishes

| Element | Finding | Status |
|---|---|---|
| Date | Thursday 3 December 2026, afternoon. bdnews24 reports ISPR giving about 4pm, and contact with the convoy was lost after 3pm [SRC-BASE-013] | corroborated |
| Activity | Army and BGB personnel escorting fuel and supplies for the army-supervised border road project | corroborated [SRC-BASE-014, SRC-BASE-026, SRC-BASE-013] |
| General area | Hatichhara area near the Bangladesh–India–Myanmar tri-junction, on the Rangamati–Bandarban district border | corroborated |
| Precise upazila | Disputed: Ruma (Bandarban), Bilaichhari (Rangamati), "Dhupani Chhara", "Betchhari" | contested *(CLM-BASE-030)* |
| Dead | 4 security personnel: 1 Army corporal (3 Dec) and 3 BGB members (recovered 4 Dec morning) | corroborated *(CLM-BASE-028)* |
| Missing / captive | Initially 6 (4 BGB members and 2 civilian drivers); from 4 Dec, 3 (1 BGB member and 2 civilian drivers) | corroborated *(CLM-BASE-029)* |
| Captives' status at cut-off | Held. Community negotiators said on 8 Dec that all three were alive; not confirmed by authorities | reported *(CLM-BASE-059)* |
| Perpetrators | Officially attributed to the KNF. KNF circulated captive videos and conditions but no statement on the attack. UPDF and Arakan Army involvement alleged by anonymous sources only | disputed_attribution *(CLM-BASE-032 to -035, -041)* |

**The location discrepancy.** The location problem comes partly from administrative geography. A BGB-derived report notes that Bilaichhari is administratively part of Rangamati district, but parts of it fall under security commands based in Bandarban's Ruma upazila [SRC-BASE-019]. An ISPR statement framed from the Ruma command's perspective would therefore name Bandarban. A district-administration account would name Rangamati. A local union chairman told Prothom Alo that the area lies on the Bandarban–Rangamati border within "Dhupanichhara" [SRC-BASE-012]. This explanation is plausible but unconfirmed *(CLM-BASE-031)*. For the events file, A10 uses `LOC-BD-RAN` (the administrative district given by most reports after 4 December) and records the dispute.

#### 4B.2 Time-stamped account log

Each row is one outlet's account, in order of publication time as shown on the page. Time zones are usually not stated and are assumed to be Bangladesh time. "Derivative" means the report relies on an ISPR or BGB release and adds no independent element on that point. Unit numbers given in reports are not reproduced.

| # | Published | Outlet [source] | Location given | Units | Dead | Missing | Attribution and its basis | Independence |
|---|---|---|---|---|---|---|---|---|
| 1 | 3 Dec 16:57 | Financial Express [SRC-BASE-011] | Hatichhara Para, Bandarban | Army, BGB | 1 Army | 6 (4 BGB, 2 local residents) | KNF; ISPR release cited for the rest | derivative (ISPR) |
| 2 | 3 Dec 16:58 (updated) | Prothom Alo [SRC-BASE-012] | Hatichhara border area, **Ruma upazila, Bandarban**; union chairman: Dhupanichhara on the district border | Army | 1 Army | 4 BGB, 2 drivers | KNF, per ISPR | derivative (ISPR), plus local source on location |
| 3 | 3 Dec 22:37 | UNB [SRC-BASE-014] | Hatichhara border area, Bandarban, near tri-junction | Army engineer construction unit, BGB | 1 Army corporal | 6 (4 BGB, 2 drivers) | ISPR "confirmed the incident"; **joint KNF–UPDF group of ~25 led by a named KNF commander, and Arakan Army members**, per unnamed military intelligence sources | derivative (ISPR) for facts; anonymous for attribution |
| 4 | 3 Dec 23:05 | TBS [SRC-BASE-015] | Hatichhara, Bandarban | Army, BGB | 1 Army corporal | 4 BGB, 2 drivers | ISPR for casualties; BGB media wing; UPDF and Arakan Army link per "local sources" | derivative (ISPR/BGB) |
| 5 | 3 Dec 23:33 (upd. 4 Dec 12:15) | bdnews24 [SRC-BASE-013] | **Dhupani Chhara, near Bandarban–Rangamati border** (per ISPR), about 4pm | Army, BGB | 1 Army | 6 (4 BGB, 2 civilians) | Headline: **KNF and UPDF**, attributed to ISPR | derivative (ISPR); BGB officials on convoy |
| 6 | 4 Dec 05:47 | FE / bdnews24 [SRC-BASE-017] | Hatichhara Para border area, Bandarban | Army, BGB | 1 Army + 3 BGB bodies | 1 BGB, 2 civilians | KNF (headline); BGB HQ morning statement | derivative (BGB) |
| 7 | 4 Dec 11:03 | Dhaka Tribune [SRC-BASE-018] | Hatichhara, Bandarban, near tri-junction | Army, BGB | 1 Army, 3 BGB | 1 BGB, 2 drivers | Headline "KNF-UPDF ambush"; **"according to intelligence sources"**; Arakan Army also "allegedly" involved | derivative (BGB) for facts; anonymous for attribution |
| 8 | 4 Dec 11:27 | FE / bdnews24 [SRC-BASE-019] | Hatichhara Para, **Bilaichhari** (administratively Rangamati) | BGB, Army | 3 BGB named by BGB at 3pm; 1 Army | 1 BGB; 2 drivers | KNF, apparently per BGB officials | derivative (BGB) |
| 9 | 4 Dec 13:23 (FE) / 18:58 (bdnews24) | bdnews24 [SRC-BASE-021]; FE copy [SRC-BASE-022] | Hatichhara, **Rangamati** | BGB, Army | 4 | 1 BGB, 2 drivers; **one driver reported gravely wounded** | BGB DG: KNF/KNA "or whoever" involved | partially independent (on-site briefing) |
| 10 | 4 Dec 15:43 | FE / bdnews24 [SRC-BASE-023] | Bilaichhari, Rangamati | BGB | 1 Army, 3 BGB | 3 shown in KNF video | KNF video; BGB: "unconfirmed sources" | partially independent |
| 11 | 4 Dec 16:21 | UNB [SRC-BASE-027] | Hatichhara border area, Bandarban | — | — | 1 BGB, 2 drivers | "KNF and UPDF" (no attribution) | derivative |
| 12 | 4 Dec 18:05 | FE / bdnews24 [SRC-BASE-024] | Hatichhara Para, Bilaichhari, Rangamati | BGB | 3 BGB | 1 BGB, 2 drivers | KNF; manner of death per one anonymous autopsy-team member | partially independent |
| 13 | 4 Dec 19:30 | Prothom Alo [SRC-BASE-025] | Hatichhara Para, Bandarban–Rangamati border | Army, BGB | 4 | 1 BGB, 2 drivers | BGB DG: pre-planned; outside help possible; AA informally contacted | partially independent (press conference) |
| 14 | 4 Dec 21:20 | Prothom Alo [SRC-BASE-026] | Hati Chhara Para, Bandarban–Rangamati border | Army, BGB | 4 | 1 BGB, 2 drivers | KNF; ISPR (Army) and BGB | derivative for figures; own photo/video description |
| 15 | 5 Dec 04:42 | Prothom Alo [SRC-BASE-030] | **Ruma upazila, Bandarban** | Army, BGB | 4 | 1 BGB, 2 drivers | KNF; ISPR, BGB | derivative |
| 16 | 5 Dec 10:23 | FE / bdnews24 [SRC-BASE-028] | Belaichhari, Rangamati | Army, BGB | 4 | 1 BGB, 2 drivers abducted | Home Minister: KNF; "two countries" support | official statement |
| 17 | 5 Dec 14:00 | bdnews24 [SRC-BASE-029] | Belaichhari, Rangamati | Army, BGB | 4 | 3 | KNF, inferred from video and recent activity; no formal attribution cited | partially independent |
| 18 | 6 Dec 04:28 IST | PTI / Daily Excelsior [SRC-BASE-033] | CHT | — | 4 | 3 | KNF conditions from video; AA denies training or arming KNF | partially independent (foreign wire) |
| 19 | 6 Dec 15:21 | Prothom Alo [SRC-BASE-034] | **Border area between Bandarban and Rangamati** | Army, BGB | 4 | 1 BGB, 2 drivers | KNF per BGB and unconfirmed sources; Home Minister: two countries | independent (police data) |
| 20 | 6 Dec 17:31 | Financial Express [SRC-BASE-035] | Hatichhara Para, Bilaichhari, Rangamati | BGB | 4 | 3 | "KNF claimed responsibility" (no claim quoted) | partially independent |
| 21 | 6 Dec 18:04 (upd.) | Daily Star [SRC-BASE-036] | Hatichhara Para, **Bilaichhari upazila, Rangamati**, bordering Bandarban | Army, BGB | 4 | 3 | KNF "blamed"; video on a page purportedly run by KNA | independent |
| 22 | 7 Dec 09:58 | AFP / Khaleej Times [SRC-BASE-039] | CHT, road construction area | "soldiers" | 4 "soldiers" | 3 | BGB statement; Home Minister via BSS | partially independent (foreign wire) |
| 23 | 7 Dec 21:47 (upd.) | Daily Star [SRC-BASE-043] | Bilaichhari, Rangamati | Army, BGB | 4 | 3, "believed" taken to Myanmar | Anonymous security official: AA support and a section of UPDF helped; State Minister for Foreign Affairs: two countries | partially independent; anonymous allegation |
| 24 | 8 Dec 01:37 | bdnews24 [SRC-BASE-046] | **Betchhari, Bilaichhari** | Army, BGB | 4 | 3 | — | independent |
| 25 | 9 Dec 10:14 (after cut-off) | Daily Star [SRC-BASE-047] | Hatichhara border area, Bilaichhari | — | 4 | 3, reported alive | Bawm negotiators | independent |

Not opened: Jagonews24 English (HTTP 403) [SRC-BASE-049]. Not found: BenarNews. Original ISPR and BGB releases not located [SRC-BASE-016, SRC-BASE-020].

#### 4B.3 Account comparison

| Point | Where accounts agree | Where they disagree | Assessment |
|---|---|---|---|
| Date and time | Thursday 3 Dec, afternoon | Dhaka Tribune background piece says "Friday" [SRC-BASE-005] | Thursday is corroborated; "Friday" is an error |
| Upazila / district | Near the tri-junction on the Rangamati–Bandarban border | Ruma/Bandarban (ISPR via Prothom Alo, TBS, UNB, Dhaka Tribune) vs Bilaichhari/Rangamati (BGB-derived, Daily Star, bdnews24 later); "Dhupani Chhara" (ISPR via bdnews24); "Betchhari" (bdnews24, 8 Dec) | Contested at upazila level. The difference between security-command areas and administrative boundaries is a plausible reconciliation |
| Army dead | 1 corporal | None | Corroborated |
| BGB dead | 3, bodies recovered 4 Dec | Early reports listed all 4 BGB as missing | Corroborated (the sequence explains the early figures) |
| Total dead | 4 security personnel | AFP calls all four "soldiers" | Corroborated; wire wording imprecise |
| Missing | 6, then 3 (1 BGB, 2 drivers) | — | Corroborated |
| Condition of drivers | Video (4 Dec) and negotiators (8 Dec) indicate all three alive | An early bdnews24 report of the DG briefing said one driver was gravely wounded | The early account is superseded but unexplained |
| Attackers named by officials | KNF (ISPR, BGB, Home Minister) | bdnews24 headline attributes "KNF, UPDF" to ISPR; others report ISPR naming only KNF | KNF attribution is official, repeated, not independently verified. UPDF naming by ISPR is contested |
| UPDF role | — | Alleged by anonymous intelligence, security or local sources; no UPDF response found | Unverified allegation |
| Arakan Army role | BGB DG says BGB contacted AA informally for information | Anonymous sources allege AA members took part or supported; AA earlier denied KNF links (2025) | Unverified allegation |
| Foreign state support | — | Home Minister and State Minister for Foreign Affairs: "two countries", unnamed | Statement verified; content unverified |
| Size and leadership of attacking group | — | ~25 members under a named KNF commander, per intelligence sources only | Unverified; not reproduced |
| Manner of BGB deaths | — | One anonymous autopsy source | Unverified |
| KNF claim | KNF circulated captive video and conditions | FE says KNF "claimed responsibility"; others say no KNF statement on the attack | No KNF claim for the attack located |
| Captives' location | — | "Believed" taken to Myanmar (anonymous security source) | Unverified |

#### 4B.4 The KNF's response

No KNF statement explaining or claiming the 3 December attack was found *(CLM-BASE-041)*. The KNF's documented communications, as reported, are these:

1. **4 December.** A video appeared on a Facebook page purportedly run by the KNA, showing the BGB member and two drivers alive and handcuffed [SRC-BASE-023, SRC-BASE-036]. BGB said the footage came from an unverified source and was being verified [SRC-BASE-031]. A10 did not view it.
2. **5 December.** A further video message set conditions for release [SRC-BASE-033, SRC-BASE-035, SRC-BASE-044]. PTI lists three:
   - release of Bawm community members detained in operations against the group;
   - acceptance of the KNF's earlier conditions leading to a bilateral settlement;
   - no ransom or money.

   Bangladeshi outlets refer to four conditions. The Dhaka Tribune reports a demand for the release of 76 detained Bawm people [SRC-BASE-044]. The difference in the number of conditions is unresolved. Bandarban's Deputy Commissioner said the demands were being discussed with higher authorities [SRC-BASE-044]. The Home Minister declined to disclose them [SRC-BASE-045].

#### 4B.5 The Bawm community's statement

The Bawm Social Council held an emergency meeting in Bandarban town at 3pm on Monday 7 December. More than 100 leaders from Ruma, Rowangchhari and Bandarban Sadar attended [SRC-BASE-044]. Three independent outlets report the outcome [SRC-BASE-040, SRC-BASE-041, SRC-BASE-044] *(CLM-BASE-051)*. The Financial Express carried the bdnews24 version under the headline "Bawm community rejects responsibility for KNF, demand hostages' release". Only its headline could be retrieved [SRC-BASE-042]. The meeting:

- decided that the Bawm community would not take responsibility for KNF activities;
- condemned the attack on security forces;
- demanded the unconditional release of the three hostages by Tuesday (8 December): "We have one demand: the three hostages must be released unconditionally by [Tuesday]" [SRC-BASE-041];
- affirmed loyalty to the state: "We, the Bom community, have full faith and confidence in Bangladesh's independence and sovereignty. We are Bangladeshis" [SRC-BASE-044];
- formed a four-member committee headed by the Council president to contact the KNF;
- planned a statement and a human chain, and warned of protests against the KNF if the hostages were not freed.

Leaders also said that ordinary Bawm people had faced harassment and criminal cases after the 2023–2025 violence and should not be blamed [SRC-BASE-041]. A bdnews24 feature records fear in the community, the possible postponement of a community youth jubilee and fewer Bawm vendors at the Ruma market [SRC-BASE-046]. This statement is the clearest evidence in the file that an armed group's claim to speak for a community is rejected by that community's own institutions. That is relevant to the methodology rule against treating armed groups as community voices.

By 8 December the committee had reached KNF members several times and reported all three captives alive. Another round of talks was planned for 9 December [SRC-BASE-047].

#### 4B.6 Political parties and other organisations

| Actor | Date | Position | Source |
|---|---|---|---|
| Jamaat-e-Islami (Secretary General; Ameer) | 4 Dec | Attack "extremely alarming", a threat to "independence, sovereignty and territorial integrity"; demanded all-out rescue and action against "KNF militants" | [SRC-BASE-027] |
| National Citizen Party (NCP) | 4 Dec | Deep anger and concern; demanded rescue and justice | [SRC-BASE-027] |
| Jatiya Chhatra Shakti (NCP student wing), Dhaka University | 5 Dec | Protest and symbolic funeral; demanded zero tolerance and more troops; leaders alleged cross-border activity from Myanmar and India and an Awami League plan to destabilise the country (unverified) | [SRC-BASE-032] |
| Bangladesh Samajtantrik Dal (BASAD) | ~4–5 Dec | Condemned the killings; called for full Accord implementation | search summary only; not opened, not registered as a source |
| Bandarban Hill District Council | 7 Dec | Condemned the attack; called for safe rescue and coordinated operations | [SRC-BASE-041] |
| BNP (as a party) | — | No party statement found; government position expressed through ministers | *(CLM-BASE-050)* |
| UPDF | — | No response to the allegations found | *(CLM-BASE-035)* |
| PCJSS | — | No statement on the incident found | gap |

Student protests at Jahangirnagar University and by Chhatra Shibir at Chittagong University appeared in search listings but were not opened.

#### 4B.7 Government and security-force statements, including foreign-involvement allegations

- **BGB Director General, Maj Gen Mohammad Ashrafuzzaman Siddiqui** (4 Dec, site visit and Ruma press conference):
  - called the attack pre-planned and cowardly;
  - said those responsible "will have to pay";
  - said others may have assisted the KNF;
  - said BGB had informally contacted the Arakan Army for information;
  - said security on the border road would be strengthened [SRC-BASE-021, SRC-BASE-025] *(CLM-BASE-037, -038)*.
- **Home Minister Salahuddin Ahmed** (5 Dec, Purbachal): "We have identified several organisations and two countries supporting them." He declined to name the countries [SRC-BASE-028]. He described the attack as premeditated and vowed "proper revenge" [SRC-BASE-034]. On 6 December he announced a negotiating team and said: "We will not pay heed to calls for the withdrawal of the army" [SRC-BASE-037].
- **State Minister for Foreign Affairs** (reported 7 Dec): two countries were reportedly backing the KNF, and the government was reviewing evidence [SRC-BASE-043].
- **The Prime Minister's Defence Adviser** (6 Dec): "We'll do whatever necessary over this terrorist act" [SRC-BASE-036]. PTI quotes him saying the government "will not tolerate terrorist activities by the KNF" [SRC-BASE-033].
- **State Minister for Land and CHT Affairs** (reported 5 Dec): the strongest possible measures against threats to national security [SRC-BASE-029].
- **Army** (reported 8–9 Dec): the Army Chief visited a Bandarban camp and urged the highest alert [SRC-BASE-045]. The regional commander said the army was "aware of their whereabouts" and that a surrender offer to armed group members stood [SRC-BASE-047].

**Assessment of the foreign-involvement allegations (DA1-5).** The "two countries" remark is recorded as an `official_statement`, verified as said, in CLM-BASE-044. Its content is recorded as `unverified` with `insufficient_evidence` in CLM-BASE-045. No country was named. No documentary, forensic or independent evidence has been published. Allegations of Arakan Army support come from anonymous officials. The AA has earlier denied links with the KNF [SRC-BASE-050; SRC-BASE-033]. None of this is promoted to fact here.

#### 4B.8 The missing persons up to 8 December 2026

| Date | Status | Source |
|---|---|---|
| 3 Dec | 6 missing: 4 BGB members, 2 civilian drivers | [SRC-BASE-011, -013, -014] |
| 4 Dec morning | 3 BGB found dead; 1 BGB member and 2 drivers missing | [SRC-BASE-017, -019] |
| 4 Dec | Video shows the three alive and handcuffed; BGB verifying | [SRC-BASE-023, -031] |
| 5 Dec | KNF conditions for release | [SRC-BASE-033] |
| 6 Dec | Government negotiating team formed; BGB talks through intermediaries; the families had not been contacted and no ransom demanded | [SRC-BASE-035, -036, -037] |
| 7 Dec | Security source: "believed" moved into Myanmar; BGB demands return "alive, in good health and unharmed"; Bawm Council ultimatum | [SRC-BASE-043, -039, -041] |
| 8 Dec | Still held; Bawm negotiators reached KNF and said all three were alive; army hopeful, condition unconfirmed | [SRC-BASE-047, -044] |

No release had been reported by the cut-off.

#### 4B.9 Follow-up operations (no operational detail)

- A joint Army–BGB search and rescue operation began on 3 December and continued through the cut-off [SRC-BASE-014, SRC-BASE-026].
- Officials said military operations against armed groups would continue in parallel with the talks [SRC-BASE-045].
- The Home Minister said the army "can go to any place and in any situation for the needs of the operation" [SRC-BASE-038].
- As of 8 December, police said no criminal case had yet been filed over the killings and abductions, and one was being prepared [SRC-BASE-046] *(CLM-BASE-061)*.
- By A10's design, no information on deployments, routes or positions is recorded.

## 5. Relevant actors and institutions

Actor IDs belong to the ORG, STATE and COMM streams. This file only references them.

- **Signatories.** The Government of Bangladesh (Ministry of CHT Affairs, ACT-MOCHTA; Home Ministry) and the PCJSS (ACT-PCJSS, the Santu Larma-led organisation that issued SRC-BASE-001).
- **Other political organisations.** PCJSS (MN Larma faction), separate from ACT-PCJSS; UPDF (ACT-UPDF; named only in allegations); Jamaat-e-Islami; NCP and Jatiya Chhatra Shakti; the Bangladesh Adivasi Forum.
- **Security institutions.** The Army (ACT-ARMY) and ISPR; BGB (ACT-BGB); police.
- **Armed groups.** The KNF and its armed wing the KNA (ACT-KNF); the Arakan Army (ACT-AA; alleged only).
- **Community institutions.** The Bawm Social Council (COMM stream); the Bandarban Hill District Council (STATE stream).

## 6. Chronology

Full records are in `evidence/events/December_2026_Baseline.events.json`, which contains 16 events.

| Event ID | Date | Event |
|---|---|---|
| EVT-2026-BASE-01 | 10 Sep 2026 | Minister tells Parliament 65 of 72 clauses implemented; three CHT committees formed |
| EVT-2026-BASE-02 | 11 Nov 2026 | Home Minister's figures: 372 attacks and 316 killed over five years |
| EVT-2026-BASE-03 | 28 Nov 2026 | Regional dialogue, Chattogram, cites 65 of 72 |
| EVT-2026-BASE-04 | 29 Nov – 2 Dec 2026 | PCJSS implementation report released |
| EVT-2026-BASE-05 | 30 Nov 2026 | PCJSS (MN Larma) press conference: 25/18/29 |
| EVT-2026-BASE-06 | 2 Dec 2026 | 29th anniversary events in Bandarban and Dhaka; Ministry seminar |
| EVT-2026-BASE-07 | 3 Dec 2026 | Attack near Hatichhara; 1 Army dead, 6 missing |
| EVT-2026-BASE-08 | 4 Dec 2026 | 3 BGB bodies recovered; 3 remain missing |
| EVT-2026-BASE-09 | 4 Dec 2026 | Captive video; BGB DG press conference |
| EVT-2026-BASE-10 | 4 Dec 2026 | Jamaat and NCP statements |
| EVT-2026-BASE-11 | 5 Dec 2026 | Home Minister's "two countries" remark |
| EVT-2026-BASE-12 | 5 Dec 2026 | KNF video sets release conditions |
| EVT-2026-BASE-13 | 5 Dec 2026 | Chhatra Shakti protest, Dhaka University |
| EVT-2026-BASE-14 | 6 Dec 2026 | Government negotiating team formed; no army withdrawal |
| EVT-2026-BASE-15 | 7 Dec 2026 | Bawm Social Council emergency meeting |
| EVT-2026-BASE-16 | 8 Dec 2026 | Bawm negotiators contact KNF; captives reported alive |

## 7. Evidence and source references

- **Primary documents opened:** one, the PCJSS report [SRC-BASE-001].
- **Official statements known only through media:** ISPR [SRC-BASE-016], BGB [SRC-BASE-020] and the KNF videos [SRC-BASE-051].
- **Source structure for Case B.** Most first-day reporting is derivative of one ISPR release and BGB statements. The independent reporting is:
  - the Daily Star's own reporting [SRC-BASE-036, -043, -045, -047];
  - Prothom Alo's district reporting and police data [SRC-BASE-034, -040];
  - bdnews24's Bandarban features [SRC-BASE-046, -041];
  - the Dhaka Tribune's Bandarban correspondent [SRC-BASE-044];
  - two foreign wires (AFP, PTI), which rely on the same official statements and local media.
- **Where the independent reporting comes from.** Little of the independent reporting comes from the scene itself. Most of it consists of officials quoted on the record, community leaders and police data. No outlet reports independent access to the site beyond official visits and photographs.
- **Repeated attributions.** The KNF–UPDF–AA allegation appears in UNB, TBS, the Dhaka Tribune, bdnews24 and the Daily Star. In every case it traces back to unnamed intelligence, security or local sources. Under the independence rule it is one unverified allegation, not five.

## 8. Competing interpretations

1. **On implementation (government).** The Accord is largely implemented. The government's figure counts legislative and institutional steps, and the outstanding items are being worked on across ministries [SRC-BASE-003, SRC-BASE-004]. The September committees are a route to a mutually acceptable settlement [SRC-BASE-002].
2. **On implementation (PCJSS).** The "fundamental aspects" of the Accord are unimplemented. PCJSS means the transfer of power, land restitution, elections and camp withdrawal. Formal legislation without functional devolution does not count. The 2026 committees signal revision of the Accord and securitisation [SRC-BASE-001].
3. **On implementation (MN Larma faction).** A numeric tally (25/18/29) also rejects the government figure, and accuses the government of deception [SRC-BASE-006].
4. **On the Hatichhara attack (government and security forces).** The attack was a premeditated KNF attack, possibly with outside help, aimed at the border road and at state authority. It calls for force combined with negotiation for the hostages [SRC-BASE-025, SRC-BASE-028, SRC-BASE-045].
5. **On the Hatichhara attack (nationalist and Islamist parties and student groups).** The attack threatens sovereignty. Some of these groups allege Indian or Myanmar territory is being used, or an Awami League plot. These claims are unverified [SRC-BASE-027, SRC-BASE-032].
6. **On the Hatichhara attack (the Bawm community).** The community rejects the KNF's actions and collective blame, and fears reprisal and harassment. It is engaging the KNF to secure the hostages' release [SRC-BASE-040, SRC-BASE-041, SRC-BASE-046].
7. **On the Hatichhara attack (analysts and security personnel quoted in the press).** The suggested motives include opposition to the border road, pressure for the release of Bawm detainees, and cross-border regrouping. All are speculative [SRC-BASE-029, SRC-BASE-030, SRC-BASE-036] *(CLM-BASE-062)*.

## 9. Unresolved questions

1. Which seven clauses does the government count as not fully implemented, and what is the government's clause-level document behind the 65/3/4 figure?
2. What is the source of the part-level figures the Daily Star attributes to PCJSS (HDC 16/4/15; Regional Council 4/6/4)? Is there a Bangla edition of the report with a tally?
3. What exactly did the ISPR release of 3 December say about location and perpetrators, in particular whether it named UPDF?
4. In which upazila did the attack occur, according to the district administration or the police case once filed?
5. Has the KNF claimed or denied the attack itself? How many conditions did it set, three or four, and what are they in full?
6. Has UPDF (either faction) responded to the allegations? Has the Arakan Army or the United League of Arakan commented on the December 2026 incident?
7. What evidence, if any, underlies the "two countries" statement?
8. What happened to the three captives after 8 December 2026?
9. What are the December 2026 positions of Bengali residents' organisations and of non-Bawm communities (Mro, Khumi, Khyang, Lushai, Pankhua) whom the KNF has claimed to represent?

## 10. Research gaps

- **Bangla-language sources.** None were used. These include Prothom Alo Bangla, bdnews24 Bangla, Samakal, Kaler Kantho, Hill Voice and the CHT news blogs. This is the largest gap and almost certainly hides local detail, especially on the location question and on statements by local organisations.
- **Original official releases.** The ISPR, BGB and police releases and the parliamentary record were not located.
- **Jagonews24 English** was inaccessible (HTTP 403). **BenarNews** coverage was not found.
- **Missing organisational statements.** No UPDF, PCJSS or Bengali-organisation statement on the incident was found, and no Bengali-organisation statement on the anniversary.
- **The KNF's videos** were not viewed. A10 would not reproduce them, since they show captives.
- **Independent assessment.** No independent clause-level audit of the Accord, and no independent investigation of the incident, has been located.

## 11. Recommended follow-up assignments

- **A04 (STATE):** obtain the Ministry of CHT Affairs clause-level document and the UNPFII statement text. Populate `government_assessment` from direct sources and mark which rows remain "as quoted by PCJSS".
- **A03 (ORG):** confirm the PCJSS (MN Larma) 25/18/29 tally and PCJSS's own tally, if any. Look for UPDF statements, both factions, from December 2026. Profile the KNF's December communications.
- **A02 (COMM):** record Bawm Social Council positions and the 2022–2026 detention figures. Seek statements from the other communities the KNF has claimed to represent, and from Bengali residents' organisations.
- **A06 (MMR):** check for any AA or ULA statement on the December 2026 incident or the captives.
- **A08 (Human rights, later):** detention of Bawm people, the pace of cases (4 of 30 charge-sheeted), and civilian harm.
- **A11:** deduplicate SRC-BASE-011, -013, -017, -019, -022, -023, -024, -028 and -038, which are bdnews24 content republished by the Financial Express. Cross-check the timestamps.
- **A10 monitoring:** a dated update after 8 December on the hostages, the police case, and any KNF or UPDF statements. It should be written in `monitoring/`, never by editing this file.

## Claims register

| claim_id | statement | type | status | confidence |
|---|---|---|---|---|
| CLM-BASE-001 | PCJSS's report dated 2 December 2026 states that two-thirds of the Accord's terms, including fundamental aspects, remain unimplemented. | official_statement | verified | high |
| CLM-BASE-002 | The PCJSS report does not give a numeric count of implemented, partially implemented and unimplemented clauses; its headline figure is the proportion 'two-thirds'. | fact | verified | medium |
| CLM-BASE-003 | Of the 72 Accord clauses, the PCJSS report discusses 44 individually and does not separately assess 28 (A10 count from accord_provisions.json). | fact | verified | high |
| CLM-BASE-004 | In PCJSS's own clause-level verdicts (A10 count from the tracker), of the 44 clauses discussed PCJSS rates 23 not implemented, 11 partially implemented, 4 implemented, 2 not implemented/partially (mixed sub-clauses), 2 inadequately implemented, 1 not fully implemented and 1 unclear. | interpretation | reported | medium |
| CLM-BASE-005 | The Daily Star attributes to PCJSS part-level counts: of 35 Hill District Council provisions, 16 fully, 4 partially and 15 not implemented; of 14 Regional Council provisions, 4 fully, 6 partially and 4 not implemented. | official_statement | reported | low |
| CLM-BASE-006 | The government position on each clause, as quoted in the PCJSS report, is (A10 count of 44 discussed clauses): 29 implemented, 7 under implementation, 6 partially implemented, 1 mixed and 1 unclear. | official_statement | reported | low |
| CLM-BASE-007 | On 10 September 2026 the Minister for CHT Affairs, Sa Ching Prue, told Parliament that 65 of the Accord's 72 clauses had been fully implemented at different times. | official_statement | corroborated | high |
| CLM-BASE-008 | At the 25th session of the UN Permanent Forum on Indigenous Issues (April 2026), the Secretary of the Ministry of CHT Affairs stated that 65 clauses were fully implemented, 3 partially and 4 under implementation. | official_statement | reported | medium |
| CLM-BASE-009 | The government's claim that 65 of 72 clauses are fully implemented has not been independently verified; no independent clause-level audit was located. | fact | unverified | medium |
| CLM-BASE-010 | The government and PCJSS assessments differ on at least 39 of the 44 clauses PCJSS discusses; they agree on 4 (B.4(d), D.12, D.13, D.19), all rated implemented. | interpretation | reported | medium |
| CLM-BASE-011 | The two sets of figures are not interchangeable: the government counts 72 clauses as units with 'fully implemented' as the label, while PCJSS judges implementation by whether functions, powers and outcomes (e.g. land restitution, elections, camp withdrawal) have been delivered. | interpretation | reported | medium |
| CLM-BASE-012 | A paper presented at a regional dialogue in Chattogram on 28 November 2026 cited the government figure of 65 of 72 provisions fully implemented. | official_statement | reported | low |
| CLM-BASE-013 | The Daily Star reports the PCJSS report was released on 29 November 2026, although the document is dated 2 December 2026. | fact | reported | low |
| CLM-BASE-014 | PCJSS (MN Larma faction), at a Khagrachhari press conference on 30 November 2026, said 25 clauses were fully implemented, 18 partially and 29 awaiting implementation. | official_statement | reported | medium |
| CLM-BASE-015 | The 25/18/29 breakdown circulating in coverage is the MN Larma faction's figure, not a figure in the Santu Larma-led PCJSS's 2 December 2026 report. | interpretation | reported | medium |
| CLM-BASE-016 | The PCJSS report states that 101 of more than 500 temporary military camps have been withdrawn and calls 'Operation Uttoron' de facto military rule. | official_statement | verified | high |
| CLM-BASE-017 | The PCJSS report objects to three CHT committees formed on 10 September 2026 (national, executive, consultative), arguing that the executive committee's terms of reference frame the CHT as a security, terrorism and separatism issue and open the Accord to revision. | official_statement | verified | high |
| CLM-BASE-018 | Home Minister Salahuddin Ahmed said the committees aim at a mutually acceptable solution and that reassessing the Accord was a BNP election pledge. | official_statement | reported | medium |
| CLM-BASE-019 | PCJSS states the Land Dispute Resolution Commission has not resolved a single land dispute. | official_statement | reported | medium |
| CLM-BASE-020 | On the 29th anniversary (2 December 2026) PCJSS held a rally in Bandarban at which speakers said full implementation remained pending and the Regional Council was being bypassed. | fact | reported | medium |
| CLM-BASE-021 | A Dhaka discussion on 2 December 2026 organised by PCJSS and the Bangladesh Adivasi Forum adopted four demands, including cancelling the three September committees, reconstituting the Accord Implementation Monitoring Committee, removing the non-Indigenous state minister, and a time-bound implementation plan. | official_statement | reported | medium |
| CLM-BASE-022 | The Ministry of CHT Affairs marked the anniversary with a Dhaka seminar on 'Bangladeshi nationalism' at which the minister said the greatest achievement is that all are Bangladeshis; BSS reported no implementation percentages from it. | official_statement | reported | medium |
| CLM-BASE-023 | No anniversary message from the President or Prime Minister for 2 December 2026 was located in this run. | fact | unverified | insufficient_evidence |
| CLM-BASE-024 | No UPDF statement on the 2026 anniversary or the implementation dispute was located in this run. | fact | unverified | insufficient_evidence |
| CLM-BASE-025 | No December 2026 statement by a Bengali residents' or settler organisation on the Accord was located; the latest directly read is a December 2024 CHT citizens' forum demand to amend provisions it considers unconstitutional. | fact | reported | low |
| CLM-BASE-026 | On 11 November 2026 the Home Minister told Parliament that over five years armed groups carried out 372 attacks in the CHT, killing 316 people (308 civilians, 8 security personnel). | official_statement | reported | medium |
| CLM-BASE-027 | On Thursday 3 December 2026, personnel of the Army and BGB escorting supplies for a border road construction project came under armed attack in the Hatichhara area near the Bangladesh-India-Myanmar tri-junction. | fact | corroborated | high |
| CLM-BASE-028 | Four security personnel were killed: one Army corporal (reported 3 Dec) and three BGB members (bodies recovered on the morning of 4 Dec). | fact | corroborated | high |
| CLM-BASE-029 | Initial reports on 3 December gave one killed and six missing (four BGB members and two civilian drivers); after 4 December, three remained missing (one BGB member and two civilian drivers). | fact | corroborated | high |
| CLM-BASE-030 | The location is reported inconsistently: ISPR-derived reports place it in Ruma upazila, Bandarban, or at 'Dhupani Chhara' near the Bandarban-Rangamati border; BGB-derived and later reports place it in Bilaichhari upazila, Rangamati; one report names 'Betchhari, Bilaichhari'. | fact | contested | high |
| CLM-BASE-031 | A BGB-derived report explains the discrepancy: Bilaichhari is administratively part of Rangamati, but parts of it fall under security commands based in Bandarban's Ruma. | interpretation | reported | medium |
| CLM-BASE-032 | ISPR attributed the exchange of fire to the Kuki-Chin National Front (KNF), as reported by derivative outlets. | official_statement | reported | medium |
| CLM-BASE-033 | bdnews24 reports that ISPR named both KNF and UPDF members; other ISPR-derived reports mention only KNF. | official_statement | contested | low |
| CLM-BASE-034 | Allegations that a joint KNF-UPDF group of about 25 carried out the attack, and that Arakan Army members were involved, come from unnamed intelligence, security or local sources; they are unverified. | allegation | unverified | low |
| CLM-BASE-035 | No UPDF response to the allegation of involvement was located up to 8 December 2026. | fact | unverified | insufficient_evidence |
| CLM-BASE-036 | The Arakan Army had earlier (reported August 2025) rejected Bangladeshi army allegations of KNF-AA links; no AA response specific to the December 2026 incident was located. | official_statement | reported | low |
| CLM-BASE-037 | The BGB Director General said the attack was pre-planned, that others may have assisted the KNF, and that BGB had informally contacted the Arakan Army for information. | official_statement | corroborated | high |
| CLM-BASE-038 | The BGB Director General vowed that those responsible 'will have to pay' and that appropriate action would be taken against the KNF or whoever was involved. | official_statement | corroborated | high |
| CLM-BASE-039 | On 4 December a video circulated on a Facebook page purportedly run by the KNF's armed wing showing the three missing persons alive and handcuffed; BGB said the footage came from an unverified source and was being verified. | fact | corroborated | medium |
| CLM-BASE-040 | In a further video message (reported 5 December), the KNF set conditions for releasing the hostages, including release of detained Bawm community members and bilateral talks, and said it would not accept money; reports variously count three or four conditions. | official_statement | reported | medium |
| CLM-BASE-041 | The KNF has not, in any source located, issued a statement explaining the 3 December attack itself; its communications concern the captives and conditions. | fact | reported | low |
| CLM-BASE-042 | An early bdnews24 report of the BGB DG's briefing said one civilian driver had been shot and was unlikely to survive; later reports and the video indicate all three captives were alive. | fact | contested | medium |
| CLM-BASE-043 | An anonymous member of the autopsy team told bdnews24 that the three BGB members' bodies showed sharp-weapon and gunshot injuries; no official medical statement was located. | allegation | unverified | low |
| CLM-BASE-044 | Home Minister Salahuddin Ahmed said on 5 December that authorities had identified several organisations and two countries supporting the KNF, without naming them or citing evidence. | official_statement | verified | high |
| CLM-BASE-045 | The content of the Home Minister's 'two countries' allegation is unverified: no documentary or independent evidence has been published, and the countries are unnamed. | allegation | unverified | insufficient_evidence |
| CLM-BASE-046 | The State Minister for Foreign Affairs said two countries were reportedly backing the KNF and that the government was reviewing evidence. | official_statement | reported | medium |
| CLM-BASE-047 | The Home Minister described the attack as premeditated and vowed 'proper revenge'. | official_statement | corroborated | high |
| CLM-BASE-048 | Jamaat-e-Islami's Secretary General called the attack extremely alarming and a threat to sovereignty and demanded rescue of the missing; NCP expressed anger and demanded rescue and justice. | official_statement | reported | medium |
| CLM-BASE-049 | NCP's student wing Jatiya Chhatra Shakti held a protest at Dhaka University on 5 December; its leaders alleged cross-border activity from Myanmar and India and an Awami League destabilisation plan. | allegation | unverified | low |
| CLM-BASE-050 | No BNP party statement (as distinct from government statements) on the attack was located; the BNP-led government's position was expressed through ministers. | fact | unverified | insufficient_evidence |
| CLM-BASE-051 | The Bawm Social Council, at an emergency meeting in Bandarban on 7 December, decided the Bawm community would not take responsibility for KNF activities, condemned the attack, demanded unconditional release of the three hostages and formed a four-member committee to contact the KNF. | official_statement | corroborated | high |
| CLM-BASE-052 | Bawm leaders said ordinary Bawm people faced harassment and criminal cases after the 2023-2025 violence and should not be blamed for KNF actions. | official_statement | reported | medium |
| CLM-BASE-053 | Police records reported by Prothom Alo show 30 cases filed against KNF over five years, with charge sheets in only four, and at least 199 people arrested on suspicion of KNF links, about 76 in custody. | fact | reported | medium |
| CLM-BASE-054 | The Bandarban Hill District Council condemned the attack and called for the hostages' safe rescue. | official_statement | reported | medium |
| CLM-BASE-055 | The government formed a team on 6 December to negotiate with the KNF for the hostages' release; BGB said talks were under way through several channels including local intermediaries. | official_statement | corroborated | high |
| CLM-BASE-056 | BGB warned that the KNF would bear full responsibility for any harm to the captives. | official_statement | corroborated | high |
| CLM-BASE-057 | The Home Minister said the government would not heed calls to withdraw the army from the CHT. | official_statement | corroborated | high |
| CLM-BASE-058 | A security source told the Daily Star the hostages had likely been taken into Myanmar; this has not been confirmed. | allegation | unverified | low |
| CLM-BASE-059 | As of 8 December 2026 the BGB member and two civilian drivers remained in captivity; Bawm negotiators reported contact with the KNF on 8 December and said all three were alive. | fact | reported | medium |
| CLM-BASE-060 | Military operations continued alongside talks; the Army Chief visited a Bandarban camp and told troops to stay on highest alert (reported 8 December). | fact | reported | medium |
| CLM-BASE-061 | No criminal case had been filed over the 3 December killings and abductions as of the bdnews24 report of 8 December; police said one was being prepared. | fact | reported | low |
| CLM-BASE-062 | Security personnel and local representatives quoted in reports suggest opposition to border road construction may be a motive; this is speculative. | hypothesis | unverified | low |
| CLM-BASE-063 | Reports give the security-force death toll in CHT armed attacks over five years as 12 including the four of 3 December, nine of them in KNF attacks. | estimate | reported | medium |
| CLM-BASE-064 | International wire coverage (AFP, PTI) described all four dead as 'soldiers', conflating Army and BGB personnel. | fact | verified | medium |
| CLM-BASE-065 | The ISPR, BGB and police original releases on the incident were not located; all official accounts in this file are as reported by media. | fact | verified | medium |
| CLM-BASE-066 | In June 2022 the KNF claimed on Facebook a killing of three people in Bilaichhari; victims' community organisation called them innocent Tripuras; police did not confirm responsibility. | allegation | disputed_attribution | low |

## Bibliography

| source_id | author | year | title | publisher | URL |
|---|---|---|---|---|---|
| SRC-BASE-001 | Parbatya Chattagram Jana Samhati Samiti, Information and Publicity Department | 2026 | A Brief Report on Implementation of the CHT Accord (Signed in 1997 between The Government of Bangladesh and the PCJSS) | PCJSS, Kalyanpur, Rangamati | https://www.pcjss.org/wp-content/uploads/sites/16/2026/12/A-Brief-Report-on-Implementation-of-the-CHT-Accord-English-2-December-2026.pdf |
| SRC-BASE-002 | Tasneem Tayeb | 2026 | CHT peace accord: Two-thirds of provisions not fully implemented | The Daily Star | https://www.thedailystar.net/news/bangladesh/news/cht-peace-accord-two-thirds-provisions-not-fully-implemented-4338116 |
| SRC-BASE-003 | UNB | 2026 | 65 of 72 CHT Peace Accord clauses fully implemented: Minister | United News of Bangladesh | https://unb.com.bd/category/Bangladesh/65-of-72-cht-peace-accord-clauses-fully-implemented-minister/195069 |
| SRC-BASE-004 | BSS | 2026 | Bangladesh highlights CHT accord progress at UN | Bangladesh Sangbad Sangstha (state news agency) | https://www.bssnews.net/news/382538 |
| SRC-BASE-005 | Tribune Desk | 2026 | Peace remains elusive in the hills, 29 years after the Chittagong Hill Tracts Accord | Dhaka Tribune | https://www.dhakatribune.com/bangladesh/426699/peace-remains-elusive-in-the-hills-29-years-after |
| SRC-BASE-006 | TIMES Report | 2026 | 29 clauses of CHT Accord remain unimplemented after three decades: JSS | Daily Times of Bangladesh (tob.news) | https://tob.news/29-clauses-of-cht-accord-remain-unimplemented-after-three-decades-jss/ |
| SRC-BASE-007 | TIMES Report | 2026 | Greater national unity urged to implement CHT Accord on 29th anniversary | Daily Times of Bangladesh (tob.news) | https://tob.news/greater-national-unity-urged-to-implement-cht-accord-on-29th-anniversary/ |
| SRC-BASE-008 | S Bashu Das | 2026 | CHT Peace Accord anniversary marked in Bandarban | Dhaka Tribune | https://www.dhakatribune.com/bangladesh/nation/426438/cht-peace-accord-anniversary-marked-in-bandarban |
| SRC-BASE-009 | BSS | 2026 | Our greatest achievement is we are all Bangladeshis: CHT Minister | Bangladesh Sangbad Sangstha (state news agency) | https://www.bssnews.net/news/452768 |
| SRC-BASE-010 | UNB | 2024 | Amendment to CHT accord's provisions contradicting Constitution demanded | The Business Standard (UNB copy) | https://www.tbsnews.net/node/1008356 |
| SRC-BASE-011 | FE Online Desk | 2026 | Army member killed in gunfight with KNF in Bandarban; six missing | The Financial Express | https://thefinancialexpress.com.bd/national/army-member-killed-in-gunfight-with-knf-in-bandarban-six-missing |
| SRC-BASE-012 | Correspondent, Bandarban | 2026 | Army man killed in gunfight with KNF in Bandarban: ISPR | Prothom Alo English | https://en.prothomalo.com/bangladesh/crime-and-law/i32p2rm6bo |
| SRC-BASE-013 | bdnews24.com | 2026 | Soldier killed, 6 missing during exchange of fire with KNF, UPDF in Bandarban | bdnews24.com | https://bdnews24.com/bangladesh/9kkdg0i0f8 |
| SRC-BASE-014 | UNB | 2026 | Army corporal killed, six feared abducted after KNF-led ambush near border trijunction in Bandarban | United News of Bangladesh | https://unb.com.bd/category/Bangladesh/army-corporal-killed-six-feared-abducted-after-knf-led-ambush-near-border-trijunction-in-bandarban/201949 |
| SRC-BASE-015 | TBS Report | 2026 | Army corporal killed in gunfight with KNF in Bandarban, 6 missing | The Business Standard | https://www.tbsnews.net/bangladesh/army-member-killed-gunfight-knf-bandarban-6-missing-1622726 |
| SRC-BASE-016 | Inter-Services Public Relations Directorate | 2026 | ISPR press release on the exchange of fire near the Bandarban-Rangamati border, 3 December 2026 | ISPR (Bangladesh Armed Forces) | (not located) |
| SRC-BASE-017 | bdnews24.com | 2026 | Three of four missing BGB members found dead after KNF clash | The Financial Express (bdnews24 copy) | https://thefinancialexpress.com.bd/national/three-of-four-missing-bgb-members-found-dead-after-knf-clash |
| SRC-BASE-018 | S Bashu Das | 2026 | KNF-UPDF ambush in Bandarban: Bodies of 3 missing BGB members recovered | Dhaka Tribune | https://www.dhakatribune.com/bangladesh/426591/bodies-of-three-missing-bgb-members-recovered-in |
| SRC-BASE-019 | bdnews24.com | 2026 | BGB names three members found dead; one still missing after gunfight with KNF | The Financial Express (bdnews24 copy) | https://thefinancialexpress.com.bd/national/bgb-names-three-members-found-dead-one-still-missing-after-gunfight-with-knf |
| SRC-BASE-020 | Border Guard Bangladesh Headquarters | 2026 | BGB Headquarters statements of 4 December 2026 (morning, 3pm and night) | BGB | (not located) |
| SRC-BASE-021 | bdnews24.com | 2026 | We will avenge these killings, BGB chief warns KNF | bdnews24.com | https://bdnews24.com/bangladesh/klkdtnnpwm |
| SRC-BASE-022 | bdnews24.com | 2026 | We will avenge these killings, BGB chief warns KNF (republished) | The Financial Express | https://thefinancialexpress.com.bd/national/we-will-avenge-these-killings-bgb-chief-warns-knf |
| SRC-BASE-023 | bdnews24.com | 2026 | KNF releases video showing it has captured 3 missing persons | The Financial Express (bdnews24 copy) | https://thefinancialexpress.com.bd/national/knf-releases-video-showing-it-has-captured-3-missing-persons |
| SRC-BASE-024 | bdnews24.com | 2026 | BGB members were hacked, shot to death | The Financial Express (bdnews24 copy) | https://thefinancialexpress.com.bd/national/bgb-members-were-hacked-shot-to-death |
| SRC-BASE-025 | Correspondent, Bandarban | 2026 | Attack on border was pre-planned: BGB DG | Prothom Alo English | https://en.prothomalo.com/amp/story/bangladesh/local-news/zl10j6782r |
| SRC-BASE-026 | Staff Correspondent, Dhaka | 2026 | BGB vehicle bears numerous bullet marks | Prothom Alo English | https://en.prothomalo.com/amp/story/bangladesh/i645efqj8k |
| SRC-BASE-027 | UNB | 2026 | Jamaat, NCP condemn attack on security forces in Bandarban | United News of Bangladesh | https://unb.com.bd/category/Politics/jamaat-ncp-condemn-attack-on-security-forces-in-bandarban/201991 |
| SRC-BASE-028 | bdnews24.com | 2026 | Two countries supporting KNF in CHT: Home minister | The Financial Express (bdnews24 copy) | https://thefinancialexpress.com.bd/national/two-countries-supporting-knf-in-cht-home-minister |
| SRC-BASE-029 | Senior Correspondent | 2026 | Deadly hill ambush puts KNF back in spotlight as security force death toll rises | bdnews24.com | https://bdnews24.com/bangladesh/nkq7i44s2h |
| SRC-BASE-030 | Staff Correspondent & Correspondent | 2026 | Chittagong Hill Tracts: Armed attacks continue unabated | Prothom Alo English | https://en.prothomalo.com/bangladesh/local-news/ai3a22izn8 |
| SRC-BASE-031 | Special Correspondent | 2026 | KNF: How the CHT armed group has evolved over four years | Prothom Alo English | https://en.prothomalo.com/bangladesh/53yfp7efgs |
| SRC-BASE-032 | UNB | 2026 | CHT unrest: Chhatra Shakti stages protest, symbolic funeral prayer | United News of Bangladesh | https://unb.com.bd/category/Bangladesh/cht-unrest-chhatra-shakti-stages-protest-symbolic-funeral-prayer/202090 |
| SRC-BASE-033 | PTI | 2026 | Bangladeshi ethnic rebels set terms to free 3 hostages after ambush kills four security personnel | Daily Excelsior (PTI copy) | https://www.dailyexcelsior.com/bangladeshi-ethnic-rebels-set-terms-to-free-3-hostages-after-ambush-kills-four-security-personnel/ |
| SRC-BASE-034 | Sujan Ghose; Buddhajoti Chakma | 2026 | 30 cases filed against KNF, investigations completed in only four | Prothom Alo English | https://en.prothomalo.com/amp/story/bangladesh/7ro8pkgdwx |
| SRC-BASE-035 | FE Online Desk | 2026 | BGB opens talks with KNF for release of hostages | The Financial Express | https://thefinancialexpress.com.bd/national/bgb-starts-talks-with-knf-for-release-of-hostages |
| SRC-BASE-036 | Mohammad Jamil Khan; Mong Sing Hai Marma | 2026 | Efforts on to bring back the 3 taken by KNF | The Daily Star | https://www.thedailystar.net/news/crime-justice/news/efforts-bring-back-the-3-taken-knf-4353781 |
| SRC-BASE-037 | Star Online Report | 2026 | Govt forms team to negotiate with KNF for release of three hostages | The Daily Star | https://www.thedailystar.net/news/news/govt-forms-team-negotiate-knf-release-three-hostages-4354671 |
| SRC-BASE-038 | bdnews24.com | 2026 | Discussions ongoing to rescue Bandarban abductees: home minister | The Financial Express (bdnews24 copy) | https://thefinancialexpress.com.bd/national/discussions-ongoing-to-rescue-bandarban-abductees-home-minister |
| SRC-BASE-039 | AFP | 2026 | Bangladesh opens talks with banned group KNF after ambush, abductions | Khaleej Times (AFP copy) | https://www.khaleejtimes.com/world/asia/bangladesh-opens-talks-banned-group-knf-ambush-abductions |
| SRC-BASE-040 | Correspondent, Bandarban | 2026 | Bawms refuse to take responsibility for KNF actions, form committee to negotiate release of 3 hostages | Prothom Alo English | https://en.prothomalo.com/bangladesh/vj6rodw9ki |
| SRC-BASE-041 | bdnews24.com | 2026 | Bawm community rejects responsibility for KNF, demand hostages' release | bdnews24.com | https://bdnews24.com/bangladesh/b520g08x1b |
| SRC-BASE-042 | bdnews24.com (as carried) | 2026 | Bawm community rejects responsibility for KNF, demand hostages' release (Financial Express) | The Financial Express | https://thefinancialexpress.com.bd/national/bawm-community-rejects-responsibility-for-knf-demand-hostages-release |
| SRC-BASE-043 | Mohammad Jamil Khan | 2026 | KNF 'takes hostages to Myanmar' | The Daily Star | https://www.thedailystar.net/news/bangladesh/news/knf-takes-hostages-myanmar-4354566 |
| SRC-BASE-044 | S Bashu Das | 2026 | Bom leaders reject links to KNF, reaffirm loyalty to Bangladesh | Dhaka Tribune | https://www.dhakatribune.com/amp/bangladesh/426944/bom-leaders-reject-links-to-knf-reaffirm-loyalty |
| SRC-BASE-045 | Mong Sing Hai Marma; Mohammad Jamil Khan | 2026 | Rangamati ambush: Army ops, talks with KNF to go on together | The Daily Star | https://www.thedailystar.net/news/bangladesh/news/rangamati-ambush-army-ops-talks-knf-go-together-4355396 |
| SRC-BASE-046 | U She Thowai Marma | 2026 | Two and a half years on, KNF's raids still haunt the Bawm as bank officials feel secure | bdnews24.com | https://bdnews24.com/bangladesh/a6jk9e16b8 |
| SRC-BASE-047 | The Daily Star staff | 2026 | Ambush in Rangamati: They are alive | The Daily Star | https://www.thedailystar.net/news/bangladesh/news/ambush-rangamati-they-are-alive-4356276 |
| SRC-BASE-048 | UNB | 2026 | 372 armed attacks kill 316 in CHT over five years: Salahuddin | The Financial Express (UNB copy) | https://thefinancialexpress.com.bd/national/372-armed-attacks-kill-316-in-cht-over-five-years-salahuddin |
| SRC-BASE-049 | Jagonews24 | 2026 | Jagonews24 English report on the Hatichhara incident (news/99208) | Jagonews24.com | https://www.jagonews24.com/en/national/news/99208 |
| SRC-BASE-050 | Narinjara News | 2025 | AA refutes Bangladesh army's allegation of KNF-AA links | Narinjara | https://www.narinjara.com/news/detail/6890033880fd6d8ac9442c43 |
| SRC-BASE-051 | Kuki-Chin National Front / Kuki-Chin National Army (purported) | 2026 | KNF/KNA video messages circulated on social media, 4-5 December 2026 | Facebook page purportedly run by KNA | (not located) |
| SRC-BASE-052 | Rajib Nur | 2022 | In Chattogram Hill Tracts, a new group of armed insurgents is making waves. Who are they? | bdnews24.com | https://bdnews24.com/bangladesh/in-chattogram-hill-tracts-a-new-group-of-armed-insurgents-is-making-waves.-who-are-they |
