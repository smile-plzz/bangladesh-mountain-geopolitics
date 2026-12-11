# Stage 1 Research Brief (shared by all Milestone 1 research streams)

Issued by A00, 2026-12-09. Read this first, then `agents/GLOBAL_PROMPT.md`, `RESEARCH_METHODOLOGY.md` (binding), `RESEARCH_MASTER_PLAN.md` §1–3, and your own `agents/NN-*/PROMPT.md`.

Repository root: `C:\Users\ismai\OneDrive\Desktop\Claude\bangladesh-mountain-geopolitics`. Today is 2026-12-09. Research cut-off: 2026-12-08.

## Deliverables per stream (all three required)

1. `research/<area>/<Name>.md`: the report. It uses the 11-section structure in methodology §5, followed by a **Claims register** table (claim_id | statement | type | status | confidence) and a **Bibliography** (source_id, author, year, title, publisher, URL). Cite inline as `[SRC-XXX-001]`. Aim for 5,000–9,000 words of substance. Depth beats padding.
2. `evidence/sources/<Name>.sources.json`: array of source objects using exactly the fields in methodology §4.
3. `evidence/claims/<Name>.claims.json`: array of claim objects using exactly the fields in methodology §4. Every claim needs at least one evidence entry whose `source_id` exists in **your own** sources file. Aim for 40–80 claims covering every substantive finding.

Optional, but strongly wanted where the stream says so:

- `evidence/events/<Name>.events.json`: columns of the `events` table (event_id, title, event_type, start_date, end_date, date_precision, location_id, summary, established_facts, competing_accounts, civilian_impact, state_response, investigation, verification_status).
- `evidence/actors/<Name>.actors.json`: columns of the `actors` table (actor_id, name, category, description, origin, start_date, end_date, objectives, historical_status, evidence_notes).

## ID rules (to prevent collisions between streams)

- Sources `SRC-<P>-NNN`, claims `CLM-<P>-NNN`, events `EVT-<YYYY>-<P>-NN`, where P is your prefix: HIST, COMM, STATE, ORG, MMR or BASE.
- Actors: write an actors file **only** if you are the owner listed below. Use `ACT-<SHORTNAME>`, for example ACT-PCJSS, ACT-UPDF, ACT-KNF, ACT-AA, ACT-BGB, ACT-ARMY, ACT-MOCHTA, ACT-CHTRC.
  - ORG owns organisations: PCJSS, PCJSS-MN Larma faction, UPDF, UPDF-Democratic, KNF, Shanti Bahini, settler/Bengali organisations, student bodies.
  - STATE owns state institutions: Army, 24th Infantry Division, BGB, police, the Ministry of CHT Affairs (MoCHTA), CHTRC, the HDCs, the Land Commission, the CHTDB and the Accord Implementation Committee.
  - COMM owns communities: Chakma, Marma, Tripura, Bawm, Mro, Tanchangya, Khumi, Khyang, Lushai, Pankhua, Chak, Asak, Bengali residents, and the circle chiefs/Rajas.
  - MMR owns Myanmar and regional actors: AA/ULA, Tatmadaw/SAC, ARSA, RSO, Chin groups, Rohingya refugees, Mizoram.
- Source IDs are local to each file. If you cite the same document another stream also cites, give it your own ID. A11 will deduplicate later.
- Location IDs (use only these): LOC-BD, LOC-BD-CTG-DIV, LOC-BD-CHT, LOC-BD-RAN, LOC-BD-KHA, LOC-BD-BAN, LOC-BD-CTG, LOC-BD-COX, LOC-IN, LOC-IN-MIZ, LOC-IN-TRI, LOC-IN-ARU, LOC-MM, LOC-MM-CHIN, LOC-MM-RAK, LOC-MM-SAG, LOC-BOB.
- JSON must be valid UTF-8 and parse with Python `json.load`. Check it before you finish: `python -c "import json;json.load(open(r'<path>',encoding='utf-8'))"`.

## Non-negotiable evidence rules

- **Use the web.** Search (WebSearch) and read pages (WebFetch, or a web-fetch agent if you lack WebFetch). Set `accessed_directly: true` only for documents you actually opened. A source known only from a search-result summary or a citation in another work gets `false`, with a note in `limitations`.
- **Never fabricate** a title, author, URL, page number, date, quote or statistic. If you cannot find a source for something you believe, either leave it out or record it as a research gap. Do not cite from memory with an invented URL.
- **Knowledge currency:** anything after mid-2026 must come from a source you retrieved in this run.
- Each excerpt is at most 40 words and quoted exactly from the source. Paraphrase otherwise and leave `excerpt` as a short paraphrase marked `[paraphrase]`.
- Keep `verification_status` and `confidence` separate, and use only the controlled vocabularies. An official statement can be verified *as said* while its content stays unverified: record two claims if needed.
- Five outlets repeating one ISPR, BGB or police release count as one source. Mark the others `derivative`.
- Safety (methodology §6): no unit positions, routes, camps, weapons logistics or tactics; no naming of private individuals, victims or witnesses; district or upazila level only.
- Never treat an armed group as the voice of a community. Never present allegations of foreign backing as fact.
- Represent multiple perspectives: government, military, PCJSS, UPDF, Bengali residents and settler organisations, non-Chakma communities (especially Bawm and Mro), and independent observers.

## Key source leads (verify yourself; these are not citations)

UN Peacemaker (Accord text); the CHT Regulation 1900; the CHT Commission reports (1991–2000 *Life is Not Ours*; the later commission); IWGIA *Indigenous World* Bangladesh chapters; Minority Rights Group; ICG Asia Report No. 255 (2013) *The Chittagong Hill Tracts: Unrest in the Hills* is a likely title, so verify it; ACLED; Amnesty *Pushed to the Edge* (2013); academic work by Willem van Schendel, Amena Mohsin, Raja Devasish Roy, Bhumitra Chakma, Eva Gerharz, Kabita Chakma and Glen Hill; Bangladesh Bureau of Statistics census 2022; the Daily Star, Prothom Alo English, Dhaka Tribune, bdnews24, the Financial Express, UNB, BSS, Jagonews24, Benar News, The Irrawaddy, Myanmar Now, Frontier Myanmar; the PCJSS December 2026 implementation report (already parsed into `research/military-and-government/accord_provisions.json`; see `scripts/build_accord_tracker.py` for its citation as SRC-BASE-001).

## Finish

Your final message to the orchestrator: file paths written, counts (words, sources, claims, events, actors), the 5 most important findings, and the top unresolved questions. Keep it under 300 words. Do not edit any file outside your own outputs.
