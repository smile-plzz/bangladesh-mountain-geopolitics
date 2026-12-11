"""ARS Stage 2.5 / 4.5 integrity audit (Agent A11 role).

Usage: python scripts/integrity_audit.py [paper_path] > out.txt

Checks:
  (a) every CLM-/SRC- identifier cited in the paper exists in evidence/;
  (b) the paper's status wording around each cited claim agrees with the
      claims JSON (flags allegations/unverified claims in unhedged sentences,
      and explicit status labels that differ from the JSON);
  (c) duplicate sources across files (same URL or near-identical title),
      and sources with accessed_directly == false that support high-confidence claims;
  (d) numbers: accord clause counts recomputed from accord_provisions.json,
      and selected figures in the paper checked against claim statements;
  (e) Hatichhara facts across BASE, ORG, COMM and MMR claims.
Output is plain text for the human auditor; the script makes no edits.
"""
import collections
import glob
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAPER = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
    ROOT, "publications", "final-edition", "Baseline_Paper.md")

STATUSES = ["verified", "corroborated", "reported", "contested", "unverified",
            "disputed_attribution"]
HEDGES = re.compile(r"alleg|unverified|accus|said|says|say |claim|told|reported|reportedly|"
                    r"according|describ|call|argu|judg|attribut|blam|interpret|deni|"
                    r"suggest|estimate|stated|statement|demand|asserted|view|read|framing|"
                    r"contend|implied|records|record|gave|gives|counts|count|position|"
                    r"proponents|implies|notes|wrote|stresses|object|reject|vowed|"
                    r"announced|alleges|speculative|insufficient", re.I)


def load(pattern):
    out = {}
    for f in sorted(glob.glob(os.path.join(ROOT, pattern))):
        for rec in json.load(open(f, encoding="utf-8")):
            key = rec.get("claim_id") or rec.get("source_id")
            rec["_file"] = os.path.basename(f)
            if key in out:
                print(f"DUPLICATE ID {key} in {out[key]['_file']} and {rec['_file']}")
            out[key] = rec
    return out


claims = load("evidence/claims/*.claims.json")
sources = load("evidence/sources/*.sources.json")
paper = open(PAPER, encoding="utf-8").read()
body = paper.split("\n## References")[0]

ID_RE = re.compile(r"\b(CLM|SRC)-([A-Z]+)-(\d{3})\b")


def section_of(pos):
    heads = [(m.start(), m.group(1)) for m in re.finditer(r"^#{2,3} (.+)$", paper, re.M)]
    cur = ""
    for p, h in heads:
        if p <= pos:
            cur = h
    return cur


print("=" * 78)
print("(a) IDENTIFIER EXISTENCE")
cited = collections.OrderedDict()
for m in ID_RE.finditer(paper):
    cited.setdefault(m.group(0), []).append(m.start())
missing = [i for i in cited if i not in claims and i not in sources]
print(f"distinct IDs cited: {len(cited)} (claims {sum(1 for i in cited if i.startswith('CLM'))}, "
      f"sources {sum(1 for i in cited if i.startswith('SRC'))}); missing: {missing or 'none'}")
# sources cited in body but absent from the reference table, and vice versa
ref = paper.split("\n## References")[1] if "\n## References" in paper else ""
body_src = {m.group(0) for m in ID_RE.finditer(body) if m.group(1) == "SRC"}
ref_src = {m.group(0) for m in ID_RE.finditer(ref) if m.group(1) == "SRC"}
print("SRC in body not in reference table:", sorted(body_src - ref_src) or "none")
print("SRC in reference table not cited in body:", sorted(ref_src - body_src) or "none")
for s in sorted(ref_src):
    if s in sources and not sources[s].get("accessed_directly", True):
        line = [l for l in ref.splitlines() if s in l][0]
        if "not accessed directly" not in line:
            print(f"  ref table lacks 'not accessed directly' flag: {s}")

print("=" * 78)
print("(b) STATUS WORDING vs CLAIMS JSON")
units = []
for para in re.split(r"\n\s*\n", body):
    for line in para.split("\n"):
        pass
    # split bullets and table rows into own units
    parts = re.split(r"\n(?=- |\| )", para)
    for p in parts:
        units.append(p)
flags = []
for u in units:
    ids = [m.group(0) for m in ID_RE.finditer(u) if m.group(1) == "CLM"]
    if not ids:
        continue
    pos = paper.find(u[:60])
    sec = section_of(pos)
    sentences = re.split(r"(?<=[.;])\s+(?=[A-Z*(])", u)
    for s in sentences:
        sids = [m.group(0) for m in ID_RE.finditer(s) if m.group(1) == "CLM"]
        labels = set(re.findall(r"\b(" + "|".join(STATUSES) + r")\b", s))
        for cid in sids:
            c = claims.get(cid)
            if not c:
                continue
            st, cf, ty = c["verification_status"], c["confidence"], c["claim_type"]
            reasons = []
            if (st == "unverified" or ty in ("allegation", "hypothesis")) and not HEDGES.search(s):
                reasons.append("allegation/unverified claim in sentence without attribution or hedge")
            if labels and st not in labels and not (
                    "unverified" in labels and st in ("verified", "reported") and ty == "official_statement"):
                reasons.append(f"paper label {sorted(labels)} != JSON status")
            if re.search(r"\bestablish|\bdocumented\b", s, re.I) and (
                    st in ("unverified", "contested", "reported") or cf in ("low", "insufficient_evidence")) \
                    and not re.search(r"not (yet )?(been )?(documented|establish)|no documentary|none documents|"
                                      r"does not establish|unverified|alleg|are not", s, re.I):
                reasons.append("'established/documented' wording on weaker claim")
            if reasons:
                flags.append((sec, cid, st, cf, ty, "; ".join(reasons), s.strip()[:220]))
for f in flags:
    print(f"[{f[0]}] {f[1]} status={f[2]} conf={f[3]} type={f[4]}\n   -> {f[5]}\n   \"{f[6]}\"")
print(f"flags: {len(flags)} (heuristic; each adjudicated by hand)")

print("-" * 78)
print("Status/confidence of every cited claim, by section (for manual review)")
seen = set()
for cid, poss in cited.items():
    if cid.startswith("CLM") and cid in claims and cid not in seen:
        seen.add(cid)
        c = claims[cid]
        print(f"{cid}\t{c['verification_status']}\t{c['confidence']}\t{c['claim_type']}\t"
              f"{section_of(poss[0])[:28]}\t{c['statement'][:150]}")

print("=" * 78)
print("(c) SOURCE DUPLICATION AND INDIRECT ACCESS")


def norm_url(u):
    u = (u or "").lower().strip()
    u = re.sub(r"^https?://(www\.)?", "", u).rstrip("/")
    u = re.sub(r"[?#].*$", "", u)
    return u


def norm_title(t):
    return re.sub(r"[^a-z0-9 ]", "", (t or "").lower()).strip()


by_url = collections.defaultdict(list)
by_title = collections.defaultdict(list)
for sid, s in sources.items():
    if s.get("url"):
        by_url[norm_url(s["url"])].append(sid)
    by_title[norm_title(s.get("title"))[:60]].append(sid)
groups = {}
for k, v in list(by_url.items()) + list(by_title.items()):
    if len(v) > 1 and k:
        groups[tuple(sorted(v))] = k
for g, k in sorted(groups.items()):
    print("  DUP:", ", ".join(g), "|", sources[g[0]]["title"][:90], "|", k[:80])
# known duplicates not caught by URL/title: the PCJSS 2026 report and its project parse;
# the Accord English text, recorded three times from the same reprint in that report
for g in [("SRC-BASE-001", "SRC-STATE-002"), ("SRC-COMM-021", "SRC-HIST-003", "SRC-STATE-001")]:
    groups[g] = "manual: same document"
    print("  DUP (manual):", ", ".join(g))
print(f"duplicate groups: {len(groups)}")
nd = {sid for sid, s in sources.items() if s.get("accessed_directly") is False}
print(f"sources not accessed directly: {len(nd)} of {len(sources)}")
for cid, c in claims.items():
    if c["confidence"] != "high":
        continue
    ev = [e["source_id"] for e in c.get("evidence", [])]
    if ev and all(e in nd for e in ev):
        print(f"  HIGH-CONF claim rests only on indirect sources: {cid} [{c['verification_status']}] "
              f"{ev} :: {c['statement'][:110]}")
    elif any(e in nd for e in ev):
        print(f"  high-conf claim partly on indirect sources: {cid} indirect={[e for e in ev if e in nd]} "
              f"direct={[e for e in ev if e not in nd]}")

# map each source to a duplicate-group representative (union-find over URL/title groups)
parent = {sid: sid for sid in sources}
def find(x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]; x = parent[x]
    return x
for g in groups:
    for o in g[1:]:
        parent[find(o)] = find(g[0])
print(f"source records {len(sources)}; distinct works after de-duplication {len({find(x) for x in sources})}")
print("-" * 78)
print("Claims graded verified/corroborated that rest on ONE distinct work (after de-duplication)")
for cid, c in claims.items():
    ev = [e["source_id"] for e in c.get("evidence", []) if e["source_id"] in sources]
    works = {find(e) for e in ev}
    if c["verification_status"] == "corroborated" and len(works) < 2:
        print(f"  {cid} corroborated/{c['confidence']}/{c['claim_type']} works={len(works)} ev={ev} :: {c['statement'][:100]}")
    if len(ev) != len(set(ev)):
        print(f"  {cid} lists the same source twice: {ev}")
    if len(set(ev)) > len(works):
        print(f"  {cid} cites duplicate records of one work as separate evidence: {ev}")
print("Claims graded verified/corroborated resting only on sources not accessed directly")
for cid, c in claims.items():
    ev = [e["source_id"] for e in c.get("evidence", [])]
    if ev and all(e in nd for e in ev) and c["verification_status"] in ("verified", "corroborated"):
        print(f"  {cid} {c['verification_status']}/{c['confidence']} {ev}")

# evidence referencing source IDs that do not exist
for cid, c in claims.items():
    for e in c.get("evidence", []):
        if e["source_id"] not in sources:
            print(f"  claim {cid} cites missing source {e['source_id']}")

print("=" * 78)
print("(d) NUMBERS")
prov = json.load(open(os.path.join(ROOT, "research/military-and-government/accord_provisions.json"),
                      encoding="utf-8"))
print("parts:", dict(collections.Counter(p["part"] for p in prov)), "total", len(prov))
gov, pc = collections.Counter(), collections.Counter()
both_impl, disputed, unclear, notass, gi_pn = [], 0, [], 0, 0
for p in prov:
    st = p["current_status"]
    if st == "not_assessed":
        notass += 1
        continue
    if st == "implemented":
        both_impl.append(p["part"] + "." + p["clause"]); gov["implemented"] += 1; pc["implemented"] += 1
        continue
    if st == "unclear":
        unclear.append(p["part"] + "." + p["clause"]); gov["unclear"] += 1; pc["unclear"] += 1
        continue
    disputed += 1
    g = re.search(r"government=([^;]+)", st).group(1)
    q = re.search(r"PCJSS=(.+)", st).group(1)
    gov["mixed" if "/" in g else g] += 1
    q2 = "mixed" if "/" in q else ("inadequately/not_fully" if q in ("inadequately_implemented",
                                                                       "not_fully_implemented") else q)
    pc[q2] += 1
    if g == "implemented" and q == "not_implemented":
        gi_pn += 1
print(f"discussed {72 - notass}, not assessed {notass}, both implemented {both_impl}, "
      f"disputed {disputed}, unclear {unclear}")
print("PCJSS verdicts:", dict(pc), "sum", sum(pc.values()))
print("Government (as quoted):", dict(gov), "sum", sum(gov.values()))
print("gov implemented & PCJSS not implemented:", gi_pn)
print("PCJSS not-implemented-or-worse share of 72:", round((72 - notass - len(both_impl) - len(unclear)) / 72 * 100, 1))

checks = [
    ("CLM-COMM-008", ["1.84"]), ("CLM-COMM-009", ["41", "57.6", "48.9", "49.9"]),
    ("CLM-COMM-002", ["1.65"]), ("CLM-COMM-001", ["3", "4"]), ("CLM-HIST-025", ["100,000"]),
    ("CLM-HIST-026", ["54,000", "40"]), ("CLM-HIST-028", ["40,000"]), ("CLM-HIST-040", ["400,000"]),
    ("CLM-HIST-043", ["30", "50"]), ("CLM-COMM-010", ["10", "49"]), ("CLM-HIST-046", ["50", "200"]),
    ("CLM-HIST-055", ["12", "1,000"]), ("CLM-HIST-059", ["13", "30"]), ("CLM-HIST-048", ["8,500", "2,500"]),
    ("CLM-HIST-062", ["64,000"]), ("CLM-HIST-066", ["2,000"]), ("CLM-STATE-056", ["65", "3", "4"]),
    ("CLM-STATE-057", ["48"]), ("CLM-STATE-058", ["25", "18", "29", "24", "14", "34"]),
    ("CLM-BASE-014", ["25", "18", "29"]), ("CLM-ORG-012", ["16", "4", "15"]), ("CLM-BASE-005", ["16", "15"]),
    ("CLM-STATE-011", ["70", "172", "200", "35"]), ("CLM-STATE-012", ["31", "500", "101", "545"]),
    ("CLM-BASE-016", ["101", "17"]), ("CLM-STATE-013", ["152", "543"]), ("CLM-STATE-016", ["240"]),
    ("CLM-STATE-048", ["22,000"]), ("CLM-BASE-019", ["22,000"]), ("CLM-STATE-029", ["22"]),
    ("CLM-COMM-060", ["four", "142"]), ("CLM-COMM-049", ["100"]), ("CLM-COMM-050", ["142", "59", "80", "three"]),
    ("CLM-COMM-053", ["1,000", "4,000"]), ("CLM-BASE-053", ["76", "199"]), ("CLM-ORG-043", ["627"]),
    ("CLM-ORG-045", ["372", "316", "308", "471"]), ("CLM-STATE-074", ["372", "316"]),
    ("CLM-BASE-026", ["372", "316"]), ("CLM-ORG-046", ["3", "4"]), ("CLM-ORG-048", ["1,000", "1,200"]),
    ("CLM-MMR-013", ["14", "17"]), ("CLM-MMR-008", ["20"]), ("CLM-MMR-036", ["328"]),
    ("CLM-MMR-042", ["1,206,528"]), ("CLM-MMR-043", ["150,000"]), ("CLM-MMR-058", ["70"]),
    ("CLM-MMR-062", ["270"]), ("CLM-MMR-064", ["2,000"]), ("CLM-BASE-063", ["12", "nine"]),
    ("CLM-BASE-028", ["four"]), ("CLM-COMM-019", ["50", "eleven"]), ("CLM-HIST-017", ["97"]),
    ("CLM-COMM-042", []), ("CLM-STATE-007", ["third"]), ("CLM-ORG-055", []),
]
for cid, nums in checks:
    c = claims.get(cid)
    if not c:
        print(f"  {cid}: MISSING"); continue
    txt = c["statement"] + " " + (c.get("confidence_rationale") or "") + " " + \
        " ".join(e.get("excerpt") or "" for e in c.get("evidence", []))
    miss = [n for n in nums if not re.search(r"(?<![\d.,])" + re.escape(n) + r"(?![\d])", txt, re.I)]
    print(f"  {cid} [{c['verification_status']}/{c['confidence']}] "
          f"{'OK' if not miss else 'NOT FOUND: ' + str(miss)} :: {c['statement'][:140]}")

print("=" * 78)
print("(e) HATICHHARA FACTS ACROSS FILES")
kw = re.compile(r"Hatichhara|Hati Chhara|3 December 2026|Bilaichhari|Belaichhari|tri-junction", re.I)
for cid, c in claims.items():
    blob = c["statement"] + " " + (c.get("subject") or "")
    if kw.search(blob) or (cid.startswith(("CLM-BASE-02", "CLM-BASE-03")) and int(cid[-3:]) in range(27, 37)):
        print(f"  {cid} [{c['verification_status']}/{c['confidence']}/{c['claim_type']}] {c['statement'][:230]}")
