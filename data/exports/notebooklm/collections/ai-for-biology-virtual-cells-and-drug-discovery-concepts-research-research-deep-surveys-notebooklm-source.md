# ai-for-biology-virtual-cells-and-drug-discovery-concepts-research — Collection: research-deep-surveys

> Auto-compiled by Signal-Desk Backfill Engine (`2026-12-28`) | Files: 8

## Source: `research/deep-surveys/alphagenome-2-cell-type-regulation.md`

---
title: "Deep Survey 01: AlphaGenome 2: Single-Cell Regulation & Ancestry Gaps"
slug: "alphagenome-2-cell-type-regulation"
fundamental_limit: "sample_support"
source: "raw-material/frontier-sources/alphagenome-2-cell-type-regulation-and-ancestry-gap-2026.md"
source_sha256: "a187c26a8b5c628d476e2cd7cc516e27b625e239d3127c08ea153f4a5ad28def"
inspection_scope: "complete_source_read"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Deep Survey 01: AlphaGenome 2: Single-Cell Regulation & Ancestry Gaps

> **Pinned Frontier Source:** `raw-material/frontier-sources/alphagenome-2-cell-type-regulation-and-ancestry-gap-2026.md` (`sha256: a187c26a8b5c628d...`)
> **Deterministic Lab:** `labs/lab01_alphagenome_ancestry_calibration.py`

# AlphaGenome 2: Single-Cell Regulatory Genomics and Ancestry Gaps (Nov 2026)

## 1. Shift from Bulk DNA to Condition-Specific Regulation (`[Published Paper / Practitioner Post]`)
- AlphaGenome 1 accepted 1-megabase (1 Mb) DNA sequence trained on bulk tissue tracks.
- **AlphaGenome 2 (Nov 11, 2026)** accepts explicit condition inputs—tissue, cell line, cell type, cell state, and species—predicting how one single-base DNA mutation changes gene activity in one cell type while leaving others untouched across 100M+ single-cell profiles.

## 2. Population Sample-Support Gap
- Gerardo Jimenez-Sanchez (Nov 13, 2026) highlighted a critical sample-support limit: training cohorts still under-represent non-European populations (such as Latin American genomes), risking miscalibrated rare-variant clinical predictions until diverse reference cohorts are added.

## Disproof Check
Run `python3 labs/lab01_alphagenome_ancestry_calibration.py` to verify the exact mechanism under limit `sample_support`.

## Source: `research/deep-surveys/bindcraft2-wetlab-binder-design.md`

---
title: "Deep Survey 06: De Novo Binder Design: Wet-Lab Benchmarks & Disordered Targets"
slug: "bindcraft2-wetlab-binder-design"
fundamental_limit: "incentive_or_proxy_gap"
source: "raw-material/frontier-sources/bindcraft2-vhh-wetlab-benchmark-and-disordered-targets-2026.md"
source_sha256: "f0715aaee6bf9f6f3ce4fc206bbc2cb5412477da640de6f82960baaa4f55fb09"
inspection_scope: "complete_source_read"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Deep Survey 06: De Novo Binder Design: Wet-Lab Benchmarks & Disordered Targets

> **Pinned Frontier Source:** `raw-material/frontier-sources/bindcraft2-vhh-wetlab-benchmark-and-disordered-targets-2026.md` (`sha256: f0715aaee6bf9f6f...`)
> **Deterministic Lab:** `labs/lab06_wetlab_binder_hit_rate.py`

# De Novo Protein Binder Design: Wet-Lab Benchmarks and Disordered Targets (Dec 2026)

## 1. Wet-Lab Ground Truth Over In-Silico Scores (`[Published Paper / Practitioner Post]`)
- **Divergence Labs & Benchling VHH Benchmark (Dec 14, 2026):** Experimentally tested **7 open de novo nanobody (VHH) design tools** in real wet-lab binding assays; **BindCraft2** topped the wet-lab leaderboard (and Tamarind Bio accelerated it **2x**).
- **Disordered regions & partial scaffolding (Dec 9–10, 2026):** Magnus Kjaergaard (`bioRxiv 2026.12.07.772011`) audited which intrinsically disordered regions can actually be bound de novo, while PartialCraft (`HardyLaboratory/PartialCraft`) targets constrained partial scaffolds.

## Disproof Check
Run `python3 labs/lab06_wetlab_binder_hit_rate.py` to verify the exact mechanism under limit `incentive_or_proxy_gap`.

## Source: `research/deep-surveys/causal-perturbation-data-worlds.md`

---
title: "Deep Survey 03: Causal Perturbation Data Worlds & scConcept"
slug: "causal-perturbation-data-worlds"
fundamental_limit: "information"
source: "raw-material/frontier-sources/causal-perturbation-data-worlds-and-scconcept-2026.md"
source_sha256: "a227206f3dd74aba8e4b4966810c1d19140b884110c4afa79a2e3301554cecc6"
inspection_scope: "complete_source_read"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Deep Survey 03: Causal Perturbation Data Worlds & scConcept

> **Pinned Frontier Source:** `raw-material/frontier-sources/causal-perturbation-data-worlds-and-scconcept-2026.md` (`sha256: a227206f3dd74aba...`)
> **Deterministic Lab:** `labs/lab03_causal_perturbation_recovery.py`

# Causal Perturbation Data Worlds and Interpretable Single-Cell Models (2026)

## 1. Moving from Passive Atlases to Causal Control (`[Published Paper / Practitioner Post]`)
- **Nature Methods 2026 Methods of the Year (Arc Institute / Hani Goodarzi, Dec 4, 2026):** Observational single-cell atlases capture correlation, not causal intervention; genome-scale perturbation data worlds are required to predict unseen gene-knockout and drug responses.
- **scConcept (Fabian Theis Lab, Nov 23, 2026):** Interpretable single-cell foundation model aligning latent features with biological concepts for predicting and controlling cell transitions.

## Disproof Check
Run `python3 labs/lab03_causal_perturbation_recovery.py` to verify the exact mechanism under limit `information`.

## Source: `research/deep-surveys/cofolding-active-sites-and-waters.md`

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

## Source: `research/deep-surveys/cryodino-3d-cellular-tomography.md`

---
title: "Deep Survey 07: CryoDINO: 3D Self-Supervised Cellular Tomography"
slug: "cryodino-3d-cellular-tomography"
fundamental_limit: "information"
source: "raw-material/frontier-sources/cryodino-3d-cellular-tomography-2026.md"
source_sha256: "42407352a50b0b1c0fd5966811d90b57792c464afc802d4f54f293b97a7671e4"
inspection_scope: "complete_source_read"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Deep Survey 07: CryoDINO: 3D Self-Supervised Cellular Tomography

> **Pinned Frontier Source:** `raw-material/frontier-sources/cryodino-3d-cellular-tomography-2026.md` (`sha256: 42407352a50b0b1c...`)
> **Deterministic Lab:** `labs/lab07_cryoet_snr_detection.py`

# CryoDINO: 3D Foundation Models for Cellular Cryo-Electron Tomography (Nov 2026)

## 1. Seeing Native Molecules Inside Whole Cells (`[Published Paper / Practitioner Post]`)
- Cryo-electron tomography (cryo-ET) images intact cells in 3D, but extreme imaging noise and missing-wedge artifacts make manual membrane tracing and particle picking painfully slow.
- **CryoDINO (`arXiv:2611.35228`, Nov 30, 2026):** Self-supervised 3D vision foundation model trained on unlabeled 3D tomograms to segment membranes and localize native molecular complexes in situ.

## Disproof Check
Run `python3 labs/lab07_cryoet_snr_detection.py` to verify the exact mechanism under limit `information`.

## Source: `research/deep-surveys/dual-decision-wetlab-active-learning.md`

---
title: "Deep Survey 08: Dual-Decision Wet-Lab Loops & Biopharma Economics"
slug: "dual-decision-wetlab-active-learning"
fundamental_limit: "feedback_or_delay"
source: "raw-material/frontier-sources/dual-decision-wetlab-loops-and-biopharma-economics-2026.md"
source_sha256: "86a452cd2d1f31ea77633f0acf775c96be5365f15b53041da51761ca301365b9"
inspection_scope: "complete_source_read"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Deep Survey 08: Dual-Decision Wet-Lab Loops & Biopharma Economics

> **Pinned Frontier Source:** `raw-material/frontier-sources/dual-decision-wetlab-loops-and-biopharma-economics-2026.md` (`sha256: 86a452cd2d1f31ea...`)
> **Deterministic Lab:** `labs/lab08_dual_decision_wetlab_loop.py`

# Dual-Decision Wet-Lab Loops and 2026 Biopharma Deal Economics (2026)

## 1. Pipeline Decision vs. Model Decision (`[Practitioner Post]`)
- Ray Chen (Nov 11, 2026) formalized the core closed-loop tension: every wet-lab experiment serves two competing decisions—(1) a **pipeline decision** (exploit top predicted molecules to advance a drug candidate) and (2) a **model decision** (explore uncertain regions to shrink model error for the next round).
- **Commercial scale (Dec 2026):** The 15 largest 2026 biopharma × AI partnerships reached roughly **$27 billion** in potential deal value (with over **$470M** in identifiable upfront cash across 10 deals, including Chai Discovery + Gilead on Dec 8, 2026), shifting value toward teams with tight wet-lab feedback velocity.

## Disproof Check
Run `python3 labs/lab08_dual_decision_wetlab_loop.py` to verify the exact mechanism under limit `feedback_or_delay`.

## Source: `research/deep-surveys/gibbs-conformational-ensembles.md`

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

## Source: `research/deep-surveys/looped-virtual-cells-and-aido-cell.md`

---
title: "Deep Survey 02: Looped Virtual Cells & Modality Encoders (AIDO.Cell)"
slug: "looped-virtual-cells-and-aido-cell"
fundamental_limit: "waiting_or_movement"
source: "raw-material/frontier-sources/looped-virtual-cells-and-aido-cell-2026.md"
source_sha256: "511aeaa21b85a6d0251a2eb0f0d1897b9d952bb5444700d7f922e7d6e2712ca9"
inspection_scope: "complete_source_read"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Deep Survey 02: Looped Virtual Cells & Modality Encoders (AIDO.Cell)

> **Pinned Frontier Source:** `raw-material/frontier-sources/looped-virtual-cells-and-aido-cell-2026.md` (`sha256: 511aeaa21b85a6d0...`)
> **Deterministic Lab:** `labs/lab02_looped_virtual_cell_signaling.py`

# Looped Virtual Cells and AIDO.Cell Modality Encoders (Dec 2026)

## 1. Iterative Computation for Cellular State (`[Published Paper / Practitioner Post]`)
- **Looped Virtual Cell (Xaira / Bo Wang, Dec 17, 2026):** Applies looped transformer weight reuse to virtual cell modeling so the network runs iterative multi-step signaling refinement without multiplying parameter count.
- **AIDO.Cell (Eric Xing, Nature Methods Dec 16, 2026):** Builds modality-specific protein and cellular-state encoders so virtual cells fuse sequence, expression, and structural signals cleanly.

## Disproof Check
Run `python3 labs/lab02_looped_virtual_cell_signaling.py` to verify the exact mechanism under limit `waiting_or_movement`.
