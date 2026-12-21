#!/usr/bin/env python3
"""Build MAP.md from file descriptions and textual references.

The map is generated from the files themselves, so it cannot go stale by hand: purposes come from each
file's own first line of description (a script's docstring, a Lean module's header, a document's title),
and arrows come from the names each program actually mentions.  Run with no argument to rewrite MAP.md,
with --check to fail if MAP.md is not what this script would write or if a program is reached by no
entry point.  Standard library only.
"""
import ast
from collections import Counter
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ENTRY = ["verify.py", "verify_all.py", ".github/workflows/verify.yml", "lean/Main.lean"]
CODE_EXT = (".py", ".yml", ".lean", ".gp", ".toml")
NAME = r"(?:[0-9]+[A-Z]?(?:\.[0-9]+)*|[A-Z][0-9]?(?:\.[0-9]+)*(?:-[A-Z0-9]+)?)\+?(?:[′]|'(?!s\b))?(?![A-Za-z])"
KIND = r"(Theorems?|Thms?\.?|Lemmas?|Propositions?|Props?\.|Corollar(?:y|ies)|Cors?\.|Remarks?)"
LIST_SEPARATOR = r"(?:,\s*(?:(?:and\b|&)\s*)?|&|\band\b)"
RESULT_PAT = re.compile(r"\b" + KIND + r"\s+(" + NAME + r"(?:\s*(?:" + LIST_SEPARATOR + r"|–|-|to)\s*" + NAME + r")*)")
KIND_NORM = [("Theorem", "Th"), ("Lemma", "Lem"), ("Proposition", "Prop"), ("Corollary", "Cor"), ("Remark", "Rem")]


def expand(kind, body):
    """Expand a range within one numbering sequence, keeping compound names such as D3-0+ intact."""
    k = next(full for full, pre in KIND_NORM if kind.startswith(pre))
    out = []
    for part in re.split(r"\s*" + LIST_SEPARATOR + r"\s*", body):
        if re.fullmatch(NAME, part.strip()):          # a single name such as D3-0+ is not a range
            out.append(part.strip())
            continue
        m = re.fullmatch(r"(" + NAME + r")\s*(?:–|-|to)\s*(" + NAME + r")", part.strip())
        if m:
            lo, hi = m.group(1), m.group(2)
            prefix, _, start = lo.rpartition(".")
            end_prefix, _, end = hi.rpartition(".")
            if prefix == end_prefix and start.isdigit() and end.isdigit():
                step = 1 if int(start) <= int(end) else -1
                stem = prefix + "." if prefix else ""
                out.extend(stem + str(i) for i in range(int(start), int(end) + step, step))
                continue
            ml, mh = re.fullmatch(r"([0-9]+)([A-Z])", lo), re.fullmatch(r"([0-9]+)([A-Z])", hi)
            if ml and mh and ml.group(1) == mh.group(1):
                start, end = ord(ml.group(2)), ord(mh.group(2))
                step = 1 if start <= end else -1
                out.extend(ml.group(1) + chr(c) for c in range(start, end + step, step))
                continue
            out += [lo, hi]
        elif part.strip():
            out.append(part.strip())
    return [f"{k} {n}".replace("'", "′") for n in out]


def tracked():
    try:
        if not os.path.exists(os.path.join(ROOT, ".git")):
            raise FileNotFoundError("source archive")
        out = subprocess.run(["git", "ls-files", "-z"], cwd=ROOT, capture_output=True, text=True, check=True).stdout.split("\0")
        files = sorted(f for f in out if f)
    except (OSError, subprocess.CalledProcessError):
        files = []
        for d, dirs, fs in os.walk(ROOT):
            dirs[:] = [name for name in dirs if name not in {".git", "build", "witnesses", ".lake", "__pycache__"}]
            for name in fs:
                relative = os.path.relpath(os.path.join(d, name), ROOT).replace(os.sep, "/")
                if name == ".DS_Store" or name.endswith(".pyc"):
                    continue
                if relative.startswith("sources/") and name.endswith((".pdf", ".txt")):
                    continue
                files.append(relative)
        files.sort()
    if "MAP.md" not in files:
        files = sorted(files + ["MAP.md"])
    return files


def read(f):
    try:
        with open(os.path.join(ROOT, f), encoding="utf-8") as fh:
            return fh.read()
    except Exception:
        return ""


def first_sentence(text):
    text = " ".join(text.strip().split())
    m = re.match(r"(.+?[.:])(?:\s|$)", text)
    return (m.group(1) if m else text)[:180].replace("|", "/")


def heading(text):
    """A title is taken whole (a colon inside it is not an end of sentence)."""
    return " ".join(text.strip().split())[:180].replace("|", "/")


def purpose(f, txt):
    if f == "MAP.md":
        return "This map (generated)."
    if f.endswith(".py"):
        try:
            doc = ast.get_docstring(ast.parse(txt)) or ""
        except SyntaxError:
            doc = ""
        return first_sentence(doc) if doc else "(no docstring)"
    if f.endswith(".lean"):
        m = re.search(r"/-!\s*\n?#\s*(.+)", txt)
        return first_sentence(m.group(1)) if m else "Lean source."
    if f.endswith(".tex"):
        # extracts carry \title[short running title]{long title \\ second line}; the short one is the purpose
        m = re.search(r"\\title\[(.+?)\]\{", txt) or re.search(r"\\title\{(.+?)\}\s*$", txt, re.M)
        return heading(m.group(1)) if m else "TeX source."
    if f.endswith(".md"):
        m = re.search(r"^#\s+(.+)$", txt, re.M)
        return heading(m.group(1)) if m else "Document."
    if f == "lean/lake-manifest.json":
        return "Lake manifest."
    if f.endswith(".json"):
        try:
            import json
            obj = json.loads(txt)
            if isinstance(obj, dict) and obj:
                return f"Stored data ({', '.join(list(obj.keys())[:6])})."
        except Exception:
            pass
        return "Stored data."
    if f.endswith(".gp"):
        m = re.search(r"^\\\\\s*(.+)$", txt, re.M)
        return first_sentence(m.group(1)) if m else "PARI/GP script."
    return {"LICENSE": "License.", "NOTICE": "Notice.", ".gitignore": "Ignore rules.", "requirements.txt": "Python requirements.",
            "CITATION.cff": "Citation metadata.", "lean/lean-toolchain": "Lean toolchain pin.",
            "lean/lake-manifest.json": "Lake manifest.", "lean/lakefile.toml": "Lake build file.",
            ".github/workflows/verify.yml": "CI workflow.",
            ".github/workflows/release-pdfs.yml": "Release PDF & checksum workflow.",
            ".github/ISSUE_TEMPLATE/config.yml": "Issue chooser config (links Discussions, Pages, ERRATA).",
            ".github/ISSUE_TEMPLATE/counterexample.yml": "Issue form for counterexamples or proof gaps.",
            ".github/ISSUE_TEMPLATE/standing-label.yml": "Issue form for standing-label challenges.",
            ".github/ISSUE_TEMPLATE/verifier-defect.yml": "Issue form for broken or vacuous verifiers."}.get(f, "")


def mentions(g_txt, f, source, repeated, paths):
    base = os.path.basename(f)
    if base in g_txt:
        relative = os.path.relpath(f, os.path.dirname(source) or ".").replace(os.sep, "/")
        spellings = {f, relative, "./" + relative}
        if base not in repeated or os.path.dirname(source) == os.path.dirname(f):
            spellings.add(base)
        elif f == base and os.path.join(os.path.dirname(source), base).replace(os.sep, "/") in paths:
            spellings.discard(base)
        for spelling in spellings:
            if re.search(r"(?<![\w./-])" + re.escape(spelling) + r"(?![\w/-]|\.\w)", g_txt):
                return True
    stem, ext = os.path.splitext(base)
    if ext == ".py" and re.search(rf"\b(?:import|from)\s+{re.escape(stem)}\b", g_txt):
        return True
    if ext == ".lean" and re.search(rf"\bimport\s+(?:ResidualObstruction\.)?{re.escape(stem)}\b", g_txt):
        return True
    return False


LEDGER_HEAD = re.compile(r"^(?:#{2,4} |\*\*)((?:Theorem|Lemma|Proposition|Corollary|Remark|Master Spectral Obstruction Theorem)"
                         r"[^(*\n]*?)(?: \(|\.\*\*|\*\*)")


def ledger(ms):
    """The derivation ledger, read from the proofs themselves.  A proof that uses a law of Theorem 2A says so in its
    own words at the step where the law acts ("... of Law 3 ...", "By Law 4."); a proof that rests on classical
    input says "classical" at that step.  A result with no separate proof is its own argument and is read whole.
    Returns the rows (result, laws named, results used that are themselves a law, classical input named) and the
    results whose text names none of these."""
    lines = ms.splitlines()
    heads = [(i, m.group(1).strip()) for i, l in enumerate(lines) for m in [LEDGER_HEAD.match(l)] if m]
    rows, bare = [], []
    for k, (i, name) in enumerate(heads):
        j = heads[k + 1][0] if k + 1 < len(heads) else len(lines)
        j = next((n for n in range(i + 1, j) if lines[n].startswith(("#", "---"))), j)   # stop at the next section
        block = lines[i:j]
        ps = next((n for n, b in enumerate(block) if "**Proof." in b), 0)
        # the proof, not the plain-language account that follows it
        text = "\n".join(b for b in block[ps:] if not b.startswith(("*In words", "*Why it holds", "*What ", "*The ", "*How ")))
        laws = sorted({int(n) for n in re.findall(r"\bLaw ([1-4])\b", text)})
        through = sorted(set(re.findall(r"(Lemma D0|Theorem [RCT]\b)", text)) - {name})
        classical = bool(re.search(r"\b[Cc]lassical\b", text))
        if not (laws or through or classical):
            bare.append(name)
            continue
        rows.append((name, laws, through, classical))
    return rows, bare


def build():
    files = tracked()
    text = {f: read(f) for f in files}
    code = [f for f in files if f.endswith(CODE_EXT)]
    repeated = {name for name, count in Counter(map(os.path.basename, files)).items() if count > 1}
    labels = {f: f if os.path.basename(f) in repeated else os.path.basename(f) for f in files}
    paths = set(files)
    reads = {g: sorted(f for f in files if f != g and mentions(text[g], f, g, repeated, paths)) for g in code}
    read_by = {f: sorted(g for g in code if f in reads[g]) for f in files}
    # reachability of programs from the entry points
    seen, stack = set(), [e for e in ENTRY if e in files]
    while stack:
        g = stack.pop()
        if g in seen:
            continue
        seen.add(g)
        stack += [f for f in reads.get(g, []) if f not in seen]
    programs = [f for f in files if f.endswith((".py", ".gp", ".lean"))]
    unreached = sorted(f for f in programs if f not in seen)
    # results named by each program's own description
    named = {}
    for f in programs:
        head = text[f][:6000] if f.endswith(".lean") else (ast.get_docstring(ast.parse(text[f])) or "" if f.endswith(".py") else text[f][:2000])
        for kind, body in RESULT_PAT.findall(head):
            for name in expand(kind, body):
                named.setdefault(name, set()).add(f)
    groups = [
        ("The work", lambda f: f == "RH_UNIFIED_MANUSCRIPT.md"),
        ("Extracts (sections of the work, kept as standalone papers)", lambda f: f.startswith("shipping_pack/")),
        ("Build", lambda f: f.startswith("bin/")),
        ("Runners and gates", lambda f: f in ("verify.py", "verify_all.py",
                                             "scripts/audit_consistency.py", "scripts/build_map.py")),
        ("Formal proofs", lambda f: f.startswith("lean/")),
        ("Programs", lambda f: f.startswith("scripts/") and f.endswith((".py", ".gp"))),
        ("Stored data", lambda f: f.startswith("scripts/") and f.endswith(".json")),
        ("Views, record and house rules", lambda f: True),
    ]
    out = ["# Map of files and references", "",
           "Follow a reference to find the file a passage names. Comments and documentation count here. "
           "For repeated filenames, a bare name refers to a file in the same directory if available, otherwise to the root file. "
           "For evidence that a check ran, consult its runner and output. Regenerate this map with "
           "`python3 scripts/build_map.py` or compare it with the source using `--check`.", "",
           f"{len(files)} files. Entry points: " + ", ".join(f"`{e}`" for e in ENTRY) + ". "
           + ("Every program occurs on a chain of references from these files." if not unreached
              else "Programs outside those chains: " + ", ".join(unreached)), ""]
    placed = set()
    for title, pred in groups:
        rows = [f for f in files if f not in placed and pred(f)]
        placed.update(rows)
        if not rows:
            continue
        out += [f"## {title} ({len(rows)})", "", "| file | what it is | names | named by |", "|---|---|---|---|"]
        for f in rows:
            r = ", ".join(f"`{labels[x]}`" for x in reads.get(f, [])) or "—"
            b = ", ".join(f"`{labels[x]}`" for x in read_by.get(f, [])) or "—"
            out.append(f"| `{f}` | {purpose(f, text[f])} | {r} | {b} |")
        out.append("")
    out += ["<a id=\"results-named-by-the-programs-that-check-them\"></a>", "",
            "## Results named in program descriptions", "",
            "Names come from Python module docstrings and the opening text of Lean and PARI/GP files. "
            "For a numbered range, the table includes each intervening result in the same sequence. "
            "Consult the cited program for the cases it actually checks.", "",
            "| result | programs |", "|---|---|"]
    def keyf(k):
        return (re.sub(r"^\w+\s+", "", k), k)
    for k in sorted(named, key=keyf):
        out.append(f"| {k} | " + ", ".join(f"`{os.path.basename(x)}`" for x in sorted(named[k])) + " |")
    out.append("")
    # the two lists that show where names and statements have drifted apart
    ms = text.get("RH_UNIFIED_MANUSCRIPT.md", "")
    stated = set()
    for line in ms.splitlines():
        m = re.match(r"(?:#{2,4}\s+|\*\*|\*)" + KIND + r"\s+(" + NAME + r")(?=[\s:(*$]|\.(?!\d))", line)
        if m:
            stated.update(expand(m.group(1), m.group(2)))
        for kind, body in re.findall(r"\[" + KIND + r"\s+(" + NAME + r"(?:\s*,\s*" + NAME + r")*)\s+—", line):
            stated.update(expand(kind, body))
    norm = lambda k: k
    named_n = set(named)
    out += ["## Stated in the manuscript and named by no program's description", "",
            "By name only: a result can still be checked by a program that describes it in other words. "
            "These are the places to look first.", "",
            ", ".join(sorted(stated - named_n, key=keyf)) or "none", "",
            "## Named in a program's description and not a result heading of the manuscript", "",
            "| name | programs |", "|---|---|"]
    for k in sorted(named, key=keyf):
        if norm(k) not in stated:
            short = k.split(" ", 1)[1]
            note = " (an earlier name the manuscript records as subsumed)" if re.search(r"subsuming[^)\n]*`(?:Prop\. |Thm )?" + re.escape(short) + r"`", ms) else ""
            out.append(f"| {k}{note} | " + ", ".join(f"`{os.path.basename(x)}`" for x in sorted(named[k])) + " |")
    out.append("")
    rows, bare = ledger(ms)
    by_law = {n: [r[0] for r in rows if n in r[1]] for n in (1, 2, 3, 4)}
    no_law = [r for r in rows if not r[1] and not r[2]]
    out += ["## Derivation ledger: which law each proof uses", "",
            "Read from the proofs themselves. A law is listed where the proof names it at the step where it acts; "
            "\"classical\" marks a step the proof itself calls classical. "
            "A result listed with no law is produced by classical means, and the calculus reads its statement.", "",
            f"{len(rows)} results. " + "; ".join(f"Law {n} is used in {len(by_law[n])}" for n in (1, 2, 3, 4)) + ". "
            + f"{len(rows) - len(no_law)} proofs use a law, or a result of the monograph that is one (Theorem T, R, C; Lemma D0), "
            f"at a named step; {len(no_law)} use none."
            + (" NAMING NEITHER A LAW NOR A CLASSICAL STEP: " + ", ".join(bare) + "." if bare else ""), "",
            "| result | laws named in the proof | through | classical step named |", "|---|---|---|---|"]
    for name, laws, through, classical in rows:
        out.append(f"| {name} | {', '.join(str(n) for n in laws) or '—'} | {', '.join(through) or '—'} | {'yes' if classical else '—'} |")
    out.append("")
    return "\n".join(out), unreached, bare


def main():
    content, unreached, bare = build()
    path = os.path.join(ROOT, "MAP.md")
    if "--check" in sys.argv:
        cur = read("MAP.md")
        if cur != content:
            print("MAP.md is out of date: run python3 scripts/build_map.py")
            return 1
        if unreached:
            print("programs reached by no entry point: " + ", ".join(unreached))
            return 1
        if bare:
            print("results whose proof names neither a law nor a classical step: " + ", ".join(bare))
            return 1
        print("MAP.md current; every program named on an entry-point reference chain")
        return 0
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(content)
    print(f"wrote MAP.md ({content.count(chr(10))} lines); unreached: {unreached or 'none'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
