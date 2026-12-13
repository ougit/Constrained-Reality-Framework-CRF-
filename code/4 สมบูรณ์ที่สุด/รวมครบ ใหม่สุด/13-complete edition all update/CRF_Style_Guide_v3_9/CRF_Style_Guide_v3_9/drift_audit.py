#!/usr/bin/env python3
"""CRF governance drift audit -- Manifest v2.5 §9.3, standing.

Run at the close of every arc, BEFORE the arc's Part is assembled.
Reports any box or macro declared locally in >= THRESHOLD papers that is
absent from the Preamble of record, and refuses to recommend consolidation
where two papers give the same name different bodies.

  python3 drift_audit.py --preamble <file> --papers <dir> [--threshold 3]
"""
import re, glob, os, argparse
from collections import defaultdict

ap = argparse.ArgumentParser()
ap.add_argument('--preamble', required=True)
ap.add_argument('--papers', required=True, help='directory of standalone .tex')
ap.add_argument('--threshold', type=int, default=3)
a = ap.parse_args()

pre = open(a.preamble, encoding='utf-8', errors='replace').read()
have_box = set(re.findall(r'\\newtcolorbox\{([A-Za-z]+)\}', pre))
have_cmd = set(re.findall(r'\\(?:new|provide|renew)command\{?\\([A-Za-z]+)\}?', pre))

box, cmd, body = defaultdict(set), defaultdict(set), defaultdict(set)
files = sorted(glob.glob(os.path.join(a.papers, '*.tex')))
for f in files:
    t = open(f, encoding='utf-8', errors='replace').read()
    tag = os.path.basename(f)
    pr = t[:t.index('\\begin{document}')] if '\\begin{document}' in t else ''
    for m in re.finditer(r'\\newtcolorbox\{([A-Za-z]+)\}', pr):
        box[m.group(1)].add(tag)
    for m in re.finditer(r'\\(?:new|provide|renew)command\{?\\([A-Za-z]+)\}?\{([^\n]*)\}', pr):
        cmd[m.group(1)].add(tag); body[m.group(1)].add(m.group(2).strip())

print(f"papers scanned      : {len(files)}")
print(f"preamble of record  : {a.preamble}")
print(f"                      {len(have_box)} boxes, {len(have_cmd)} commands")
print(f"threshold           : declared locally in >= {a.threshold} papers\n")

def report(kind, d, have):
    rows = sorted(((k, sorted(v)) for k, v in d.items()
                   if k not in have and len(v) >= a.threshold),
                  key=lambda z: -len(z[1]))
    print(f"=== UNREGISTERED {kind} at or above threshold: {len(rows)} ===")
    for k, v in rows:
        print(f"  {k:14} {len(v):3} papers")
    below = sorted((k, sorted(v)) for k, v in d.items()
                   if k not in have and len(v) < a.threshold and len(v) > 1)
    if below:
        print(f"--- below threshold (reported, not flagged) ---")
        for k, v in below: print(f"  {k:14} {len(v):3} papers")
    return [k for k, _ in rows]

report('BOXES', box, have_box)
flagged = report('COMMANDS', cmd, have_cmd)

conflicts = [(k, sorted(body[k])) for k in flagged if len(body[k]) > 1]
print(f"\n=== DEFINITION CONFLICTS among flagged macros: {len(conflicts)} ===")
if conflicts:
    print("  CONSOLIDATION REFUSED for these -- same name, different bodies:")
    for k, b in conflicts: print(f"    \\{k}: {b}")
else:
    print("  none -- every flagged macro has one body; consolidation is safe")

print("\n=== canonical bodies, ready to paste ===")
for k in flagged:
    if k in body and len(body[k]) == 1:
        print(f"\\providecommand{{\\{k}}}{{{sorted(body[k])[0]}}}   %% {len(cmd[k])} papers")
