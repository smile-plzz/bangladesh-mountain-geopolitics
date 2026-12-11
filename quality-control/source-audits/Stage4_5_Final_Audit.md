# ARS Stage 3' Re-review and Stage 4.5 Final Integrity Audit

**Roles:** A12 (re-review) and A11 (final audit). **Date:** 2026-12-12. **Subject:** revised `publications/final-edition/Baseline_Paper.md` (Stage 4), the six research reports, and `evidence/**`.

**Method.** Every check was re-run from scratch on the revised paper. The checks were: `scripts/integrity_audit.py` (raw output kept as `quality-control/source-audits/Stage4_5_audit_output.txt`); the semantic check that each claim citation matches its claim; the report-text ID check; a new date check (every "day month year" date in the paper against the claims cited with it); and a manual read of each flag. As at Stage 2.5, only one source (SRC-ORG-002) was re-opened on the web. The audit checks consistency with the evidence files, not the truth of the sources.

**Independence caveat.** The authoring agents, the Stage 2.5 auditor, the Stage 3 panel and this re-review are all the same AI system playing different roles. The re-review can confirm that the requested changes were made. It cannot provide the independent judgement a separate human reviewer would.

---

## Part 1. Stage 3' re-review (A12)

### Major comments

| ID | Resolved? | Verification |
|---|---|---|
| A12-1 | Yes | "material shock" no longer appears in the paper. The abstract and §12 separate the documented sequence from its causal weight. |
| A12-2 | Yes | All ten §10 entries carry *Documented premises* and *Causal claim*. Interpretation 2 now credits the documented non-state armed violence. |
| A12-3 | Yes | §1 defines "continued" and explains why the three totals cannot be compared. Repeated in §10 and §11 (gap 15). |
| A12-4 | Yes | The qualifier "as the PCJSS presents it" / "on the PCJSS's account" appears in §4.3, §12, the abstract and Main findings. §2.3 records the structural limitation. |
| A12-5 | Yes, as a stated gap | §3.4 states that the evidence base holds no records of non-hill victims of the insurgency. Gap 14 in §11. No content was invented. |
| A12-6 | Partly | Within the evidence held: CLM-BASE-066 added, and the Marma/Tripura paragraph states the gap plainly. Real Marma and Tripura perspectives require new research (A02). **Accepted as resolved for this stage; the gap remains open.** |
| R1-1 | Yes | Front-matter disclosure and §2.1. |
| R1-2 | Yes, as a stated limitation | The §4.3 caution now says the parse is unchecked and the counts provisional. The sample check itself is outstanding (A04). |
| R2-1 | Yes | §12, Main findings item 2, and §10 interpretation 1. |
| R3-1 | Yes | Interpretation 10 and §12. |
| R5-1 | Partly | Limitation stated; order of §10 declared to imply no ranking. The master question was not reframed, which is outside Stage 4. **Accepted.** |
| R5-2 | Yes | The command-boundary sentence was removed. The Hatichhara exception is stated narrowly in §2.4. A sweep for "command", "convoy", "patrol", "route" and "Para" found no remaining operational or sub-upazila detail beyond the declared exception. "24th Infantry Division" remains: it identifies the formation responsible for the region (institutional, publicly known), not a position. Accepted. |
| R5-3 | Yes | §4.4 is labelled as interpretation, with the strategic alternative; the abstract likewise. |

All 19 minor comments are answered in `quality-control/editorial-reviews/Response_to_Review.md`: 18 addressed (R2-2 without a full sweep of every occurrence) and 1 partly addressed (R1-5), with reasons given.

**Re-review decision: ACCEPT (minor revision complete).** There are no unresolved Major comments. Two Major comments (A12-6, R5-1) are resolved only as far as Stage 4 allows. Their remaining substance is carried forward as research tasks, not editorial defects.

---

## Part 2. Stage 4.5 final integrity audit (A11), from scratch

### (a) Identifiers

- 365 distinct IDs are cited (326 claims, 39 sources). **None is missing.** The reference table and the cited sources match exactly in both directions.
- The semantic check found no mis-cited claim. Its low-overlap hits are all multi-claim brackets or summary sentences.
- Report texts: no missing IDs. The HIST report's corrected references (Stage 2.5 C-02) now match their claims, apart from four range or standalone citations, which were checked by hand and are correct. Every claims-register row matches its JSON.
- **New check, dates:** all 40 dates in "day month year" form that sit next to a claim citation appear in the cited claims. None is unmatched.

### (b) Status wording

The heuristic produced 31 flags, against 29 on the Stage 2 draft. The increase comes from new text that *names* statuses, such as "recommends it be regraded as contested" and "the audit corrected it to record the upazila as contested". Each flag was read in context:

- 25 are the same false-positive patterns found at Stage 2.5: semicolons inside brackets, a label describing a co-cited claim, or attributed proponents' views.
- CLM-BASE-015 labelled "contested": intended. The paper reports the audit's recommended regrade and says the JSON still reads "reported".
- CLM-COMM-055 labelled "contested": the label applies to the upazila, not to the Bawm Social Council statement the claim records. Correct.
- CLM-HIST-039 ("documented in time ... is an interpretation"): correct.
- CLM-ORG-047 in §10 (6): this is the proponents' statement, and the *Causal claim* note grades it "reported, low confidence". Correct.
- CLM-MMR-038 ("establishing contact"): a quotation, not a status claim. Correct.

**No unverified or allegation-type claim is presented as established.** The 45 such claims cited are all attributed or labelled. Two wordings introduced in Stage 4 were caught and corrected during this audit, before sign-off:

- §10 (2) had called the extortion estimates "government statements", but CLM-ORG-046 and -048 come from a retired service personnel association and unnamed intelligence sources.
- §10 (3) had called the Bengali organisations' disputes "documented" on a reported claim; this was reworded.

### (c) Sources

The results are the same as at Stage 2.5, because no source records were changed. There are 325 records, about 282 distinct works and 37 overlapping groups. 33 records were not accessed directly. No claim counts two records of one work as separate evidence. Ten single-work "corroborated" claims remain flagged, pending regrade. The paper now discloses the duplication and the pending regrades in §2.1.

**New finding F-1 (Minor):** all 325 source records carry the same access date, 2026-12-09. Project work spans 5 to 12 December 2026 in the git history, so this is almost certainly a batch value, not a true per-source access date, and it weakens the provenance trail. The paper's §2.1 had said "between 5 and 12 December 2026", which the records do not support. It was corrected during this audit to state the uniform date and its probable cause. Referred to A00/A11 for the next evidence revision.

### (d) Numbers

The accord counts were recomputed from `accord_provisions.json`: 72 (A 4, B 35, C 14, D 19); 44 discussed and 28 not; 4 agreed, 39 differing and 1 unclear; PCJSS verdicts 23/11/3/4/2/1; government as quoted 29/6/7/1/1; 11 government-implemented against PCJSS-not-implemented; 54.2%. **All match the paper.** All other figures match their claims, the same 57 checked at Stage 2.5, plus the new ones in §1 and §10 (8,500; 627; 316), which come from the same claims. The script's "not found" lines are the same rounding, spelling and companion-claim cases adjudicated at Stage 2.5.

### (e) Hatichhara across reports

Date, dead (1 Army corporal and 3 BGB), captives (1 BGB and 2 civilian drivers) and attribution handling are consistent across BASE, ORG, COMM and MMR. After correction C-03, the COMM report records the upazila as contested, consistent with BASE and ORG. Two items remain open:

- **Residual (Minor):** CLM-COMM-055's statement text still contains "(Bilaichhari, Rangamati)". Under the no-overwrite rule it carries a dated audit note instead of an edit. A02 should revise the statement and log the change in `claim_assessment_history`.
- The grading of the "two countries" *statement* still differs across files (A-19 / U-7).

### Final findings register

| ID | Severity | Status at 4.5 |
|---|---|---|
| Stage 2.5 A-01 to A-09 (Major) | Major | **Closed** in the paper and reports. A-07 is closed in the paper; in the evidence it awaits regrade by its owners. |
| Stage 2.5 A-10 to A-19 (Minor) | Minor | Closed in the paper where they applied to it. A-10 (access-flag conflict), A-13 (duplicate evidence entries), A-15, A-17, A-18 and A-19 remain open in the evidence files for the owning agents. |
| F-1 uniform access date | Minor | Paper corrected; evidence-file fix open. |
| F-2 CLM-COMM-055 statement text | Minor | Open (A02). |
| F-3 12 recommended regrades not yet made | Major (evidence base) | **Open.** The paper discloses it. The database's `claim_assessment_history` is still empty. |
| F-4 Clause parse not sample-checked against the PDF | Major (evidence base) | **Open.** The paper discloses it. |

**Audit verdict: PASS WITH CONDITIONS for the integrated paper as a Milestone 1 baseline.** The paper is internally consistent with the evidence files: every ID resolves, every number and date checked matches, and no allegation is promoted. Its known evidence-base weaknesses are disclosed in the text. Conditions F-3 and F-4 must be closed before the paper is described as a final, verified edition, and before any Stage 5 output (DOCX/PDF) is presented as more than a baseline draft.

---

## Part 3. Completion gates (`PROJECT_CHARTER.md` §6.3)

| Gate | Requirement | Verdict | Reasoning |
|---|---|---|---|
| 1. Historical completeness | Every major historical period has a documented narrative, source archive and chronology | **Not met** | Narrative and sources exist for 1860–1997 (HIST), and chronology files exist (`chronology/`). The post-1997 period (1998–2022) is covered only as a short arc. Land and demography (A05) and human rights (A08), which carry much of that history, were out of scope for Milestone 1 and are `pending`. Master chronology integration (T-CHRONO, A10) is `pending`. The pre-colonial period is thin. |
| 2. Actor completeness | Every significant organisation has a separate dossier and documented relationship history | **Not met** | The ORG report profiles the PCJSS, UPDF, their splinters and the KNF within one document. There are no separate dossiers. `evidence/relationships/` holds 24 relationships. Bengali residents' organisations, the Rohingya armed groups (only via MMR), the AA (only via MMR) and the Army as an actor lack dossiers. The international actors (India, China: A07) and the economic actors (A09) were out of scope and are `pending`. |
| 3. Institutional completeness | Government, military and regional administrative structures independently examined | **Partly met** | The STATE report covers the Army, BGB, police, ministry, Regional Council, HDCs, Land Commission and Development Board, with legal bases. But "independently examined" is not satisfied for the core government record: the ministry's clause-level document and the Operation Uttoron order were not obtained, and the clause comparison rests on the PCJSS's quotation of the government. |
| 4. Evidence completeness | Major claims have traceable citations, competing accounts and verification classifications | **Met for the integrated paper, with conditions** | 450 claims carry status and confidence; every paper claim traces to evidence; competing accounts are recorded (Stage 3 register U-1 to U-7). Conditions: 12 regrades pending (F-3); 33 indirect sources; the parse is unchecked (F-4); access dates are unreliable (F-1). |
| 5. Independent challenge | The contradiction agent has examined the main findings and documented unresolved disagreements | **Met in form; independence caveat** | The A12 review and the Stage 3' re-review are done, and the unresolved register is kept. The challenge was simulated by the same AI system that wrote the paper, so it is not independent in the sense a human reader would assume. |
| 6. Editorial approval | Readable, properly sourced, chronologically consistent, transparent about uncertainty | **Provisionally met** | A13 approves the revised text. The date check found no inconsistency, sourcing checks pass, and uncertainty labels are kept throughout. "Provisional" because the user's FULL checkpoint has not yet been held, Stage 5 (final formats) has not been run, and no human expert has read the paper. |

**Summary: Gates 4, 5 and 6 are met at baseline level (with the stated conditions and caveats). Gate 3 is partly met. Gates 1 and 2 are not met.** Gates 1 and 2 cannot be met until the out-of-scope packages (A05, A07, A08, A09, plus A10's master chronology) are done. This was expected under the Milestone 1 scope in `RESEARCH_MASTER_PLAN.md` §1.3, and it means the project as a whole is **not complete**. Only the Milestone 1 integrated baseline has passed its audit.
