#!/usr/bin/env python3
"""Minimal Gherkin acceptance-criteria linter (no dependencies).
Usage: python lint_gherkin.py <file-or-folder> [...]
Exit code 1 if any error is found."""
import re, sys, pathlib

VAGUE = ["fast", "quickly", "quick", "minimum delay", "user-friendly", "user friendly", "appropriate", "appropriately",
         "easy", "easily", "robust", "immediately", "as soon as possible", "asap", "efficient", "seamless", "intuitive", "etc"]
STEP = re.compile(r"^\s*(Given|When|Then|And|But|\*)\s+(.*)$")
SCEN = re.compile(r"^\s*(Scenario|Scenario Outline|Example):\s*(.*)$")

def lint(path):
    errs, warns = [], []
    lines = path.read_text(encoding="utf-8").splitlines()
    if not any(l.strip().startswith("Feature:") for l in lines):
        errs.append("missing 'Feature:' line")
    scenarios, cur, tags, pending = [], None, [], []
    for n, raw in enumerate(lines, 1):
        l = raw.strip()
        if l.startswith("@"):
            pending += l.split(); continue
        m = SCEN.match(raw)
        if m:
            cur = {"name": m.group(2) or "(unnamed)", "line": n, "tags": pending, "seq": [], "then": []}
            scenarios.append(cur); pending = []; continue
        if l.startswith(("Background:", "Feature:", "Rule:")):
            cur = {"bg": True, "seq": [], "then": []} if l.startswith("Background:") else None; pending = []; continue
        s = STEP.match(raw)
        if s and cur is not None:
            kw, text = s.group(1), s.group(2)
            if kw in ("And", "But", "*"):
                if not cur["seq"]:
                    errs.append("line %d: '%s' with no previous step" % (n, kw)); continue
                kw = cur["seq"][-1]
            cur["seq"].append(kw)
            if kw == "Then": cur["then"].append((n, text))
            low = " " + text.lower() + " "
            for v in VAGUE:
                if re.search(r"[^a-z]" + re.escape(v) + r"[^a-z]", low) and not re.search(r"\d|tbc|proposed", low):
                    errs.append("line %d: vague term '%s' without a number, (proposed) or TBC" % (n, v))
    real = [s for s in scenarios if not s.get("bg")]
    if not 3 <= len(real) <= 7:
        errs.append("%d scenarios; expected 3-7" % len(real))
    if not any("@negative" in s["tags"] for s in real):
        errs.append("no scenario tagged @negative")
    for s in real:
        seq = s["seq"]; where = "scenario '%s' (line %d)" % (s["name"], s["line"])
        if seq.count("When") != 1:
            errs.append("%s: needs exactly one When, found %d" % (where, seq.count("When")))
        if "Then" not in seq:
            errs.append("%s: no Then step" % where)
        if seq and seq[0] == "Then":
            errs.append("%s: starts with Then" % where)
        order = [k for i, k in enumerate(seq) if i == 0 or k != seq[i - 1]]
        if order not in (["Given", "When", "Then"], ["When", "Then"]):
            warns.append("%s: step order %s" % (where, "->".join(order)))
    return errs, warns

def main(args):
    files = []
    for a in args or ["output/features"]:
        p = pathlib.Path(a)
        files += sorted(p.rglob("*.feature")) if p.is_dir() else [p]
    if not files:
        print("No .feature files found"); return 1
    total = 0
    for f in files:
        e, w = lint(f); total += len(e)
        print("%s %s: %d error(s), %d warning(s)" % ("FAIL" if e else "PASS", f, len(e), len(w)))
        for x in e: print("   ERROR  " + x)
        for x in w: print("   WARN   " + x)
    print("Summary: %d file(s), %d error(s)" % (len(files), total))
    return 1 if total else 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
