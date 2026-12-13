# CRF Lead Note — The Generative Half and the Pre-Resolution Axis (v2)

**Author:** Ougit Jarittum (ORCID: 0009-0009-4451-6811, Zenodo DOI: 10.5281/zenodo.18977059)
**Status:** Investigation note. No ZC number assigned. Every connection below sits at OBS or lead tier; none is promoted. CC-BY-NC 4.0.
**v2 change:** adds §8 (the metric-coupling jump and the real/complex line) and PM-FINAL-01, PM-CLASS-01/02. The companion paper ZC140 carries the verified, Exact-tier results (realignment + V2-transparency) that grew out of the same arc; this note keeps only the lead-tier material.
**Gauge:** T-canonical (d_s = 3, n_m = 5) throughout.
**Governance:** Upgrade Protocol v1.3. This is a note, not a result paper; no atomic units are registered to the Index from it until a kill-condition is closed.

---

## 1. The question that opened the investigation

The starting hypothesis, in the researcher's own words:

> *Entanglement, if it exists, should live before or between things that are already real. We can never measure it if we search from within the space of the real.*

The arc below tested whether this hypothesis has a structural home anywhere in the corpus, and if so, which face it lives on. It does not close the hypothesis. It locates it.

The companion arithmetic that triggered the search: the partition object of the Z_15 non-units now reads 21 = 7 + 8 + 6 (the CRT-face bond decomposition), with the central 8 = phi(15) — the unit count appearing as the cross-face bond total. The cross-face term was the first candidate home for "entanglement that the measurement tools cannot see," recorded as an observation only, with an explicit ban on promoting a shared digit to a physical identity.

---

## 2. Five walls, one verdict

The hypothesis was pressed against five independent instruments. A kill-condition was registered before each, before any numbers were examined (forward-not-inversion discipline).

| Wall | Instrument | Question asked | Verdict |
|------|-----------|----------------|---------|
| 1 | Realignment criterion on C^3 ⊗ C^5 | Does cross-face / tail-sector support carry detectable PPT-entanglement? | EMPTY (every PPT state with C^5\C^3 support was caught or turned NPT) |
| 2 | Charge mutual information (V21.4) | Does I(Q_3; Q_5) between resolution events see cross-face coupling? | EMPTY (MI is policy-driven, not dynamical — the instrument's own docstring forbids the reading) |
| 3 | Static coherence lift (O4) | Does a density matrix built from a spontaneous-window trajectory carry hidden entanglement at charge-MI = 0? | EMPTY (the only entanglement found was an artifact of construction — see PM-O4-01) |
| 4 | Kuramoto-phase coherence lift (O4 with real Phi) | Does the simulator's own phase field carry special cross-face coherence? | EMPTY (real Phi vs shuffled Phi: 8/12 seeds, inside coin-flip noise) |
| 5 | r_jk per CRT face (DEF-ZC107-01, real Phi) | Does super-threshold phase agreement structure cross-face coherence? | EMPTY (cross < within is a site-occupancy artifact; shuffled control reproduces it — see NOT-W5-01) |

**The verdict is not five failures. It is one structural fact repeated five times.** Every instrument is defined on the dissipative / diagonal / resolved face — the face where direction is already fixed. None of them can see a quantity that is defined *before* direction is fixed, because each instrument's definition presupposes a resolved outcome.

---

## 3. The structural reading: why the walls had to be empty

Two readings from the foundational layer reframe the whole arc.

### 3.1 Axiom 0 — one delta, two modes

The primitive delta acts in two modes that are the *same* delta under different home-conditions:

- **Spontaneous:** instability I > I_crit triggers a state-change automatically. The direction is set by the state — no decision involved.
- **Agentive:** suffering Sigma > Sigma_crit compels a choice but *does not specify direction*. Sigma functions as a Lagrange constraint, not as a gradient.

The five walls all measured the Spontaneous face — systems whose direction is already determined. A coherence "without direction" has no address there; the gradient has already swept it into a single outcome.

### 3.2 The matter direction is forced-by-state, not chosen, and not unique

A sharper image of the Spontaneous direction (researcher's framing): matter has, say, five available weights; the heaviest weight *is* the direction. But this is the **argmax limit** — direction determined completely, zero residual.

The simulator does not take argmax. It draws the outcome from the distribution (Born resampling). The heaviest weight is the most probable, but not forced. So matter as implemented sits **between** the two limits:

- **argmax limit** (researcher's image): D_KL residual after resolution → 0. Direction fully determined. The Spontaneous extreme.
- **Agentive limit** (mind): D_KL residual maximal; the choice c_n is not yet placed. Direction fully undetermined.
- **Born-sampling (matter as implemented):** the outcome is probable but not forced; D_KL(outcome ‖ P) > 0 persists.

### 3.3 D_KL is the axis, and it is verified to span both modes

D_KL is the one quantity confirmed to sit on both faces (not a semantic match): both modes read the same D_KL; the body is the transducer carrying substrate instability I into perceived suffering Sigma, with I = Sigma at the tight-coupling limit; and T = e^{-D_KL/D_total} is the bridge variable.

**The reframe:** the hypothesis does not live on the coherence axis (where five walls found nothing). It lives on the **D_KL / direction-resolution axis** — in the residual that exists *before* resolution collapses the distribution to one outcome. That residual is "between before-reality and reality," and every instrument we own is defined after the collapse.

---

## 4. What is verified, what is analogy (the discipline line)

**Verified against source:**
- D_KL sits on both the Spontaneous and Agentive faces (transducer relation; bridge variable).
- Spontaneous direction = gradient/argmax (state-forced); Agentive direction = constraint (undetermined). These are structurally distinct, not two "levels."
- The simulator resolves by Born sampling, not argmax — so matter as implemented carries a non-zero post-resolution D_KL residual.
- Cross-face bonds = phi(pq) exactly; the cross-face term is the first candidate home, held at observation only.

**Analogy only — NOT promoted (kill-conditions open):**
- "Agentive undetermined direction" ↔ "off-diagonal coherence without direction." Both are directionless, but in different spaces (C_4 choice geometry vs Z_15 Clifford basis). **Kill-condition:** a derived map from C_4 choice geometry to off-diagonal rho_jk, not a shared adjective ("undetermined"). This is a semantic-weld candidate and is fenced as such.
- "Pre-resolution D_KL residual carries coherence." A distribution not yet sampled already has D_KL > 0 from *classical* uncertainty (the die not yet thrown). **Kill-condition:** separate classical pre-resolution uncertainty from genuine quantum off-diagonal structure. Until separated, pre-resolution D_KL is ordinary classical uncertainty, not evidence for the hypothesis.

---

## 5. Scars and not-results registered by this arc

**PM-O4-01 (Scar — construction artifact).** A coherent superposition across distinct (i,j) sites is entangled by construction; negativity > 0 says nothing about the trajectory. Caught twice: first when a coupling parameter that should have controlled entanglement left it unchanged (0.93 at couple = 0), second when real and shuffled phase gave the same entanglement. Same species as the retracted PPT realignment criterion that fired on all product states.

**NOT-O4-01.** The simulator's Kuramoto phase is not the ZC107 ignorance-ensemble average. O4 averaged across sweeps (time); the ensemble averages across configurations agreeing on all resolved outcomes (a different axis). The O4 ↔ ZC107 resemblance is shape, not mechanism.

**NOT-W5-01.** The super-threshold "cross < within" coherence gap is a site-occupancy combinatorial artifact, not a phase signal: the shuffled-phase control reproduces the same gap (super c/w = 0.515 vs shuffled 0.485). Geometry of how many pairs fall in each face class, not coherence.

**Semantic-weld candidate (watch).** Linking Agentive-undetermined (mind) to generative-coherence (matter) by the shared property "directionless" is a value-match weld in its semantic form — more dangerous than a shared digit because it reads as plausible. Fenced in §4.

---

## 6. Where this points: the generative half is a real open keystone

The corpus pattern made visible by this arc: **the half that destroys / counts / measures is closed; the half that generates is open everywhere.** The dissipative coherence dynamics are derived (CPTP, no axiom added); the coherence-*preserving* (unitary/generative) half is explicitly open, registered against a target paper, framed as deriving the conservative Hamiltonian from the phase-field's super-threshold sector. The same shape recurs: composition is conditional, not unconditional; the sector wall exists, its physical role open.

This is structurally expected: destroy/count is R_0 algebraic (free); generate is R_0 → R_max and needs real dynamics. **The hypothesis lives on the generative side — the side the corpus leaves open at every turn — which is exactly why five dissipative-side walls found nothing.** The empties are not a dead end; they are a sharp falsification signature pointing at the generative-half keystone.

### Next admissible step
The first instrument that could plausibly be non-empty: measure the D_KL residual *before* Born sampling collapses the distribution — the interval between the full distribution P and the drawn outcome — and test whether it separates into a classical part and an off-diagonal part. This requires closing the §4 kill-condition (classical vs quantum residual) first; otherwise it returns ordinary pre-resolution uncertainty.

---

## 7. The metric-coupling jump: where the kill-condition closed

The classical-vs-quantum kill-condition (§4, second bullet) was pursued to the floor. The result reframes the whole arc.

### 8.1 The pre-resolution residual is classical under product lift
The simulator resolves by Born sampling: the pre-resolution object is `target`, a neighbour-averaged distribution over modes, collapsed by a Dirichlet draw. Lifting `target` to the Z15 = Z3 x Z5 product and building the ZC107 coherence object, the ensemble-averaged negativity is ~0.045 but **fully removable by local dephasing** (0.000 across 8 seeds). Negativity > 0 here is local coherence, not entanglement. **PM-CLASS-01 (scar):** lifting with `np.kron(p3, p5)` forces separability before the test — a product factorization that predetermines the answer (BUG-OVERREAD species).

### 8.2 The metric carries no cross-face coupling — by construction
The natural fix is a non-product lift from the node metric. But the 8x8 metric's cross-block G[0:3, 3:8] is **exactly zero** on every seed. Reading `_metric_leap`: curvature is added only to the C3 block G[:3,:3] (one line); no term ever couples a C3 axis to a C5 axis. The simulator, built before entanglement was a consideration, makes the metric block-diagonal: **C3 and C5 never entangle**. **PM-CLASS-02 (scar):** nearly read "cross-block = 0 → classical, unconditional," when cross = 0 means the correlation was never tested. The zero is the absence of the experiment, not its result.

### 8.3 Adding the coupling: d_s = 3 does not care
Forking the base (subclass override, base untouched — v-preservation), a cross term `g_x * Omega * cos_p * (r3 outer r5)` was added to G[0:3, 3:8]. Sweeping g_x from 0 to 4:
- the cross-block grows **linearly** (0 → 0.19); coupling enters, is not rejected, does not saturate;
- the spatial d_s stays **constant** to two decimals across the entire range.

**d_s = 3 is decoupled from C3-C5 coupling entirely.** It is fixed by C3-face geometry (X[:,:3]) alone and is immune to cross-face perturbation. This is simulator-level evidence that the d_s = 3 selection is harder than "an attractor": it is orthogonal to the cross-face degree of freedom.

### 8.4 The floor: coupling is real, entanglement is not
Building the density matrix from the coupled metric and measuring negativity across g_x up to 4: **negativity = 0 at every value**, even as the cross-block reaches 0.19. The reason is structural — the metric cross-block is **real symmetric** (a covariance), so the off-diagonal it seeds is real, and a real off-diagonal is invisible to the partial transpose. **PM-FINAL-01 (scar):** nearly read "cross grows → entanglement grows," when a real cross-block produces classical correlation (covariance), never quantum entanglement.

### 8.5 What the floor reveals — the real/complex line
The arc's true terminus: in the V21.3 framework, cross-face correlation **can** exist and **can** be independent of d_s = 3, but it is **classical covariance**, never entanglement, because the generative layer (metric, phase) is real. Genuine entanglement needs the complex unit I_3 in the off-diagonal — exactly the C of ZC113's "C is the unique repair." So the generative half the corpus leaves open (the coherence-preserving / unitary dynamics) is **not a missing coupling** — coupling can be added freely and yields only classical correlation. It is a missing **complexification (I_3) of the generative layer**. This sharpens the open keystone: the gap is real → complex, not uncoupled → coupled.

**Hypothesis status after the jump.** The hypothesis ("entanglement before/between the real, unmeasurable from R_max") has no quantum home in the current simulator — but its requirement is now explicit: it needs I_3 in the generative layer, which is the open generative-half keystone, not a tuning of existing parts. This is a sharp, structural statement of what would have to be true, not a refutation.

### 8.6 Three systems noticed in the deep layer (observation, unpromoted)
1. **d_s = 3 immunity.** d_s did not move to the second decimal across a 100x change in cross-coupling — evidence the selection is decoupled from everything but C3-face geometry.
2. **real/complex = classical/quantum = dissipative/generative.** The dissipative half (ZC107) runs on magnitude |r_jk| (real) and is derived; the generative half needs phase e^{i Phi} (complex) and is open. The real/complex line may be the same line as Pattern 2 (§6).
3. **"real survives, complex generates"** as a candidate general shape, recurring across the destroy/generate split seen throughout the corpus.

---

## 8. Open governance flags raised during this arc (not yet actioned)

These are recorded here for provenance; none has been written to the Bug Register or Index yet.

1. **Council reference leak in Part F.** A "council distillation" label with an attributed quote appears in the body of Part F. This violates the formal-paper exclusion rule and should be registered and scrubbed to a supplementary note.
2. **ZC133 number collision.** Two distinct papers carry ZC133 (the K-block structural family in-corpus, and a PPT-realignment standalone produced off-project). The PPT line needs renumbering (ZC140+) before integration; its companion positive-probe follows.
3. **Metric fork touched CRF-Specific Lock (experimentally only).** The C3-C5 coupling test (§7.3) overrode _metric_leap in a subclass; the base file was never modified (v-preservation). If any of §8 is promoted, the coupling term needs a derivation, not a hand-chosen form, before it touches the Lock for real.
4. **Cross-part connection N ↔ F via D_KL / Axiom 0.** If any part of this arc is later promoted, it links the matter (Part N) and mind (Part F) faces through D_KL; the manifest's cross-part connection rule applies and must be checked before integration.

---

*Lead note v2 — June 2026. Investigation record only; no atomic units promoted past observation. Form-before-value, scar-preservation, and forward-not-inversion discipline applied throughout.*
