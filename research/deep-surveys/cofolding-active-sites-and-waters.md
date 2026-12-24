---
title: "Deep Survey 04: Co-Folding Reality Check: Explicit Waters & Active Sites"
slug: "cofolding-active-sites-and-waters"
fundamental_limit: "boundary_constraint"
source: "raw-material/frontier-sources/cofolding-active-sites-and-explicit-waters-2026.md"
source_sha256: "5e799e5e64fea6d6157962adf8e7d73df3a93998c1372b2294bb689438f99e13"
inspection_scope: "complete_source_read"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Deep Survey 04: Co-Folding Reality Check: Explicit Waters & Active Sites

> **Pinned Frontier Source:** `raw-material/frontier-sources/cofolding-active-sites-and-explicit-waters-2026.md` (`sha256: 5e799e5e64fea6d6...`)
> **Deterministic Lab:** `labs/lab04_cofolding_water_affinity.py`

# Co-Folding Reality Check: Explicit Waters and Enzyme Active Sites (Nov 2026)

## 1. Where AlphaFold 3 and Boltz-2 Succeed vs. Break (`[Published Paper / Practitioner Post]`)
- **Active-site audit (JCIM Nov 17, 2026, Ariane Nunes Alves & Daniil Lepikhov):** Co-folding models (AlphaFold 3, Boltz-2) accurately localize enzyme active pockets, yet miss fine catalytic side-chain geometry needed for reaction mechanism and tight affinity ranking.
- **Explicit water omission (Woody Sherman / OpenFold, Nov 24, 2026):** Water molecules mediate key hydrogen bonds inside binding pockets; models trained without explicit waters systematically mispredict water-bridged ligand affinity.

## Disproof Check
Run `python3 labs/lab04_cofolding_water_affinity.py` to verify the exact mechanism under limit `boundary_constraint`.
