# ZC153 candidate session record — v2 (supersedes v1; v1 preserved)
## "One Absence, Four Faces" — now with the KE4 canonical-engine arm complete

**This version adds:** KE4 verdict (canonical V21.4, machine), the
mechanism-attribution finding at OBS-ZC123-02, and the two-rests-across-
engines pattern. Sections KE1/KE2/KE3/KE5 of v1 unchanged and carried.

---

## KE4 — canonical-engine arm: **VERDICT KE4-B1 (memory, not selection)**

**Declared run:** V21.4 verbatim (`CRF_Hybrid_V21_4_chargetracker.py` +
`V21_3` dependency, policy=None), N=60, k=12, burn=60, windows
W∈{40,160,640}, 6 seeds/panel, paired same-seed design; align-off control =
subclass with `_update_phi` no-op (declared control variant); declared
instrument layer of ZC152 unchanged (collision-free lift, canonical
magnitude ensemble, {excess-T, ΔCCNR, ΔNeg, Δλ_min}).

**Panel P1 (canonical), W=640:** excessT = **+0.8316 ± 0.0016**, ΔCCNR =
**+2.180 ± 0.056**, ΔNeg = **+0.823 ± 0.032**, Δλ_min = −0.409 ± 0.014 —
all DEF, and **no decay with window** (excessT grows 0.60→0.83 as the null
mixes while the engine's ρ̄ stays near-pure). Opposite behavior to the
ZC152 artifact, which decayed.

**Panel P2 (align-off, Phi frozen):** numerically indistinguishable from P1
at every window (e.g. W=640 excessT +0.8371 ± 0.0010).

**Paired same-seed discriminator (P1−P2), W=640:** ΔCCNR_abs =
−0.026 ± 0.031 [null], ΔNeg_abs = −0.011 ± 0.015 [null] → **pre-committed
B1 condition met: the invariants are indistinguishable — the structure was
not chosen by the dynamics; it is initial-condition memory.** One
microsignal honestly reported: ΔT_abs = −0.0054 ± 0.0013 [SIG] — the slow
alignment drift very weakly SMEARS the memory toward the null (≈0.5%
relative), i.e. the only canonical mechanism touching Phi erodes structure;
it does not select any.

**Code-level facts (definitive grep):** in canonical V21.3/21.4 the ONLY
Phi writes are the random initialisation and the KL-weighted alignment
update. No reset, no noise, no ω-spread. Firing Born-resolves **P**
(Dirichlet on the 8-simplex — the PROBE-A mechanism, living inside the
canonical engine), never Phi.

---

## The mechanism-attribution finding (proposed; NOT recorded — awaiting
## Ougit's decision)

**OBS-ZC123-02 (Part O)** states verbatim: "The Φ-update is a pure alignment
flow whose only disordering source is firing-driven re-randomisation."
Part O's provenance places the ZC123-era work on the V21-class engine
(V21.3 bit-identical gates). But the canonical V21.3/21.4 code contains
**no firing-driven Φ re-randomisation**. The observed phenomenology
(activity-starvation ordering; corr(K_eff/K_c, r) = −0.905 over 4800
sweeps) is real and fully consistent with an **indirect** channel: firing →
Dirichlet-resample P → KL-weight churn → alignment-direction churn keeps Φ
disordered while activity is high; as firing decays the weights stabilise
and the wave orders by default. The phenomenological content of
OBS-ZC123-02 stands; its mechanism clause mis-names the channel (direct
phase reset vs indirect weight churn).

**Downstream:** ZC148/150/151/152 reproduced the mechanism AS WORDED in
OBS-ZC123-02 (phase reset) — faithfully, with their own declared
parameters, no numeric-match claims. Nothing in those papers breaks. What
changes is the MAP: their "structureless stationary measure" is the
stationary law of the as-worded mechanism (phase-face disordering); the
canonical engine's phase face has no direct disordering and rests at
initial-condition memory instead.

**Proposed entries (await approval):** (i) a Bug-Register or PM entry at
the OBS-ZC123-02 mechanism-clause level (species: mechanism attribution —
phenomenology intact, channel mis-named; fix = one-clause erratum, no
number changes anywhere); (ii) a companion note in ZC148's file lineage
pointing at the erratum.

---

## The pattern gift (Ougit track): the two rests, across engines

ZC151 found two conditioned resting places INSIDE one engine: a
structure-held rest (drift-only) and an activity-held rest (the
structureless measure). KE4 reveals the same duality ACROSS the two
engines, split by where their disordering lives:

| Engine | Disordering placement | Phase-face rest |
|---|---|---|
| ZC148-reproduction | on the phase (as worded in ZC123) | activity-held: the structureless measure |
| Canonical V21.x | on P (Dirichlet; the PROBE-A face) | structure-held: frozen initial-condition memory (weakly eroded by alignment drift) |

Same absence, two rests — ZC151's duality returned at the engine level.
A spiral, not a circle.

---

## E4 status — final for this session

**The absence-of-SELECTION claim** ("no canonical mechanism performs
ensemble-level selection of coherent structure") now stands on:
1. **Machine domain 1** — ZC148-reproduction engine: relaxes to the
   structureless measure; nothing selected (ZC150/151/152).
2. **Machine domain 2** — canonical V21.4: phase ensemble holds
   initial-condition memory; canonical ≡ align-off at seed level; nothing
   selected (KE4-B1). Two engines with DIFFERENT disordering placements,
   same no-selection verdict — stronger than same-mechanism replication.
3. **Derivation domain** — Dirichlet Born-resolution: ρ_eff diagonal;
   spread never touches coherences (PROBE-A; KE1/KE2/KE3 of v1).
4. **Archaeology** — 0 Lindblad / 0 master equation / 0 CPTP / 0 partial
   trace corpus-wide.

**E4: substantially met for the absence-of-selection claim.** Honest split:
the narrower claim "the stationary measure is structureless" is
reproduction-mechanism-specific and does NOT transfer to the canonical
engine (whose unselected rest is memory, not structurelessness). The
four-faces convergence (KE5, HYP with its pre-committed kill) is unchanged
and now carries a two-machine spine.

**Scope fences held:** over-weld ban (gaps intersect, not identified);
no reimplementation (canonical files verbatim; align-off = declared
control override of one method); all parameters declared before verdicts;
tautology guard KE3 held; new units capped OBS/HYP.

*Recorded 3 July 2026. Artifacts: ke4_v214_probe.py, ke4_batch.py,
ke4_P1.json, ke4_P2.json. Companions: v1 record + KillConditions precommit.*
