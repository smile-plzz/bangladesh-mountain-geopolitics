"""Build the 1997 Accord provision tracker (research/military-and-government/accord_provisions.json).

Usage:
    pdftotext -layout <PCJSS-2-Dec-2026-report.pdf> report.txt
    python scripts/build_accord_tracker.py report.txt

Inputs: plain text of PCJSS, "A Brief Report on Implementation of the CHT Accord" (2 December 2026),
source SRC-BASE-001. The report reprints the official English translation of the Accord (pp. 53-66)
and, section by section, quotes "the government's latest statement" and gives "the view of the PCJSS".

Outputs one row per Accord clause (A1-A4, B1-B35, C1-C14, D1-D19 = 72 clauses):
- original_wording: from the reprinted English translation (Bangla text is authoritative).
- government_assessment: the government position AS QUOTED BY PCJSS (secondary; not a government document).
- pcjss_assessment: PCJSS's own view (primary for PCJSS's position only).
- independent_assessment: left empty; no independent clause-level audit has been located.
- current_status: 'disputed' where the two assessments differ, otherwise the shared label,
  or 'not_assessed' where the PCJSS report does not discuss the clause.

Never edits an existing tracker in place: writes accord_provisions.json and prints a diff summary
against the previous file if one exists, so changed assessments can be logged per RESEARCH_METHODOLOGY §8.
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "research", "military-and-government", "accord_provisions.json")
TEXT_OUT = os.path.join(ROOT, "research", "military-and-government", "CHT_Accord_1997_English_text.txt")
REVIEW_DATE = "2026-12-07"

RESPONSIBLE = {
    "A": "Government of Bangladesh (Parliament; Ministry of CHT Affairs); Accord Implementation and Monitoring Committee",
    "B": "Parliament (amendment of the three Hill District Council Acts); Ministry of CHT Affairs; Hill District Councils",
    "C": "Parliament (CHT Regional Council Act 1998); Ministry of CHT Affairs; CHT Regional Council",
    "D": "Government of Bangladesh (Task Force on refugees and IDPs; Ministry of Land; Land Commission; Ministry of Home Affairs; Armed Forces Division); PCJSS (D12-D13)",
}
LEGISLATIVE = {"A": "A2 requires amending laws generally", "B": "Amendment of Hill District Council Acts 1989 (done 1998); further rules/regulations",
               "C": "CHT Regional Council Act 1998", "D": "CHT Land Dispute Resolution Commission Act 2001 (amended 2016) for D4-D6; otherwise mainly administrative"}


def clean(lines):
    out = []
    for ln in lines:
        ln = re.sub(r"\s+", " ", ln).strip()
        if not ln or "A Brief Report on Implementation" in ln or re.fullmatch(r"\d{2}", ln):
            continue
        out.append(ln)
    return out


def split_accord(lines):
    start = next(i for i, l in enumerate(lines) if l.startswith("TRANSLATED ENGLISH VERSION"))
    end = next(i for i, l in enumerate(lines) if l.startswith("Facts about CHT"))
    acc = lines[start:end]
    part, clause, rows = None, None, {}
    for ln in acc:
        m = re.match(r"^\(([ABCD])\)\s", ln)
        if m:
            part, clause = m.group(1), None
            continue
        if part is None:
            continue
        m = re.match(r"^(\d{1,2})[.\s]\s*(.*)", ln)
        if m and (clause is None or int(m.group(1)) == clause + 1):
            clause = int(m.group(1))
            rows[(part, clause)] = [m.group(2)]
            continue
        if clause is not None:
            rows[(part, clause)].append(ln)
    return {k: " ".join(v).strip() for k, v in rows.items()}, "\n".join(acc)


HEAD = re.compile(r"^([ABCD])\.(\d[\w(), ]*?)\s*:\s*(.*)$")


def parse_numbers(spec):
    nums = [int(n) for n in re.findall(r"(?<![\w(])(\d{1,2})", spec)]
    return nums


def first_sentence(text, start):
    s = text[start:]
    m = re.search(r"(?<!\bNo)(?<!\bSec)\.\s", s)
    return (s[: m.start() + 1] if m else s[:400]).strip()


def classify(sentence):
    s = sentence.lower()
    if "properly" in s and "not" in s:
        return "inadequately_implemented"
    if "is not correct" in s:
        return "not_fully_implemented"
    if "partial" in s:
        return "partially_implemented"
    if re.search(r"not (been |yet been )?implemented|remains? unimplemented|not implemented", s):
        return "not_implemented"
    if re.search(r"process|undergoing|ongoing|under implementation", s):
        return "under_implementation"
    if "most economic facilities" in s:
        return "partially_implemented"
    if "duly incorporated" in s or "implemented" in s:
        return "implemented"
    return "unclear"


def split_sections(lines):
    start = next(i for i, l in enumerate(lines) if l == "A. GENERAL" or l.startswith("A.1: Preservation"))
    end = next(i for i, l in enumerate(lines) if l.startswith("TRANSLATED ENGLISH VERSION"))
    body = lines[start:end]
    sections, cur = [], None
    for ln in body:
        m = HEAD.match(ln)
        if m and len(ln) < 140:
            cur = {"part": m.group(1), "heading": ln, "clauses": parse_numbers(m.group(2)), "text": []}
            sections.append(cur)
        elif cur:
            cur["text"].append(ln)
    for s in sections:
        t = " ".join(s["text"])
        g = re.search(r"(The government's (latest )?(statement|opinion)|According to the government's|The government's statement|The latest statement of the government)", t)
        p = re.search(r"(It is the (PCJSS's )?(view|opinion) of the PCJSS|It is the PCJSS's view|According to (the )?(opinion|view) of the PCJSS|According to the PCJSS's view|According to opinion of the PCJSS|It is the view of the PCJSS|It is the opinion of the PCJSS|It is the position of the PCJSS|This provision of the Accord has not yet been implemented properly)", t)
        s["gov"] = first_sentence(t, g.start()) if g else None
        s["pcjss"] = first_sentence(t, p.start()) if p else None
        key = s["heading"].split(":")[0].strip()
        if key in OVERRIDES:
            s["pcjss"] = OVERRIDES[key]
    return sections


# Manual readings where the PCJSS verdict is not the first attributed sentence of the section.
# Each override quotes the report; reviewer A04, 2026-12-07.
OVERRIDES = {
    "A.4": "The government's view that this provision has been `fully implemented' is not correct. (PCJSS cites 2000 and 2007 High Court cases; 13 April 2010 High Court verdict stayed by Appellate Division chamber judge; appeals pending.)",
    "D.1": "PCJSS: most economic facilities were provided to 64,609 refugees of 12,222 families through the Task Force, but returnees' lands remain occupied; government claim of full implementation 'not correct' in substance.",
}


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    lines = clean(open(sys.argv[1], encoding="utf-8", errors="replace").read().splitlines())
    wording, acc_text = split_accord(lines)
    sections = split_sections(lines)

    with open(TEXT_OUT, "w", encoding="utf-8") as f:
        f.write("# 1997 CHT Accord — English translation as reprinted in PCJSS report of 2 December 2026 (SRC-BASE-001), pp. 53-66.\n"
                "# The Bangla text signed on 18 Agrahayan 1404 (2 December 1997) is authoritative. Text extracted with pdftotext; layout noise removed.\n\n")
        f.write(acc_text + "\n")

    previous = {}
    if os.path.exists(OUT):
        previous = {r["provision_id"]: r for r in json.load(open(OUT, encoding="utf-8"))}

    rows = []
    expected = {"A": 4, "B": 35, "C": 14, "D": 19}
    for part, n in expected.items():
        for c in range(1, n + 1):
            pid = f"ACC-{part}-{c}"
            hits = [s for s in sections if s["part"] == part and c in s["clauses"]]
            gov = [f"[{s['heading'].split(':')[0]}] {s['gov']}" for s in hits if s["gov"]]
            pcj = [f"[{s['heading'].split(':')[0]}] {s['pcjss']}" for s in hits if s["pcjss"]]
            gcls = {classify(s["gov"]) for s in hits if s["gov"]}
            pcls = {classify(s["pcjss"]) for s in hits if s["pcjss"]}
            if not hits:
                status = "not_assessed"
            elif gcls and pcls and gcls == pcls:
                status = "/".join(sorted(gcls))
            elif pcls:
                status = "disputed: government=" + ("/".join(sorted(gcls)) or "not quoted") + "; PCJSS=" + "/".join(sorted(pcls))
            else:
                status = "unclear"
            rows.append({
                "provision_id": pid,
                "part": part,
                "clause": str(c),
                "original_wording": wording.get((part, c)),
                "responsible_institution": RESPONSIBLE[part],
                "required_action": None,
                "legislative_requirement": LEGISLATIVE[part],
                "administrative_requirement": None,
                "evidence_of_implementation": None,
                "government_assessment": (" | ".join(gov) + " (as quoted in SRC-BASE-001; government document not seen)") if gov else None,
                "pcjss_assessment": (" | ".join(pcj) + " (SRC-BASE-001)") if pcj else ("Not separately discussed in SRC-BASE-001." if not hits else None),
                "independent_assessment": None,
                "current_status": status,
                "outstanding_issues": None,
                "last_reviewed": REVIEW_DATE,
            })

    missing = [r["provision_id"] for r in rows if not r["original_wording"]]
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(rows, f, indent=2, ensure_ascii=False)

    from collections import Counter
    print("clauses:", len(rows), "missing wording:", missing)
    print("sections parsed:", len(sections))
    print("status:", Counter(r["current_status"] for r in rows).most_common())
    changed = [r["provision_id"] for r in rows if r["provision_id"] in previous and previous[r["provision_id"]]["current_status"] != r["current_status"]]
    if changed:
        print("STATUS CHANGED vs previous file (log in claim_assessment_history):", changed)


if __name__ == "__main__":
    main()
