# CRF Emergence Registry (EMG) — Proposal Stub v0

**Status: PROPOSAL, recorded at the author's request (July 2026) for a later
build. Not active governance. One page by design.**

## The author's observation

The corpus lacks an identity code for *emergent results* — things the system
produced that were not put in. There are by now very many (d_s = 3 itself, the
Z₁₅ structure, sub-Poisson census, the locked f₁₂, the wrapped-Cauchy family
membership, ...), and no single ledger says "this is what has emerged in CRF so
far." An Emergence Registry would make that queryable.

## Sketch (for the later build — nothing here is fixed)

- **ID scheme:** `EMG-####`, append-only, No-Loss.
- **Row fields:** (1) what emerged (one sentence, present-state convention);
  (2) first observed at (ZC/Part, file:line witness — Reference Policy §1
  applies); (3) current tier (OBS/HYP/DER/THM per E4); (4) instrument of record
  (registry row from Manifest Rule 8); (5) emergent-of-what (the dynamics or
  identity it arises from, if known); (6) status (standing / refined / absorbed
  into a THM / retired).
- **Discipline:** an EMG row is a *pointer*, never a claim-maker — tier lives in
  the papers; the registry only indexes. Machine may draft rows; entry into the
  active registry is author-ratified (same clause as gap verdicts).
- **Natural home:** a new section of the Complete Index (Instrument Layer,
  generated) + a hand-written Narrative Layer entry per major emergence,
  mirroring the two-layer Index architecture already in use.
- **Seed candidates for row 1–10** (to be witnessed at build time, not now):
  d_s = 3 (GeomLock lineage → Trinity of 21); Z₁₅ / φ(15) = 8; the κ-block law;
  sub-Poisson census ×30 (ZC176); f₁₂ locking at fire (ZC177); the reader
  coefficient −0.805 (ZC186); wrapped-Cauchy family membership (ZC187, pending).

## Why it fits now

Manifest v2.3's Reference Policy (witness anchors, closed-constant clause)
already provides the citation discipline an EMG registry needs; the two-layer
Index provides the architecture. The build is therefore mostly labour, not
design. Suggested trigger: build alongside the next full Index regeneration,
after the ZC183–187+ Part assembly.
