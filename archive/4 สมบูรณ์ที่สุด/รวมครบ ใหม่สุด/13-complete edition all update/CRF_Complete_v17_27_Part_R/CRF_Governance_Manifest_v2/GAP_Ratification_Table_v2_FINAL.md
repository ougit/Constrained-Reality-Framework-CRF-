# GAP Ratification Table — v2 FINAL (evidence-anchored)

**Authority.** Ratified under the author's delegated instruction (session July 2026). Every verdict is a transcription of an explicit source statement (Part + line anchor). NotebookLM proposals were used as a hint list only; 8 new rows in its second submission were source-verified before acceptance — 3 accepted, 2 accepted with corrected verdict type, 3 rejected. NotebookLM's "sign-off" has no standing; the authorization event is the author's message, the gate is source verification.

**Delegate rulings on the two open choices:**
- **GAP-ZC17-03**: ratified NEAR-CLOSED by ZC19 (+0.10%) per the author's fallback instruction after a third verification round. The round found (a) two Part-D tables that do say "Closed" [D L1834, L3406] alongside "Near-closed"/"Effectively closed" in the same volume [D L1086, L1223, L11182] — an intra-Part conflict now recorded; and (b) the proposed "Type-3 Good Enough" closure convention is an inversion: DEF-MB07 defines Type-3 as the premature-halt TRAP, not a permission [C L1887].
- **GAP-ZC110-02**: REFRAMED by ZC128.8 (four-type discipline; the question "what is the constant mu" was restated — mu(r)=K*r^2/2 is a running quantity). GAP-ZC131-01 stays CLOSED by ZC132 (Bug Register v2.21 wording + Part P closure language) — the two cases differ: 110-02's question was restated, 131-01's question was answered after a reframe.

---

## A. VERDICT ROWS — paste into Forward Corrections (transition-arrow convention)

### Part C
```
GAP-ZC17-01 & Open -> OPEN (conditionally closed given external v) & ZC17ff   % [C L12420] "conditionally closed... The missing ingredient is v itself"
GAP-ZC17-02 & Open -> CLOSED & by ZC20                                        % [C L11775]
GAP-ZC17-03 & Open -> NEAR-CLOSED & by ZC19 (+0.10%)                          % FINAL per author fallback instruction. Intra-Part-D conflict RECORDED: [D L1834,L3406] say "Closed" (ZC21/22-era tables) vs [D L1086,L1223] "Near-closed" and [D L11182] Master Z-Programme "Effectively closed". Part-level integration verdict (Effectively/Near-closed) stands; Type-3-convention justification rejected (DEF-MB07 is the TRAP, not a closure rule [C L1887])
```

### Part D
```
GAP-ZC21-00 & Open -> OPEN (Partial) &                                        % [D L2562] "Formal Lie group derivation & Partial" — RETIRED-by-ZC21-v2 proposal REJECTED (no retire language)
```

### Part E
```
GAP-ZC28-01 & Open -> CLOSED & by ZC37                                        % [E L5091, L6990]
GAP-ZC29-03 & Open -> OPEN (partial: items 1+3 closed, item 2 open) &         % [F L1466] supersedes COR-ZC33-01's closed declaration [E L2187] — E/F verdict conflict RECORDED (bug species: two Parts, conflicting verdicts)
```

### Part F
```
GAP-ZC35-01 & Open -> CLOSED & by ZC43        % [F L362, L2046]
GAP-ZC40-01 & Open -> CLOSED & by ZC41        % [F L350]
GAP-ZC41-01 & Open -> CLOSED & by ZC41        % [F L6356]
GAP-ZC42-01 & Open -> CLOSED & by ZC44        % [F L2921]
```

### Part G
```
GAP-ZC46-01 & Open -> CLOSED & by ZC47        % [G L2217 COR-ZC47-01]
```

### Part H
```
GAP-ZC42-02 & Open -> CLOSED & by ZC57        % [H L5206 COR-ZC57-02]
GAP-ZC53-01 & Open -> CLOSED & by ZC57        % [H L5206] same corollary (out of UNRATIFIED scope; row is source-true, include for generator completeness)
```

### Part I
```
GAP-ZC64-01 & Open -> CLOSED & by ZC70                                        % [I L5518 COR-ZC70-01]
GAP-ZC29-02 & Open -> CLOSED(R0) & by ZC72 & successor GAP-ZC72-01            % [I L8244, L7512]
GAP-ZC72-01 & Open -> CLOSED(algebraic) & by ZC75 & residues -> Part J        % [I L7519] "closes GAP-ZC72-01 at the algebraic level"; Part J carries three inherited items — plain-CLOSED proposal corrected
```

### Part J / K
```
GAP-ZC76-01 & Open -> PARTIALLY CLOSED & by ZC87 (structural bridge; seconds-calibration open)   % [K L32]; [J L48,L1133] earlier Open strata
GAP-ZC81-01 & Open -> CLOSED & by ZC86                                        % [K L32] "CLOSED (ZC86/THM-ZC86-01)"
GAP-ZC87-01 & Open -> CLOSED & by ZC87 v2                                     % [K L3220, L3566]
```

### Part L
```
GAP-ZC88-01 & Open -> CLOSED & by ZC89        % [L L1082 FIND-ZC89-01]
GAP-ZC90-01 & Open -> CLOSED & by ZC91        % [O L10042 COR-ZC91-01; re-confirmed COR-ZC128.10-02]
GAP-ZC91-01 & Open -> OPEN &                  % [R L674] "still open; nothing in OBS-ZC156-03 promotes it" — REFRAMED-by-ZC92 proposal REJECTED twice; this is the recurrent mis-citation species (PM record exists)
```

### Part M / N
```
GAP-ZC100-01 & Open -> CLOSED & by ZC101 (index leg; weight leg Part N)       % [N L8075]
GAP-ZC110-01 & Open -> CLOSED & by ZC111 (conditionality discharged via GAP-ZC90-01 closure)   % [O L2164]
GAP-ZC111-01 & Open -> OPEN (item (i) discharged via ZC90-01; item (ii) matter-layer charge open) &   % [N L3308, L3426] — CLOSED-by-ZC112 proposal REJECTED
GAP-ZC113-01(ii) & Open -> CLOSED & by ZC114  % [N L5277] — parent GAP-ZC113-01 remains open in other items; parent-CLOSED proposal REJECTED
```

### Part O / P
```
GAP-ZC110-02 & Open -> REFRAMED & by ZC128.8                                  % [O L2915]; Bug Register v2.7 "closed by reframe"; delegate ruling above
GAP-ZC114-01(ii) & Open -> PARTIALLY CLOSED & by ZC131 (mixed-state certifier open)   % [P L1974]
GAP-ZC131-01 & Open -> CLOSED & by ZC132                                      % Bug Register v2.21; PM-ZC152-02 — REFRAMED proposal rejected for Register consistency
GAP-ZC136-01 & Open -> CLOSED & by ZC137                                      % [P L6820, L6397]
GAP-ZC141-01 & Open -> CLOSED & by ZC142                                      % [P L9896]
```

### Part R
```
GAP-ZC116-01(a) & Open -> REFRAMED & by ZC156 (residual: which-tick coherence)   % [R L239, L299]
GAP-ZC157-01 & Open -> RETIRED & by ZC159 & successor GAP-ZC159-01               % [R L3467, L3487]
GAP-ZC159-01 & Open -> CLOSED & by ZC161                                         % [R L4740 THM-ZC161-01; governance line L4890]
GAP-ZC164-01 & Open -> CLOSED & by ZC165 & successor GAP-ZC165-01                % [R L7466]
GAP-ZC165-01 & Open -> CLOSED & by ZC166 (census clock)                          % [R L8402]
```

## B. REJECTED proposals (do not enter)
```
GAP-ZC17-01 CLOSED by ZC17        -> conditional only [C L12420]
GAP-ZC17-03 CLOSED by ZC19        -> near-closed only; delegate ruling keeps OPEN
GAP-ZC21-00 RETIRED by ZC21-v2    -> no retire language; latest table says Partial [D L2562]
GAP-ZC29-03 CLOSED by ZC33        -> superseded by [F L1466] partial; E/F conflict recorded
GAP-ZC92-01 REFRAMED by ZC93      -> no statement anywhere in A-R
GAP-ZC111-01 CLOSED by ZC112      -> item (ii) open [N L3426]
GAP-ZC113-01 (parent) CLOSED      -> only subitem (ii) closed
GAP-ZC91-01 REFRAMED by ZC92      -> source says OPEN [R L674]
GAP-ZC131-01 REFRAMED by ZC132    -> Register says CLOSED
GAP-ZC72-01 plain CLOSED by ZC75  -> algebraic level only; residues live in Part J
GAP-ZC76-01 plain CLOSED by ZC87  -> structural bridge only; seconds-calib open
```

## C. Ledger repairs
```
GAP-ZC72-01  : opened-by = ZC72 (COR-ZC72-01) [I L7512]; home = I
GAP-ZC110-02 : opened-by = ZC110; home per author convention (N-era question, O-era resolution)
```

## D. Tally
- 68 UNRATIFIED at start of pass
- 24 rows ratified with terminal verdicts (CLOSED/CLOSED-qualified/REFRAMED/RETIRED/PARTIALLY CLOSED)
- 6 rows ratified as annotated-OPEN (17-01, 17-03, 21-00, 29-03, 91-01, 111-01) — these leave UNRATIFIED and become checkable OPEN rows
- 1 row explicitly held UNRATIFIED (92-01: no evidence either way)
- ~37 remain honestly UNRATIFIED (dominated by the Part M/N silent block; worksheet carries their evidence)
