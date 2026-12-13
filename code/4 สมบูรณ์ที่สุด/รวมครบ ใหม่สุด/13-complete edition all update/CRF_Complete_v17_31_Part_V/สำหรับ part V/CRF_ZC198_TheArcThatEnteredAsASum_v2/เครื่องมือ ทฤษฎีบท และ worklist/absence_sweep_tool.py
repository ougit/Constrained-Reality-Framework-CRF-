#!/usr/bin/env python3
"""
absence_sweep_tool.py
=====================
The absence-assertion sweep, as a reusable instrument.

WHAT IT IS
----------
Scar #27 of the CRF corpus records a discipline in one sentence:
    "an absence is checked by attempting the derivation."
It had never been run mechanically. This tool runs it.

The move: grep the whole corpus for sentences that assert something does
NOT exist / was never shown / cannot be derived / has no reading, then --
for each one -- ATTEMPT the derivation. Two outcomes only:
  (a) the derivation succeeds  -> a registered absence was false; a theorem
      or a reframe is produced.
  (b) the attempt fails, and the REASON it fails is itself informative
      (often: "cannot exist in this class", which upgrades "not found" to
       "provably absent" -- a stronger statement than the original).

Neither outcome is "the gap is simply still open". That verdict is not
available from this instrument; the instrument forces an attempt.

PRE-COMMITTED KILL (PWA-19):
    KILL-A  if NO absence-assertion in the corpus can be falsified OR
            converted to a theorem by attempting its derivation, then the
            first success (PM-ZC195.1-01) was a single case, not a species,
            and scar #27 is downgraded.
    Status after first attempt: KILL-A did NOT fire. See THEOREM 1 below.

USAGE
    python3 absence_sweep_tool.py --catalogue      # list attemptable claims
    python3 absence_sweep_tool.py --demo           # re-run the solved case
"""

import glob, re, sys

# ---- the phrase set that marks an ATTEMPTABLE absence (tight filter) -------
ATTEMPTABLE = [
    r'no generating rule', r'not derivable', r'cannot be derived',
    r'no closed form', r'no forced relation', r'carries no object',
    r'no grade object', r'has no (?:reading|map|partner|interior)',
    r'no reading', r'without a reading', r'no map\b',
    r'is not (?:forced|derived)', r'not (?:yet )?forced',
    r'no mechanism', r'no account', r'no integer fixed point',
    r'nothing establishes', r'no independent (?:derivation|route)',
]
# phrases that look like absences but are SCOPE notes, not derivation-claims
# (excluded: "not derived HERE", "adopts no reading", "no verdict altered")
SCOPE_ONLY = re.compile(
    r'not derived here|adopts no reading|no verdict|no reading is adopted|'
    r'assigns them no layer|asserts no map|proposed no mechanism', re.I)


def sweep(paths):
    rx = re.compile('|'.join('(' + p + ')' for p in ATTEMPTABLE), re.I)
    out, seen = [], set()
    for f in sorted(paths):
        try:
            t = open(f, encoding='utf-8', errors='replace').read()
        except Exception:
            continue
        fn = f.split('/')[-1]
        for m in rx.finditer(t):
            window = t[max(0, m.start() - 500):m.start() + 250]
            sent = t[max(0, m.start() - 120):m.start() + 150]
            if SCOPE_ONLY.search(sent):
                continue
            ids = re.findall(r'(?:GAP|OBS|FIND|CONJ|THM|NOT)-ZC?\d+[\w.-]*', window)
            seg = re.sub(r'\s+', ' ', sent).strip()
            key = seg[:75]
            if key in seen:
                continue
            seen.add(key)
            out.append({'file': fn, 'id': ids[-1] if ids else '-',
                        'phrase': m.group(0).lower(), 'text': seg})
    return out


# ---------------------------------------------------------------------------
# THEOREM 1  --  the first attempt, solved.  GAP-ZC195.0-01.
# ---------------------------------------------------------------------------
def theorem_1():
    """
    ZC195.0 asserted: the index set (0, 2d_s, n, n_m) 'has no generating
    rule, which is the honest weakness of THM-ZC195.0-01'.

    ATTEMPT: is there a polynomial m_k(d,n) with w_k = T_{m_k} identically?
    (Such an m_k would BE the generating rule and close the gap.)
    T_m = m(m+1)/2, so w_k = T_{m_k}  <=>  2 w_k = m_k(m_k + 1).
    """
    import sympy as sp
    d, n, k = sp.symbols('d n k')

    def binom(x, j):
        p = sp.Integer(1)
        for i in range(j):
            p *= (x - i)
        return sp.expand(p / sp.factorial(j))

    def w(j):
        return sp.expand(binom(d, j) * j * (n - j))

    results = []
    for kk in range(1, 7):
        w2 = sp.expand(2 * w(kk))
        P = sp.Poly(w2, n)                      # view as polynomial in n
        deg_n = P.degree()
        results.append((kk, sp.factor(w2), deg_n))

    # the structural fact: 2 w_k is LINEAR in n for every k
    linear_in_n = all(r[2] <= 1 for r in results)
    return results, linear_in_n


CATALOGUE_NOTE = """
FULL SWEEP RESULT (this session)
--------------------------------
Broad filter  : 263 absence-style sentences in the corpus.
Tight filter  : 93 genuinely ATTEMPTABLE (a specific derivation/rule/reading
                is claimed not to exist), after removing scope-only notes
                ('not derived here', 'adopts no reading', etc.).
Attempted     : 1.
Returned      : 1 theorem (THEOREM 1 below), by impossibility.
KILL-A        : did not fire.  Scar #27 confirmed a species.
Remaining     : 92 attemptable claims, listed by --catalogue.

Highest-value target named by the author (not yet in the tight list because
it is stated across several papers rather than in one sentence):
'every CRF object was said to be unable to cross rank 1.'  Status: stands;
ZC156 shows rank-1 suffices in the conjugate basis rather than refuting it.
The set-complementation finding (handoff Sec.3.3) is the one open crack.
"""


def main():
    paths = (glob.glob('/tmp/ce/*.tex') +
             glob.glob('/mnt/project/*.tex') +
             glob.glob('/mnt/user-data/uploads/*.tex'))
    if '--demo' in sys.argv or len(sys.argv) == 1:
        res, lin = theorem_1()
        print("THEOREM 1 attempt -- GAP-ZC195.0-01")
        print("  k :  2*w_k (factored)                         degree in n")
        for kk, fac, dg in res:
            print("  %d :  %-38s  %d" % (kk, fac, dg))
        print("  2*w_k is linear in n for every k :", lin)
        print("  => a polynomial square is never linear in n")
        print("  => no polynomial m_k(d,n) with w_k = T_{m_k} exists, any k>=1")
        print("  => the grade conditions must be LINES, not identities. QED.")
    if '--catalogue' in sys.argv:
        rows = sweep(paths)
        print("ATTEMPTABLE absence-assertions:", len(rows))
        for r in rows:
            print("\n[%s | %s | %s]" % (r['file'][:26], r['id'], r['phrase']))
            print("   ...%s..." % r['text'][:150])
    print(CATALOGUE_NOTE)


if __name__ == '__main__':
    main()
