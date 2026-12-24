# AI for Biology, Virtual Cells, and Drug Discovery: First-Principles Course

> **Draft Status:** `review_status: "draft_awaiting_meaning_review"` | `claims_allowed: false`

An 8-week first-principles course covering condition-specific regulatory genomics (AlphaGenome 2), looped virtual cells (Xaira, AIDO.Cell), causal perturbation data worlds (Arc Institute, scConcept), explicit-water co-folding (AlphaFold 3 / Boltz-2 / OpenFold), conformational ensembles (Gibbs), wet-lab binder benchmarks (BindCraft2), 3D cryo-ET tomography (CryoDINO), and dual-decision wet-lab active learning.
Anchored on **102 SHA-256-pinned primary sources** (**94** mined LinkedIn posts including **61** from Aug–Dec 2026 + **8** frontier paper briefs).

## Start Here: How AI Models Living Cells and Medicines (In 5 Plain Steps)

1. **Read DNA by exact cell type:** Condition-specific models (AlphaGenome 2) predict single-base gene regulation per cell type while requiring diverse ancestry cohorts.
2. **Simulate multi-hop signaling and causal knockouts:** Looped virtual cells and perturbation data worlds separate true causal drivers from correlated bystanders.
3. **Model explicit water and thermal motion:** Co-folding with explicit structural waters and temperature-aware ensembles (Gibbs) captures catalytic geometry and cryptic drug pockets.
4. **Benchmark binders in real wet labs:** Wet-lab nanobody leaderboards (BindCraft2) replace uncalibrated computer scores with physical binding hit rates.
5. **Run dual-decision wet-lab loops:** Reserve assay capacity for both advancing top leads and shrinking model uncertainty while compressing lab turnaround cycles.

## Bespoke 2.5D Architectural Plates

![Regulatory Genomics and Single-Base Variant Atlas](whitepaper/assets/bio_regulatory_genomics_25d.jpg)
![Protein-Ligand Co-Folding and Binding Affinity](whitepaper/assets/bio_cofolding_binding_25d.jpg)
![Virtual Cell Perturbation and Closed-Loop Wet-Lab Validation](whitepaper/assets/bio_virtual_cell_loop_25d.jpg)

## Interactive Course Surfaces

| Deliverable | Path | Purpose |
| :--- | :--- | :--- |
| Course Portal | [`site/index.html`](site/index.html) | 5-step primer, filterable 8-module explorer, lab table, 2.5D gallery |
| Big-Picture Whitepaper | [`site/whitepaper.html`](site/whitepaper.html) | Synthesis, SVG chart, and 2027–2031 Commercial Opportunities |
| 16-Slide Keynote Deck | [`site/deck.html`](site/deck.html) | Keyboard-navigable 16-slide deck with speaker notes and PDF print |
| Active Learning Workbench | [`site/learn.html`](site/learn.html) | Interactive MML briefs, 5-Rung Why-Ladders, and transfer quizzes |
| 24 NotebookLM Kits | [`data/exports/notebooklm/INDEX.md`](data/exports/notebooklm/INDEX.md) | 8 clean writeups, 8 source packs, 8 podcast prompts |

## Verified Zero-GPU Python Labs (`lab01`–`lab08`)

```bash
python3 labs/run_all_labs.py
```

| Lab ID | Fundamental Limit | Verified Takeaway |
| :--- | :--- | :--- |
| [`labs/lab01_alphagenome_ancestry_calibration.py`](labs/lab01_alphagenome_ancestry_calibration.py) | `sample_support` | Single-cell conditioning recovers a 2.97x stronger regulatory signal than bulk tissue averaging (3.8x vs. 1.28x), while rebalancing ancestry cohorts cuts rare-variant MAE by 58.54%. |
| [`labs/lab02_looped_virtual_cell_signaling.py`](labs/lab02_looped_virtual_cell_signaling.py) | `waiting_or_movement` | Running 4 signaling loops over shared weights saves 75.0% parameter memory vs. 4x unique layers while lifting 4-hop cascade prediction R2 from 0.51 to 0.84 (+0.33). |
| [`labs/lab03_causal_perturbation_recovery.py`](labs/lab03_causal_perturbation_recovery.py) | `information` | Observational co-expression hits only 35.0% causal target precision due to 35 confounded bystanders; genome-scale perturbation data lifts causal precision 2.5x to 87.5%. |
| [`labs/lab04_cofolding_water_affinity.py`](labs/lab04_cofolding_water_affinity.py) | `boundary_constraint` | Dry co-folding localizes 92.5% of active sites yet misses water-bridged binding (2.45 kcal/mol RMSE); modeling explicit structural waters cuts affinity error 55.92% to 1.08 kcal/mol. |
| [`labs/lab05_conformational_cryptic_pockets.py`](labs/lab05_conformational_cryptic_pockets.py) | `sample_support` | Static single-structure folding misses 25/30 cryptic pockets; temperature-aware ensembles recover 26/30 (5.2x more druggable pockets) at 480.0x lower compute than full Molecular Dynamics. |
| [`labs/lab06_wetlab_binder_hit_rate.py`](labs/lab06_wetlab_binder_hit_rate.py) | `incentive_or_proxy_gap` | Optimizing in-silico scores alone yields only 6% wet-lab binding ($7500.0/hit); wet-lab calibrated design lifts hit rate 4.5x to 27% ($1666.67/hit). |
| [`labs/lab07_cryoet_snr_detection.py`](labs/lab07_cryoet_snr_detection.py) | `information` | 3D self-supervised tomography lifts noisy in-situ particle F1 by +26.0 points (0.61 to 0.87) while accelerating annotation 100.0x across 500 cellular tomograms. |
| [`labs/lab08_dual_decision_wetlab_loop.py`](labs/lab08_dual_decision_wetlab_loop.py) | `feedback_or_delay` | Pure exploitation stalls at 7.6 pIC50 (0 leads), while reserving 30% assay budget for model uncertainty reaches 9.1 pIC50 (4 leads); cutting wet-lab cycle time from 8 to 2 weeks multiplies annual cycles 4.0x. |
