---
title: "Deep Survey 05: Gibbs Temperature-Aware Conformational Ensembles"
slug: "gibbs-conformational-ensembles"
fundamental_limit: "sample_support"
source: "raw-material/frontier-sources/gibbs-conformational-ensembles-2026.md"
source_sha256: "ecc89ef383cbfbed9ee00e1e43a50b2f5d49906e30040100a5b1ab97fdee56af"
inspection_scope: "complete_source_read"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Deep Survey 05: Gibbs Temperature-Aware Conformational Ensembles

> **Pinned Frontier Source:** `raw-material/frontier-sources/gibbs-conformational-ensembles-2026.md` (`sha256: ecc89ef383cbfbed...`)
> **Deterministic Lab:** `labs/lab05_conformational_cryptic_pockets.py`

# Gibbs: Temperature-Aware Conformational Ensembles (Dec 2026)

## 1. Beyond Single Static Crystal Structures (`[Published Paper / Practitioner Post]`)
- Real proteins fluctuate across conformational states governed by temperature; cryptic drug pockets open only in transient conformations absent from static crystal structures.
- **Gibbs (OpenProtein.AI, Dec 1, 2026):** All-atom, temperature-aware conformational ensemble predictor that generalizes to multimers and matches Molecular Dynamics (MD) replicate accuracy at orders-of-magnitude lower compute cost.

## Disproof Check
Run `python3 labs/lab05_conformational_cryptic_pockets.py` to verify the exact mechanism under limit `sample_support`.
