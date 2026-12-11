# Independent assessments of CHT Accord implementation

Compiled by A04, 2026-12-12. Source IDs refer to `evidence/sources/Bangladesh_State_and_Military_Institutional_History.sources.json`. `accord_provisions.json` was **not** modified. Its `independent_assessment` field stays empty: no independent body has assessed all 72 clauses.

## Found

| Assessment | Coverage | Unit of analysis | Key result | Independence | Source |
|---|---|---|---|---|---|
| Kroc Institute Peace Accords Matrix (Notre Dame) | 1998–2007 | About 13 thematic provision categories, not the 72 clauses | Overall score 49.00 after 10 years. **Full:** disarmament, demobilisation, reintegration, prisoner release (from 1999). **Minimum:** decentralisation, electoral reform, amnesty, refugees, IDPs, minority rights, citizenship, land, socio-economic development, monitoring, troop withdrawal. **No implementation:** police reform | Independent academic. Relies on press, PCJSS and secondary sources | SRC-STATE-007, -008, -009 |
| UN Permanent Forum study, E/C.19/2011/6 (L.-A. Baer) | 1997–2010 | Selected main provisions; para 23 says it does not assess each provision | Many provisions unimplemented or partial, including land disputes, transfer of powers and demilitarisation. Camps: PCJSS about 74 versus government 200. HDC subjects: only 5 more transferred after 1998 | Independent UN mandate holder. Some figures sourced to PCJSS | SRC-STATE-006 |
| Amnesty International, ASA 13/3407/2020 | 1997–2020 | Accord parts A–D | Part-level counts for government versus PCJSS: A 4/4 vs 0; B 24/35 vs 16; C 6/14 vs 4; D 12/19 vs 7. Overall government 56% vs PCJSS 15% fully implemented | Independent NGO, but the counts are **derived from PCJSS's 2019 report**. Not an independent audit | SRC-STATE-010 |
| Panday and Jamil, *Asian Survey* 49(6), 2009 | to c.2008 | Troop withdrawal | 152 of 543 camps withdrawn | Academic. Not opened; known via PAM | SRC-STATE-059 |

## Government statements obtained directly (not via PCJSS)

- **28 April 2026, UNPFII.** MoCHTA Secretary, reported by BSS: 65 implemented, 3 partially implemented, 4 under implementation (SRC-STATE-011).
- **10 September 2026, parliament.** CHT Affairs Minister, reported by UNB: 65 of 72 fully implemented (SRC-STATE-012).
- **Earlier government figure.** 48 implemented, 15 partially, 9 in progress or not implemented, reportedly still on the MoCHTA website in December 2025 (SRC-STATE-039, second-hand). The government series is internally inconsistent.

## Searched for, not found or not readable

- A 2014 NHRC Bangladesh report on Accord implementation (cited by Amnesty). Not located.
- IWGIA *Indigenous World* Bangladesh chapters for 2025 and 2026. The site renders by JavaScript and could not be read.
- An ICG report on the CHT. None found on crisisgroup.org, so the "Unrest in the Hills / Asia Report 255" lead is unverified.
- Any academic clause-level audit of all 72 clauses. None found.

## Recommendation

Do not populate `independent_assessment` clause by clause from these sources. Only the PAM categories could be mapped, and only loosely, to clause groups:

| PAM category | Clause group |
|---|---|
| police reform | B24–25 |
| land | D4–8 |
| troop withdrawal | D17 |
| decentralisation | Parts B and C |
| prisoner release and amnesty | D14–16 |

Every mapped value would also be dated 2007. A11 and A12 should decide whether to add such a dated mapping.
