#!/usr/bin/env python3
"""
crf_index_gen_v2_1.py — CRF Complete Index registry-block generator.
(v2.1 BUGFIX: double-escaping of already-escaped & broke longtable rows.)

WHY THIS EXISTS
---------------
The Index went stale because per-paper zcbox blocks were hand-written. At 167
papers, hand-maintenance failed: 92 of 167 papers had no zcbox at all, and
Parts K/M/N/P had table rows but no section. Anything hand-copied from source
WILL drift. So the Index's instrument layer is GENERATED, never typed.

Run this at every Part assembly. It reads the .tex sources as the single source
of truth and emits LaTeX blocks for paste into the Index:

  1. Master Paper Ledger   — one row per ZC paper (replaces 167 hand zcboxes)
  2. Atomic Status Ledger  — every atomic ID: tier, home Part, version
  3. Gap Lifecycle Ledger  — every GAP: opened by / closed|reframed|dissolved by
  4. Constants Block       — T-canonical constants and load-bearing identities
  5. Symbol Collision Reg. — symbols carrying more than one meaning

USAGE
  python3 crf_index_gen.py --parts <dir> --zc <dir> --out <dir>

DISCIPLINE
  - Source-first (PWA-4): reads .tex, never memory.
  - No invention: a field it cannot find is emitted as "--", never guessed.
  - Append-only truth: it reports what source says, including contradictions.
"""

import argparse
import os
import re
import glob
from collections import defaultdict

# ── Atomic-unit prefixes recognised across the corpus ────────────────────
TIERS = {
    'DEF': 'Definition', 'LEM': 'Lemma', 'THM': 'Theorem', 'COR': 'Corollary',
    'FIND': 'Finding', 'OBS': 'Observation', 'HYP': 'Hypothesis',
    'CONJ': 'Conjecture', 'CLM': 'Claim', 'PRED': 'Prediction',
    'NOT': 'Not-Result', 'PM': 'Phase Misalignment', 'GAP': 'Gap',
    'BLOCK': 'Blocking Premise', 'FALSIFY': 'Falsification',
}
ID_RE = re.compile(
    r'\b((?:' + '|'.join(TIERS) + r')-(?:ZC|Z|TC|HG|MB|RN|K)[\w.]*-?\d+[a-z]?)\b'
)
ZCID_RE = re.compile(r'\b((?:' + '|'.join(TIERS) + r')-ZC(\d+)-(\d+)[a-z]?)\b')

# Gap-lifecycle verbs, in priority order (a later verdict overrides an earlier)
LIFECYCLE = [
    ('CLOSED',    r'\bCLOSED\b|\bclos(?:es|ed|ure)\b'),
    ('REFRAMED',  r'\bREFRAMED\b|\breframe[ds]?\b'),
    ('DISSOLVED', r'\bDISSOLVED\b|\bdissolve[ds]?\b'),
    ('RETIRED',   r'\bRETIRED\b|\bretire[ds]?\b'),
    ('NARROWED',  r'\bNARROWED\b|\bnarrow(?:s|ed)\b'),
    ('ADVANCED',  r'\bADVANCED\b|\badvance[ds]?\b'),
]


def read(path):
    with open(path, encoding='utf-8', errors='replace') as fh:
        return fh.read()


def body_of(text):
    """Return only the document body — header comments are not atomic units."""
    i = text.find(r'\begin{document}')
    return text[i:] if i >= 0 else text


def scan_parts(part_dir, index_path=None):
    """Locate each ZC paper's home Part.

    The corpus has three heading eras (\\subsection{ZCnn}, EMBEDDED markers,
    and Parts K/L/O which head no papers at all), so no single heading pattern
    finds them. Atomic IDs are the one invariant: a paper's units carry its own
    number, so the Part containing THM-ZC158-01 is ZC158's home. Papers older
    than the atomic-ID convention are recovered from the Index Volume Row table,
    which records Part -> ZC-range. Anything neither source knows is reported
    as unlocated -- never guessed.
    """
    home, part_meta = {}, {}
    tally = {}          # zc -> {part_letter: (n_units, version)}
    for path in sorted(glob.glob(os.path.join(part_dir, '*Part_*.tex'))):
        base = os.path.basename(path)
        m = re.search(r'Part_([A-Z])', base)
        v = re.search(r'v17_(\d+)', base)
        if not m:
            continue
        letter = m.group(1)
        ver = f"v17.{v.group(1)}" if v else '--'
        if letter in part_meta and part_meta[letter] >= ver:
            continue          # a bugfix release supersedes its base
        part_meta[letter] = ver
        text = read(path)
        for zc in set(re.findall(
                r'(?:' + '|'.join(TIERS) + r')-ZC(\d+)-\d+', text)):
            n = len(set(re.findall(
                r'(?:' + '|'.join(TIERS) + r')-ZC' + zc + r'-\d+', text)))
            tally.setdefault(int(zc), {})[letter] = (n, ver)

    # A paper's home Part DECLARES its units (many); a citing Part merely
    # MENTIONS one or two. Attribute by weight of declaration, not by version --
    # otherwise a later Part that cites ZC151 once would steal it from Part Q.
    for zc, byletter in tally.items():
        letter = max(byletter, key=lambda L: byletter[L][0])
        home[zc] = (letter, byletter[letter][1])

    # Fallback: the Volume Row table (Part | Roman | ZC-range) for early papers.
    if index_path and os.path.exists(index_path):
        idx = read(index_path)
        for row in re.finditer(
                r'Part ([A-Z]) & [^&]* & ZC(\d+)--(?:ZC)?(\d+)', idx):
            letter, lo, hi = row.group(1), int(row.group(2)), int(row.group(3))
            for z in range(lo, hi + 1):
                home.setdefault(z, (letter, 'legacy'))
    return home, part_meta


def scan_papers(zc_dirs, part_dir):
    """Read every ZC paper. Standalone .tex where one exists; otherwise harvest
    the paper out of the Part that embeds it. 142 of 167 papers exist only
    inside Parts, so a standalone-only scan would miss most of the corpus."""
    papers = {}

    # (1) Standalone papers -- richest source, preferred.
    for d in zc_dirs:
        for path in sorted(glob.glob(os.path.join(d, 'CRF_ZC*.tex'))):
            m = re.search(r'CRF_ZC(\d+)_([A-Za-z0-9]+)_v(\d+)',
                          os.path.basename(path))
            if not m:
                continue
            n, slug, ver = int(m.group(1)), m.group(2), int(m.group(3))
            if n in papers and papers[n]['ver'] >= ver:
                continue
            body = body_of(read(path))
            papers[n] = dict(
                ver=ver, source='standalone', body=body,
                title=re.sub(r'(?<!^)(?=[A-Z])', ' ', slug).strip(),
                units=sorted(set(i for i, num, _ in ZCID_RE.findall(body)
                                 if int(num) == n)),
                gaps=sorted(set(re.findall(r'GAP-ZC\d+-\d+', body))))

    # (2) Papers embedded in Parts. Titles are read from whichever heading the
    #     Part's era used; units are attributed by the paper's own ID number.
    title_pats = [
        r'\\subsection\*?\{ZC%d\s*-+\s*([^}]+)\}',
        r'EMBEDDED: ZC%d[^\n]*\n%%%% source: CRF_ZC%d_([A-Za-z0-9]+)_v',
        r'\\textbf\{ZC%d\s*-+\s*([^}]+)\}',
    ]
    for path in sorted(glob.glob(os.path.join(part_dir, '*Part_*.tex'))):
        text = read(path)
        for zc in set(int(x) for x in re.findall(
                r'(?:' + '|'.join(TIERS) + r')-ZC(\d+)-\d+', text)):
            if zc in papers and papers[zc]['source'] == 'standalone':
                continue
            units = sorted(set(
                i for i, num, _ in ZCID_RE.findall(text) if int(num) == zc))
            title = '--'
            for pat in title_pats:
                try:
                    p = pat % ((zc, zc) if pat.count('%d') == 2 else (zc,))
                except TypeError:
                    continue
                m = re.search(p, text)
                if m:
                    t = m.group(1)
                    if '_' in t or t.isalnum():        # slug form
                        t = re.sub(r'(?<!^)(?=[A-Z])', ' ', t).strip()
                    title = re.sub(r'\s+', ' ', t).strip()
                    break
            prev = papers.get(zc)
            if prev is None or len(units) > len(prev['units']):
                papers[zc] = dict(ver=1, source='embedded', body=text,
                                  title=title, units=units, gaps=[])
    return papers


def gap_lifecycle(papers, part_dir):
    """Collect the EVIDENCE for each gap's fate. Deliberately does NOT decide.

    Three auto-verdict schemes were tried and all three produced wrong answers
    (crediting a citing paper as the closer; crediting a paper older than the
    gap; contradicting Part tables that state two different statuses at two
    points in the same Part). The corpus simply does not encode gap verdicts
    consistently enough to derive them: some Parts use a structured
    "GAP-x & Verdict & reason" row, most state the verdict only in prose, and
    prose routinely cites an OLD verdict while announcing a NEW one.

    So this function reports what is checkable -- who opened the gap, which
    papers speak about it, and any structured verdict rows found -- and marks
    the status UNRATIFIED wherever the sources disagree or are silent. The
    author ratifies; the generator never guesses. A wrong "CLOSED" in an index
    is worse than an honest "UNRATIFIED": it retires a live question.
    """
    VERDICT = (r'(Closed|Dissolved|Reframed|Retired|Advanced|Narrowed|Open)')
    opened, mentions, rows = {}, defaultdict(set), defaultdict(set)

    for n in sorted(papers):
        body = papers[n]['body']
        for gid in set(re.findall(r'GAP-ZC(\d+)-(\d+)', body)):
            gap = f"GAP-ZC{gid[0]}-{gid[1]}"
            if int(gid[0]) == n:
                opened.setdefault(gap, n)
            mentions[gap].add(n)

    # Cross-numbered gaps: a paper may OPEN a gap named for a DIFFERENT paper,
    # because a gap ID names the paper the question BELONGS to, not the paper
    # that raised it. GAP-ZC110-02 (the limit-cycle amplitude) is opened by
    # ZC125 via DEF-ZC125-01 -- the number-match rule above can never see it,
    # and the gap surfaces as an orphan row with "--" for opened-by. Do not
    # repair such rows by writing a Part name into the opened-by field: a Part
    # is an address, not an actor. Read the declaration instead.
    DECLARE = re.compile(
        r'((?:DEF|THM|COR|FIND|OBS)-ZC(\d+(?:\.\d+)?)-\d+)'   # the declaring unit
        r'[^.]{0,160}?'
        r'\bregisters?\b[^.]{0,120}?'                           # "registers ... as"
        r'(GAP-ZC\d+-\d+)', re.I)
    for n in sorted(papers):
        for m in DECLARE.finditer(papers[n]['body']):
            gap, owner = m.group(3), int(float(m.group(2)))
            if gap not in opened:
                opened[gap] = owner

    # Structured verdict rows, where a Part bothered to tabulate one.
    for path in sorted(glob.glob(os.path.join(part_dir, '*Part_*.tex'))):
        text = read(path)
        for m in re.finditer(
                r'(GAP-[A-Z0-9\-]+)\s*&\s*' + VERDICT + r'\s*&', text, re.I):
            rows[m.group(1).strip()].add(m.group(2).capitalize())

    # Ratification rows (state-row convention, Register v2.24):
    #   \texttt{GAP-x} & <before> $\to$ <AFTER-STATE ...> & by ZCnn & anchor
    # ONLY the RIGHT side of the arrow is a state; the left side is history.
    # This is the structural fix for the before/after-table trap that defeated
    # all three v1 auto-verdict schemes. Author-ratified rows OVERRIDE any
    # incidental tabulation found by the legacy pass above.
    ratified = {}
    RSTATE = re.compile(
        r'\\texttt\{(GAP-[A-Za-z0-9\-\.]+?)(\([a-z0-9]+\))?\}'
        r'\s*&([^&]*?)\$\\to\$\s*'
        r'(NEAR-CLOSED|PARTIALLY\s+CLOSED|CLOSED|REFRAMED|'
        r'DISSOLVED|RETIRED|OPEN)'
        r'(\((?:[^()$]|\$[^$]*\$)*\))?'      # optional qualifier (R_0), (algebraic)
        r'([^&]*)', re.I)                        # rest of cell (successor lives here)
    for path in sorted(glob.glob(os.path.join(part_dir, '*Part_*.tex'))):
        text = read(path)
        for m in RSTATE.finditer(text):
            gid, sub = m.group(1).strip(), m.group(2)
            state = re.sub(r'\s+', ' ', m.group(4).upper())
            if sub:
                # Sub-item verdicts do not set the parent's ledger status;
                # the sub-item's fate is carried in the Part row itself.
                continue
            qual = m.group(5) or ''
            if state == 'CLOSED' and qual:
                q = re.sub(r'[\\${}]', '', qual)[1:-1].strip()
                if 0 < len(q) <= 18:
                    state = 'CLOSED(%s)' % q
            succ = re.search(r'successor\s+(GAP-[A-Za-z0-9\-\.]+)',
                             m.group(6) or '')
            if succ:
                state += ' $\\to$ ' + succ.group(1)
            if gid in ratified and ratified[gid] != state:
                ratified[gid] = 'CONFLICT (' + '/'.join(
                    sorted({ratified[gid], state})) + ')'
            else:
                ratified[gid] = state

    return opened, mentions, rows, ratified


def harvest_titles(index_path):
    """Reclaim the hand-written titles already in the Index (zcbox titles and
    \\subsection headings). No-Loss: reuse the hand-work rather than discard it."""
    titles = {}
    if not index_path or not os.path.exists(index_path):
        return titles
    idx = read(index_path)
    # NB: [^}]+ stops at the first brace, which truncates any title containing
    # math like ${\rm CRF}$. Allow balanced inner braces one level deep.
    for pat in (r'\\subsection\{ZC(\d+)[^-]*-+\s*((?:[^{}]|\{[^{}]*\})+)\}',
                r'\\begin\{zcbox\}\[title=\{ZC(\d+)[^:]*:\s*((?:[^{}]|\{[^{}]*\})+)\}'):
        for m in re.finditer(pat, idx):
            n = int(m.group(1))
            t = re.sub(r'\s*\(Part [^)]*\)\s*$', '', m.group(2)).strip()
            titles.setdefault(n, re.sub(r'\s+', ' ', t))
    return titles


def tex_escape(s):
    """Escape only what is unsafe in a table cell -- and never touch math.

    Titles harvested from the Index are real LaTeX ($\\Gamma_{\\rm CRF}$), so
    blanket-escaping "_" would corrupt them. We escape & and # always, and
    escape % and _ only outside math. Unbalanced $ (from a title truncated at a
    brace by the old Index) is dropped rather than shipped broken.
    """
    if s.count('$') % 2:                 # truncated math -- strip it, keep prose
        s = s.replace('$', '')
        s = re.sub(r'\\[a-zA-Z]+\s*', '', s)
        s = re.sub(r'[{}_^]', '', s)
    parts = re.split(r'(\$[^$]*\$)', s)   # keep math spans verbatim
    out = []
    for p in parts:
        if p.startswith('$') and p.endswith('$') and len(p) > 1:
            out.append(p)
        else:
            # BUGFIX v2.1: do not escape a character that is ALREADY escaped.
            # Titles harvested from the Index may contain \& ; blanket
            # replacement produced \\& , which longtable reads as a ROW BREAK,
            # giving a row with one column too many and "Dimension too large"
            # at \end{longtable}.  Negative lookbehind on a preceding backslash.
            for a, b in [('&', r'\&'), ('%', r'\%'), ('#', r'\#'), ('_', r'\_')]:
                p = re.sub(r'(?<!\\)' + re.escape(a), b.replace('\\', '\\\\'), p)
            out.append(p)
    return ''.join(out)


def emit_paper_ledger(papers, home):
    rows = []
    for n in sorted(papers):
        p = papers[n]
        letter, ver = home.get(n, ('--', '--'))
        units = p['units']
        # compress unit list: THM-ZC158-01,02 -> THM-01,02
        by_tier = defaultdict(list)
        for u in units:
            m = re.match(r'([A-Z]+)-ZC\d+-(\d+[a-z]?)', u)
            if m:
                by_tier[m.group(1)].append(m.group(2))
        usum = '; '.join(
            f"{t}-{','.join(v)}" for t, v in sorted(by_tier.items())
        ) or '--'
        rows.append(
            f"ZC{n} & {tex_escape(p['title'])} & {letter} & "
            f"{tex_escape(usum)} & {ver} \\\\"
        )
    return rows


def emit_atomic_ledger(papers, home):
    rows = []
    for n in sorted(papers):
        letter, ver = home.get(n, ('--', '--'))
        for u in papers[n]['units']:
            pre = u.split('-')[0]
            rows.append(
                f"\\texttt{{{tex_escape(u)}}} & {TIERS.get(pre, pre)} & "
                f"ZC{n} & {letter} & {ver} \\\\"
            )
    return rows


def emit_gap_ledger(opened, mentions, rows, home, ratified=None):
    ratified = ratified or {}
    out = []
    gaps = sorted(set(list(opened) + list(mentions) + list(rows)),
                  key=lambda g: [int(x) for x in re.findall(r'\d+', g)] or [0])
    for g in gaps:
        op = opened.get(g)
        op_s = f"ZC{op}" if op else '--'
        if g in ratified:
            # Author-ratified state row (Register v2.24) wins outright.
            status = ratified[g]
        else:
            verdicts = rows.get(g, set())
            if len(verdicts) == 1:
                status = verdicts.pop().upper()
            elif len(verdicts) > 1:
                status = 'CONFLICT (' + '/'.join(sorted(v.upper()
                                                        for v in verdicts)) + ')'
            else:
                status = 'UNRATIFIED'
        others = sorted(n for n in mentions.get(g, set()) if n != op)
        seen = ', '.join(f"ZC{n}" for n in others[:6]) or '--'
        if len(others) > 6:
            seen += ', ...'
        letter = home.get(op, ('--',))[0] if op else '--'
        out.append(f"\\texttt{{{tex_escape(g)}}} & {op_s} & {letter} & "
                   f"{tex_escape(status)} & {seen} \\\\")
    return out


def wrap_table(title, header, rows, colspec, note='', chunk=120):
    """v2.1: emit long ledgers as successive longtables of at most `chunk`
    data rows.  A single longtable of ~200 rows inside the Index preamble
    raises "Dimension too large" at \\end{longtable}; the table alone is fine,
    so the failure is an interaction and it will recur as the corpus grows.
    Chunking is the fix, applied here rather than by hand in the Index."""
    if len(rows) <= chunk:
        return _one_table(title, header, rows, colspec, note)
    out = []
    n = (len(rows) + chunk - 1) // chunk
    for k in range(n):
        part = rows[k*chunk:(k+1)*chunk]
        t = title if k == 0 else f'{title} \\emph{{(cont. {k+1}/{n})}}'
        nt = note if k == n-1 else ''
        out.append(_one_table(t, header, part, colspec, nt))
    return '\n\n'.join(out)


def _one_table(title, header, rows, colspec, note=''):
    """v2.1 BUGFIX: the longtable is emitted OUTSIDE the contentsbox.

    A longtable inside a breakable tcolorbox raises "Dimension too large" at
    \\end{longtable} as soon as the table spans pages -- the box and the table
    each want to own the page-breaking.  The heading and the note stay in the
    box (that is what the box is for); the ledger itself is a plain longtable
    on the page.  Verified: the same rows compile clean outside the box.
    """
    head = ' & '.join(f"\\textbf{{{h}}}" for h in header)
    body = '\n'.join(rows)
    note_tex = (f"\n\n\\begin{{contentsbox}}[title={{Note}}]\n\\sloppy\n"
                f"\\footnotesize\\emph{{{note}}}\n\\end{{contentsbox}}") if note else ''
    return f"""
\\begin{{contentsbox}}[title={{{title}}}]
\\sloppy
\\footnotesize {len(rows)} rows, generated from \\texttt{{.tex}} source.
\\end{{contentsbox}}

{{\\footnotesize
\\setlength{{\\tabcolsep}}{{3pt}}
\\renewcommand{{\\arraystretch}}{{1.1}}
\\raggedright
\\begin{{longtable}}{{{colspec}}}
\\toprule
{head} \\\\
\\midrule
\\endfirsthead
\\toprule
{head} \\\\
\\midrule
\\endhead
\\bottomrule
\\endfoot
{body}
\\end{{longtable}}
}}{note_tex}
"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--parts', required=True)
    ap.add_argument('--zc', nargs='+', required=True)
    ap.add_argument('--out', required=True)
    ap.add_argument('--index', default=None,
                    help='Existing Index .tex, for legacy Part fallback')
    a = ap.parse_args()

    home, part_meta = scan_parts(a.parts, a.index)
    papers = scan_papers(a.zc, a.parts)
    for n, t in harvest_titles(a.index).items():
        if n in papers and papers[n]['title'] in ('--', ''):
            papers[n]['title'] = t
    opened, mentions, rows, ratified = gap_lifecycle(papers, a.parts)

    os.makedirs(a.out, exist_ok=True)

    blocks = []
    blocks.append(wrap_table(
        'Master Paper Ledger --- every ZC paper, one row',
        ['Paper', 'Title', 'Part', 'Atomic units', 'Ver'],
        emit_paper_ledger(papers, home),
        'p{1.1cm}p{4.6cm}p{0.8cm}p{4.9cm}p{1.3cm}',
        note='Generated by \\texttt{crf\\_index\\_gen.py} from \\texttt{.tex} '
             'source. Do not hand-edit --- regenerate.'))

    blocks.append(wrap_table(
        'Atomic Status Ledger --- every registered unit',
        ['ID', 'Kind', 'Paper', 'Part', 'Ver'],
        emit_atomic_ledger(papers, home),
        'p{3.9cm}p{3.0cm}p{1.1cm}p{0.8cm}p{1.3cm}',
        note='Tier is read from the ID prefix as issued. '
             'Promotions are recorded in the issuing paper, not here.'))

    blocks.append(wrap_table(
        'Gap Lifecycle Ledger --- opened, and how it ended',
        ['Gap', 'Opened by', 'Part', 'Status', 'Discussed in'],
        emit_gap_ledger(opened, mentions, rows, home, ratified),
        'p{3.4cm}p{1.2cm}p{0.8cm}p{2.6cm}p{3.6cm}',
        note='Author-ratified state rows (Forward Corrections, Register v2.24) override incidental tabulation. UNRATIFIED means the sources do not state a verdict in a form '
             'a machine can check -- NOT that the gap is open. CONFLICT means '
             'two Parts state different verdicts. Both require the author to '
             'ratify. CRF ends a gap four ways: CLOSED (answered), REFRAMED '
             '(restated), DISSOLVED (ill-posed), RETIRED (superseded).'))

    out = os.path.join(a.out, 'index_registry_blocks.tex')
    with open(out, 'w', encoding='utf-8') as fh:
        fh.write('\n'.join(blocks))

    print(f"papers scanned      : {len(papers)}")
    print(f"papers with a Part  : {sum(1 for n in papers if n in home)}")
    print(f"atomic units        : {sum(len(p['units']) for p in papers.values())}")
    print(f"gaps tracked        : {len(set(list(opened) + list(mentions)))}")
    print(f"  with structured verdict: {len(rows)}  (rest UNRATIFIED -- author ratifies)")
    print(f"  author-ratified rows    : {len(ratified)}  (state-row convention, override)")
    print(f"parts seen          : {sorted(part_meta)}")
    print(f"written -> {out}")


if __name__ == '__main__':
    main()
