# ARS Stage 2.5 Integrity Audit: Baseline Paper and Milestone 1 Evidence

**Role:** A11 (Source Verification). **Date:** 2026-12-12. **Subject:** `publications/final-edition/Baseline_Paper.md` (Stage 2 draft of 2026-12-12, archived unchanged as `publications/final-edition/archive/Baseline_Paper_draft1.md`), the six research reports in `research/**`, and the evidence files in `evidence/**`.

**Method.** Checks (a) to (d) were run with `scripts/integrity_audit.py`, written for this audit and kept so that Stage 4.5 can re-run them unchanged. The script reads the paper and the evidence JSON and makes no edits. Its outputs are heuristic, so every flag was decided by hand; the decisions are recorded below. Two supporting checks were run with throwaway scripts: (1) whether the claim IDs cited in each report's text match the claim statements, by word overlap with the cited claim and the best-matching claim; (2) the same check on the paper. One source was re-opened on the web (SRC-ORG-002, pcjss.org, 2026-12-12) to settle finding A-01. No other source was re-fetched. This audit therefore checks internal consistency and grading. It does not re-verify each source against its original.

## 1. Results by check

### (a) Do the cited identifiers exist?

- The paper cited 356 distinct IDs (323 claims, 33 sources). **All resolve** to entries in `evidence/claims/*.json` or `evidence/sources/*.json`. No duplicate claim or source IDs exist across files.
- All 33 cited sources appeared in the reference table, and every source in the table was cited.
- One reference-table row lacked the "not accessed directly" flag: SRC-HIST-021 (A-10).
- Report texts: every CLM- and SRC- ID in the six reports resolves, and every claims-register row matches its JSON status and confidence. **However, the HIST report's in-text references were systematically wrong** (A-06): from §4.3 on, 32 parenthetical references on 23 lines pointed to the wrong claim, usually two places off (for example, the Constitution of 4 November 1972 was cited as CLM-HIST-034/-035 instead of CLM-HIST-037). No other report showed this pattern. The low-overlap flags in the other five reports were ranges or legitimate references.
- Paper: by word overlap, every claim citation in the paper refers to the claim it describes, with one exception: §11 item 9 cited CLM-HIST-047 (the Kaukhali death toll) for the *dating* of Kaukhali, which is CLM-HIST-046 (A-11).

### (b) Does the paper's status wording match the claims JSON?

The script flagged 29 sentences. On review, 22 were false positives. Some arose because the sentence splitter broke at the semicolons inside citation brackets. Others were labels that correctly describe a *different* claim cited in the same sentence: for example "(disputed_attribution)" next to CLM-ORG-039, which records that the 2018 killings happened (corroborated), while CLM-ORG-040 records that responsibility is disputed. The rest were attributed views in §10, where the proponent is named. Genuine findings:

- §7.2 opened with "documented to at least the corroborated level", but the list cited claims graded reported (CLM-ORG-042, -043, CLM-BASE-026) and disputed_attribution at low confidence (CLM-ORG-049) (A-03).
- §10 (interpretation 6) said "large-scale factional killing is documented [CLM-ORG-043]". The §12 conclusion repeated this as "documented ... large-scale killing between hill factions". CLM-ORG-043 is a single compiler's partial count, graded reported/medium (A-04).
- §6.5 said "Mro land disputes are mainly with outside companies (contested) [CLM-COMM-059]". The claim records one accusation, by Mro and Tripura families in Lama against a rubber company in 2022, which the company denied. It does not support "mainly" (A-05).
- §8.1 called the 2015 Thanchi exchange of fire "the clearest documented AA presence". CLM-MMR-003 is reported/medium (A-12).

The paper does **not** call any `unverified` claim or any claim of type `allegation` established. The paper cites 45 claims that are of type allegation (36) or graded unverified (27), some being both; each was read in context, and every one is attributed to its source or labelled. The foreign-involvement claims (CLM-BASE-044/-045/-046, CLM-ORG-072/-073, CLM-MMR-067 to -071, CLM-HIST-079) are handled correctly: each statement is verified *as said*, and its content is unverified. Conditions DA1-4 and DA1-5 of the master plan are met in the draft.

### (c) Source duplication and indirect access

**Duplicates.** Matching on normalised URL and title, plus two manual groups, found **37 overlapping groups**. After merging, the 325 source records represent **about 282 distinct works** (43 duplicate records in 34 groups). The main groups:

| Work | Records |
|---|---|
| PCJSS, *A Brief Report on Implementation of the CHT Accord* (2 Dec 2026) | SRC-BASE-001; SRC-STATE-002 (A04's record of the project parse, accessed_directly false) |
| English Accord text reprinted in that report (pp. 53–66) | SRC-HIST-003; SRC-STATE-001; SRC-COMM-021. SRC-COMM-021's URL points to the UN Peacemaker copy, which its own limitations field says was not opened. Its "Same document A04 cites as SRC-BASE-001" also confuses the reprint with the report. |
| Daily Star, "Two-thirds of provisions not fully implemented" (2 Dec 2026) | SRC-BASE-002; SRC-HIST-032 |
| UNB, "65 of 72 ... fully implemented: Minister" | SRC-BASE-003; SRC-STATE-012 |
| BSS, "Bangladesh highlights CHT accord progress at UN" | SRC-BASE-004; SRC-HIST-031; SRC-STATE-011 |
| Dhaka Tribune, "Peace remains elusive in the hills, 29 years after..." | SRC-BASE-005; SRC-COMM-026; SRC-HIST-033; SRC-STATE-013 |
| Daily Star, "Amendment to CHT accord's provisions contradicting Constitution demanded" | SRC-BASE-010; SRC-COMM-025; SRC-HIST-036 |
| bdnews24/FE, "Bawm community rejects responsibility for KNF" | SRC-BASE-041; SRC-BASE-042; SRC-COMM-027; SRC-ORG-044 |
| Prothom Alo, "Kuki-Chin-Zo nationalism ... What are the KNF's links?" | SRC-COMM-048; SRC-MMR-033; SRC-ORG-042 |
| Daily Sun report on KNF/UPDF training in Rakhine (not opened; 403) | SRC-MMR-036; SRC-ORG-045 |
| "372 armed attacks kill 316 in CHT over five years: Salahuddin" | SRC-BASE-048; SRC-STATE-049 |
| AA refutes army's KNF-AA allegation | SRC-BASE-050; SRC-MMR-035 |
| Appellate Division, *Rangamati Food Products* (2016) | SRC-COMM-013; SRC-HIST-002 |
| CHT Regulation 1900 | SRC-COMM-017; SRC-HIST-001 |
| Bhumitra Chakma (2025), *Modern Asian Studies* | SRC-COMM-010 (accessed_directly true); SRC-HIST-021 (false). Both say only the abstract was read, so the two access flags disagree about the same act. |
| Amnesty, "Indigenous detainees still jailed without trial" (2025) | SRC-COMM-032; SRC-ORG-029 |
| Peace Accords Matrix | SRC-COMM-056; SRC-STATE-007 |
| Others (19 groups) | BASE-029/ORG-039; BASE-030/ORG-043; BASE-039/ORG-041; BASE-046/COMM-028; BASE-052/COMM-047; COMM-003/ORG-028; COMM-011/HIST-038; COMM-014/HIST-027; COMM-018/ORG-052/STATE-029; COMM-019/STATE-030; COMM-022/ORG-053; COMM-029/MMR-040; HIST-006/ORG-007; HIST-026/ORG-001; HIST-029/STATE-042; HIST-043/ORG-012; ORG-046/STATE-052 |

No claim cites two records of the same work as separate evidence, so duplication has **not** inflated any claim's corroboration. It has inflated the headline source count. The draft's abstract said "325 sources" (A-09).

**Single-work "corroborated" claims.** Ten claims are graded `corroborated` but list only one distinct work (A-07): CLM-STATE-035, CLM-COMM-020, -021, -037, -051, -056, -060, CLM-ORG-006, -039, -084. Three rest on compilations (the EUAA country report and the UN 2011 study), which may justify the grade if the underlying reports are recorded. CLM-COMM-056 lists the same source twice. The paper cites six of these. Fifteen claims list the same source twice within their evidence arrays (A-13).

**Indirect access.** 33 of 325 records have `accessed_directly: false`. Claims at **high** confidence that rely on them:

| Claim | Status | Indirect source | Decision |
|---|---|---|---|
| CLM-STATE-055 (PCJSS clause-level counts) | verified/high | SRC-STATE-002 only (the project parse) | Accepted. The parse derives from SRC-BASE-001, which A10 opened directly, and A11 recomputed every count (check d). Note added. |
| CLM-STATE-032 (Regional Council Act appeal pending) | high | SRC-STATE-002, plus SRC-STATE-006 (direct) | Accepted; a direct source exists. |
| CLM-MMR-041 | high | SRC-MMR-051, plus SRC-MMR-001 (direct) | Accepted; a direct source exists. |

CLM-BASE-065 (verified/medium) rests only on indirect records, but it is a research-process fact ("the original releases were not located"), so this is appropriate. No unverified or allegation claim was found presented as established because of an indirect source.

### (d) Numbers

**Accord counts, recomputed from `research/military-and-government/accord_provisions.json`:** 72 clauses (A 4, B 35, C 14, D 19). The PCJSS discusses 44 and not 28. Both sides say implemented for 4 (B.4, D.12, D.13, D.19). Assessments differ on 39, and 1 is unclear (D.7). PCJSS verdicts on the 44: not implemented 23, partially 11, inadequately or not fully 3, implemented 4, mixed 2, unclear 1. Government positions as quoted: implemented 29, partially 6, under implementation 7, mixed 1, unclear 1. Government "implemented" against PCJSS "not implemented": 11. Non-implemented share: 39/72 = 54.2%. **Every count in the paper's §4.1 and §4.3 tables and text matches.** By part, the tracker has PCJSS verdicts on only 16 of the 35 Part B clauses (19 not discussed), so it cannot be compared with the PCJSS's own Part B figure of 16/4/15. This supports the paper's caution that the tracker and the headline figures measure different things.

**Other figures (57 checked against claim statements, rationales and excerpts):** all match. These include population (1,842,811 ≈ 1.84 m; 41/57.6/48.9/49.9%; 1,650,159 ≈ 1.65 m), Kaptai (100,000; 54,000 acres; 40%; 40,000), settlers (400,000; 30–50%; 9.6% → 48.7%), massacre tolls (Kaukhali 50–200+; Logang 12–13 to 1,000+; Naniarchar 13–30), insurgency deaths (8,500; 2,500), refugees (64,000), the arms surrender (2,000), camps (70/172/200/35; 31 of 500, 101 of 545; 152 of 543; 240; 17 new), the Land Commission (≈22,000 applications), Bawm arrests (100+; 142/59/80/3; 199/76; 198), ICM (627), Home Minister (372/316/308/8/471), Myanmar (14 of 17; 20 km; 328; 1,206,528; 150,000; 70+ v 3; 270; ~2,000) and Hatichhara (4 killed, 3 captive; 12 security personnel in five years, 9 in KNF attacks). The script's "not found" lines were rounding (1.84 m for 1,842,811), numbers spelled out ("eleven", "four"), or figures carried by the companion claim cited in the same bracket (for example CLM-ORG-045 carries 308/8/471 and CLM-STATE-074 carries 372/316). One figure is internally consistent rather than discrepant: CLM-BASE-063's 12 security deaths equal the Home Minister's 8 (to 11 November) plus the 4 of 3 December.

### (e) Hatichhara facts across BASE, ORG, COMM and MMR

| Fact | BASE | ORG | COMM | MMR | Consistent? |
|---|---|---|---|---|---|
| Date | Thu 3 Dec 2026, afternoon (CLM-BASE-027) | 3 Dec 2026 (CLM-ORG-070) | 3 Dec 2026 | — | Yes |
| Dead | 1 Army corporal + 3 BGB (CLM-BASE-028) | same (CLM-ORG-070) | same (report §191) | — | Yes |
| Captives | 1 BGB + 2 civilian drivers (CLM-BASE-029) | same | "three hostages" (CLM-COMM-055) | — | Yes |
| Upazila | **contested**: Ruma (ISPR-derived) v Bilaichhari (BGB-derived) (CLM-BASE-030) | "Ruma or Belaichhari", unresolved | **stated as fact: "Hatichhara Para (Bilaichhari, Rangamati)"** in report §191 and CLM-COMM-055 (verified/high) | — | **No** (A-08) |
| Attribution | ISPR: KNF (reported); UPDF/AA involvement unverified (CLM-BASE-032 to -036) | "reportedly taken by KNF"; KNF–UPDF–AA links unverified (CLM-ORG-075) | KNF named as the group the Bawm council disowns | KNF–AA links unverified (CLM-MMR-069 to -071) | Yes |
| "Two countries" statement | verified as said / content unverified (CLM-BASE-044/-045) | verified as said (CLM-ORG-072) / unverified (CLM-ORG-073) | statement graded **unverified** (CLM-COMM-058) | statement graded **reported** (CLM-MMR-070) | Content consistent; grading of the *statement* differs (A-19) |
| Bawm Social Council response | 7 Dec emergency meeting, Bandarban (CLM-BASE-051) | demanded hostages' release (CLM-ORG-056) | rejected responsibility (CLM-COMM-055) | — | Yes |

## 2. Findings

Severity: **Critical** = a statement in the paper is false or promotes an allegation to fact; **Major** = materially misleading wording, a misattribution, or an evidence-base error that affects the paper; **Minor** = hygiene or presentation.

| ID | Severity | Location | Issue | Fix |
|---|---|---|---|---|
| A-01 | Major | Paper §4.2; CLM-BASE-005; BASE report §4A | The Hill District Council part-level figures (16/4/15 of 35) were said to have unknown origin, but A03 had them from a directly opened PCJSS statement (SRC-ORG-002). A11 re-opened it on 2026-12-12 and confirmed the HDC (16/4/15) and Regional Council (4/6/4 of 14) figures. | Paper §4.2 rewritten; dated notes added to the BASE report and CLM-BASE-005 (regrading recommended); CLM-ORG-012 note confirms. |
| A-02 | Major | Paper §4.2; CLM-BASE-015; CLM-COMM-041; CLM-STATE-058 | The 25/18/29 attribution was presented as two equal readings. In fact three directly opened reports attribute it to the PCJSS (SRC-COMM-050, Oct 2025; SRC-STATE-037/-038, Dec 2026), one attributes it to the M.N. Larma faction (SRC-BASE-006), and it is absent from both written PCJSS statements. CLM-BASE-015's inference rests on one report and on absence. | Paper §4.2 and §11 rewritten to show the weight of evidence and call the attribution contested. Notes in CLM-BASE-015 (recommend contested/low), CLM-COMM-041 and CLM-STATE-058, and in the BASE report. |
| A-03 | Major | Paper §7.2 lead-in | "Documented to at least the corroborated level" overstated four reported or low-confidence claims. | Lead-in reworded; statuses shown inline for ORG-041/-049 and ORG-042/-043. |
| A-04 | Major | Paper §10 (6), §12 | "Large-scale factional killing is documented" rested on one partial count (reported). | Reworded: individual killings documented; scale from one partial count. |
| A-05 | Major | Paper §6.5 | The Mro generalisation ("mainly with outside companies") was not supported by CLM-COMM-059. | Replaced with the specific contested accusation and a statement of the evidence gap. |
| A-06 | Major | HIST report §§4.3–4.8 | 32 in-text claim references on 23 lines pointed to the wrong claim (hand-typed offset). | Corrected against the claims register; dated note added to the report. Content and grading unchanged. |
| A-07 | Major (evidence base) | 10 claims (listed in c) | Graded corroborated on a single work, against methodology §3. | Dated note in each claim's confidence_rationale recommending "reported" unless a second source is added; originals kept. In the paper, §7.2's wording (A-03) and the §2.1 note stop the paper relying on these as corroborated. |
| A-08 | Major | COMM report §191; CLM-COMM-055 | The Hatichhara upazila was stated as fact (Bilaichhari) although contested. | COMM report corrected with a dated marker; note in CLM-COMM-055; paper §9.2 now says the correction was made. |
| A-09 | Major | Paper abstract, §2.1 | "325 sources" counted records, not works. There are about 282 distinct works. | Abstract and §2.1 corrected, with a duplication note naming the main groups. |
| A-10 | Minor | Paper references | SRC-HIST-021 is not flagged as not accessed directly. SRC-COMM-010 and SRC-HIST-021 (the same abstract-only reading) carry contradictory access flags. | Paper reference flag added. The evidence-file inconsistency is recorded here for A01/A02; the JSON is not changed. |
| A-11 | Minor | Paper §11 item 9 | The citation for the dating of Kaukhali was wrong (CLM-HIST-047 for -046). | Corrected. |
| A-12 | Minor | Paper §8.1 | "Clearest documented AA presence" for a reported claim. | Changed to "clearest reported", with status shown. |
| A-13 | Minor | 15 claims | The same source is listed twice in the evidence array (e.g. CLM-COMM-056, CLM-MMR-049, CLM-HIST-065). | Recorded for clean-up at the next evidence revision. No effect on the paper. |
| A-14 | Minor | CLM-STATE-055 | High confidence rests only on an indirect (derived) record. | Accepted after recomputation; note added. |
| A-15 | Minor | CLM-STATE-058 | claim_type "allegation" for a party's own count. | Note added recommending official_statement. |
| A-16 | Minor | Paper references | SRC-HIST-003 and SRC-STATE-001 (and SRC-COMM-021) are the same reprinted text, listed as separate items. | Reference rows annotated "same text". |
| A-17 | Minor | SRC-COMM-021 | The URL is for a copy that was not opened. The limitations say "A04" where the report is A02's, and the record calls the Accord reprint "the same document" as the PCJSS report. | Recorded for A02; not changed. |
| A-18 | Minor | Paper §5.2 | The PCJSS's "17 new camps since 2023–24" figure, as re-read by A11, includes one BGB camp, and BGB camps are exempt from withdrawal. This detail is not in any claim record. | Not added to the paper, because the paper uses only recorded evidence. Referred to A04 to record. |
| A-19 | Minor | CLM-COMM-058, CLM-MMR-070 | The Home Minister's "two countries" statement is graded unverified (COMM) and reported (MMR); BASE and ORG grade it verified as said. | Paper §9.2 already discloses this. Harmonisation recommended (verified as said, content unverified). |
| A-20 | Minor (referred to Stage 3) | Paper §2.4, §9.2 | "Hatichhara" is a sub-upazila place name. Methodology §6 restricts locations to district or upazila level, and §2.4's stated exception covers only historical events. | Referred to the Stage 3 safety review. |

No **Critical** findings: the draft does not call any unverified claim or allegation established, and no cited ID is missing.

## 3. Verdict

**PASS WITH CONDITIONS.** All nine Major findings were fixed in the paper, the reports or the evidence notes on 2026-12-12 (change log below). Conditions for Stage 4.5:

1. The ten single-work "corroborated" claims (A-07), CLM-BASE-005 and CLM-BASE-015 await regrading by their owning agents (A02, A03, A04, A10). A11 has recommended the regrades but not made them, because methodology §8 forbids silent overwrites and the owners have not signed off.
2. The audit checked consistency and grading against the evidence files. It did not re-open sources, apart from SRC-ORG-002. Source-level verification of the 33 indirect sources remains outstanding.

## 4. Change log (dated; nothing overwritten silently)

| # | Date | File | Change | Reason |
|---|---|---|---|---|
| C-01 | 2026-12-12 | `scripts/integrity_audit.py` (new) | Audit script for checks (a) to (e) | Reproducible Stage 2.5 and 4.5 checks |
| C-02 | 2026-12-12 | `research/historical/CHT_Historical_Foundation.md` | 32 in-text claim references on 23 lines corrected (§§4.3–4.8); dated note above the claims register. The pre-fix text is in git history (commit 5ef6451). | A-06 |
| C-03 | 2026-12-12 | `research/ethnic-communities/Indigenous_Communities_and_Governance.md` §191 | Location text changed from fact to contested, with a dated marker | A-08 |
| C-04 | 2026-12-12 | `research/case-studies/December_2026_Baseline.md` (executive summary; §4A part-level figures) | Two dated A11 notes appended; original text retained | A-01, A-02 |
| C-05 | 2026-12-12 | `evidence/claims/*.claims.json` | Dated "[A11 audit note 2026-12-12: ...]" appended to confidence_rationale of 17 claims: CLM-BASE-005, -015; CLM-COMM-020, -021, -037, -041, -051, -055, -056, -060; CLM-ORG-006, -012, -039, -084; CLM-STATE-035, -055, -058. **No status, confidence or statement field changed.** | A-01, A-02, A-07, A-08, A-14, A-15 |
| C-06 | 2026-12-12 | `publications/final-edition/Baseline_Paper.md` | Abstract and §2.1 (source count, duplication note), §4.2 (25/18/29 and part-level figures), §6.5 (Mro), §7.2 (lead-in; statuses inline), §8.1, §9.2 (COMM correction), §10(6), §11 items 2 and 9, §12, references (6 rows added, 3 annotated). The Stage 2 draft is archived as `archive/Baseline_Paper_draft1.md`; the post-audit version as `archive/Baseline_Paper_draft1_after_Stage2_5.md`. | A-01 to A-05, A-08 to A-12, A-16 |

`claim_assessment_history` in `database/mountains.db` has no rows: no assessment was changed, so none is due. When the owning agents accept the recommended regrades, each must add a row there.
