# Research Methodology

Operational rules every agent and human contributor follows. Derived from `PROJECT_CHARTER.md` §§5, 7, 8, 9 and 11.

## 1. Four questions for every finding

For each subject the project separates:

1. **What happened.** Facts with independent support.
2. **What different actors say happened.** Attributed positions, recorded as `official_statement`, `allegation` or `interpretation`.
3. **What the evidence establishes.** The verification status and confidence the evidence actually supports.
4. **What remains unknown.** Gaps go in the document's "Unresolved questions" section and the outstanding-questions register.

## 2. Source layers

| Layer | Type | Examples |
|---|---|---|
| 1 | Original documents | 1997 Accord text, CHT Regulation 1900, Acts of Parliament, court judgments, official notifications, organisations' own statements |
| 2 | Academic evidence | Peer-reviewed articles, monographs, theses |
| 3 | Independent institutional research | UN bodies, ICG, ACLED, IWGIA, MRG, CHT Commission, Amnesty, HRW |
| 4 | Journalism | National and international reporting |
| 5 | Community and firsthand | Community publications, oral history, testimony (consent and protection required) |

Rules:

- Never cite from a search snippet when the document itself can be opened. If only a snippet or a secondary reference was available, set `accessed_directly: false` and say so in `limitations`.
- Record the publication date **and** the period the source describes.
- Five newspapers repeating one ISPR or police press release count as **one** source with derivative copies. Mark the copies `derivative`.
- Translated material records the original language and how it was translated.

## 3. Controlled vocabularies

| Field | Values |
|---|---|
| `verification_status` | `verified`, `corroborated`, `reported`, `contested`, `unverified`, `disputed_attribution` |
| `confidence` | `high`, `medium`, `low`, `insufficient_evidence` |
| `claim_type` | `fact`, `allegation`, `official_statement`, `interpretation`, `estimate`, `hypothesis` |
| `independence` | `independent`, `partially_independent`, `derivative`, `unknown` |
| `direction` | `supports`, `contradicts`, `contextualises`, `neutral` |

Working definitions:

- **verified**: established by a primary document or by two or more independent sources with direct knowledge, and not seriously disputed.
- **corroborated**: two or more independent sources agree, but none is primary or the matter is still partly disputed.
- **reported**: one credible source or several derivative ones.
- **contested**: credible sources disagree on the substance.
- **unverified**: claimed, with no independent support found.
- **disputed_attribution**: the event is established, but who was responsible is disputed.

Verification status and confidence are separate fields. An official statement can be `verified` as a statement (it was said) while its content is `unverified`.

## 4. Evidence file contract (machine-readable)

Each research document `research/<area>/<Name>.md` has two companion files that `scripts/build_database.py` loads into SQLite:

`evidence/sources/<Name>.sources.json`

```json
[
  {
    "source_id": "SRC-HIST-001",
    "title": "Chittagong Hill Tracts Peace Accord",
    "author": "Government of Bangladesh; PCJSS",
    "publisher": "UN Peacemaker (hosted copy)",
    "url": "https://...",
    "publication_date": "1997-12-02",
    "source_type": "primary_document",
    "source_layer": 1,
    "language": "en",
    "independence": "independent",
    "geographic_coverage": "CHT",
    "historical_period": "1997",
    "access_date": "2026-12-05",
    "accessed_directly": true,
    "limitations": "English translation; Bangla text is authoritative.",
    "collected_by": "A01"
  }
]
```

`evidence/claims/<Name>.claims.json`

```json
[
  {
    "claim_id": "CLM-HIST-001",
    "statement": "The CHT Accord was signed on 2 December 1997.",
    "subject": "1997 Accord",
    "claim_type": "fact",
    "event_date": "1997-12-02",
    "verification_status": "verified",
    "confidence": "high",
    "confidence_rationale": "Primary document text and multiple independent academic sources agree.",
    "contradictory_evidence": null,
    "assessed_by": "A01",
    "evidence": [
      {"source_id": "SRC-HIST-001", "direction": "supports", "excerpt": "short quote <= 40 words", "page_reference": "p.1"}
    ]
  }
]
```

ID prefixes by document: `HIST` (history), `COMM` (communities), `STATE` (state/military), `ORG` (organisations), `MMR` (Myanmar/Arakan), `BASE` (December 2026 baseline).

Optional companion `evidence/events/<Name>.events.json` uses the `events` table columns, and `evidence/actors/<Name>.actors.json` uses `actors`.

## 5. Writing rules for research documents

Every research report uses this structure (charter §5.1):

1. Executive summary
2. Research scope
3. Historical background
4. Detailed findings
5. Relevant actors and institutions
6. Chronology
7. Evidence and source references
8. Competing interpretations
9. Unresolved questions
10. Research gaps
11. Recommended follow-up assignments

Plus: a claims register table that mirrors the claims JSON, and a bibliography.

In-text, cite with the source ID in square brackets, e.g. `[SRC-HIST-001]`. Mark contested material inline with its status, e.g. *(contested; see CLM-ORG-014)*.

## 6. Safety rules

- No operational military detail: no unit positions, patrol routes, camp locations, weapons logistics or tactics.
- No identification of vulnerable people: witnesses, survivors, informants or private individuals named only in local reporting. Public officeholders and public leaders of organisations may be named.
- Locations: district or upazila level only. No coordinates.
- Political economy work describes structures and documented allegations, never methods.
- Do not promote an allegation to fact by repeating it. Do not infer responsibility from a group's presence in an area.
- Do not treat any armed organisation as the voice of an ethnic community.

## 7. Escalation

Disagreements between agents follow charter §10.2: name the claim, gather each side's sources, check independence, look for the original document, ask for counter-evidence, set status and confidence, and keep the disagreement on record if it stays unresolved. Unresolved items go to `quality-control/contradiction-reports/`.

## 8. Never overwrite

A changed assessment adds a row to `claim_assessment_history` and a dated note in the document. Monitoring reports in `monitoring/` are date-stamped and never edit historical research in place.
