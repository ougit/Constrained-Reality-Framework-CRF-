# CRF PWA Scattered Knowledge Note v3.2 DELTA — paste-ready, append-only
# (proposed; author ratifies numbering. Pairs with Bug Register v2.25.)

### PWA-27 — Wrapper-is-source: an anchor-passing reconstruction is not
### the instrument
Born: PM-ZC173-02 (ZC173 session, July 2026). A measurement protocol
reconstructed from published papers passed EVERY declared anchor (spectral
gap to 0.1-4%, coupling to 3-11%, the invariant product to 15% per point)
and still produced a different dynamical regime: drift slope -0.37 vs the
canonical -0.31..-0.16, and an inverted N-trend of tau_sync. Root cause:
anchors pin a handful of moments; a protocol is a trajectory. The papers'
phrase "canonical V21.3 dynamics" meant the canonical LAWS in a reduced
wrapper (no spatial-bias init, no Psi/metric), which no anchor
distinguished from the full engine. RULE: when continuing a measurement
arc, the original probe/wrapper FILE is the instrument of record; recover
it before any verdict (PWA-4 applied to code, not only .tex). If it is
unrecoverable, verdicts obtained on a reconstruction must be labelled
conditional and re-run when the source surfaces — which is exactly what
saved the ZC173 session.

### PWA-28 — Expectation-embedded-in-design: pre-commit the choice's
### assumption as a reported quantity
Born: PM-ZC174-01 (ZC174 session, July 2026). Sibling of PWA-26
(guard-bias): PWA-26 caught expectation leaking into the ANSWER side of a
pre-commit; this catches it leaking into the DESIGN side — which cell,
which gain, which grid is "cleanest" for the verdict. ZC174's T4 chose
gain 32 expecting minimal graph interference; the ln-N coefficient came
out FARTHEST from mean-field there (1.446 vs 0.889 at gain 8). The gates
held, but only because the full gain ladder was measured anyway. RULE:
any pre-commit that selects a "cleanest" configuration must (i) state the
physical assumption behind the selection, and (ii) require the probe to
report the quantity that tests that assumption across the whole grid, so
an inverted expectation becomes data instead of silent bias.

### Scar index additions
15. **Anchor-passing wrong instrument (PM-ZC173-02, ZC173):** reconstruction
    passed all anchors, wrong regime; wrapper file is source. (= PWA-27.)
16. **Expectation-embedded-in-design (PM-ZC174-01, ZC174):** "cleanest
    cell" choice carried an inverted physical assumption; report the
    assumption as a quantity. (= PWA-28.)
