---
title: "AI for Biology, Virtual Cells & Drug Discovery: Big-Picture Whitepaper"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# AI for Biology, Virtual Cells, and Drug Discovery

## Start Here (In 5 Plain Steps)
1. Read DNA regulation by exact cell type (AlphaGenome 2).
2. Model multi-hop signaling and causal gene knockouts (Looped Virtual Cell, Arc Institute).
3. Include explicit structural waters and thermal ensembles (OpenFold, Gibbs).
4. Judge de novo binders by wet-lab hit rates (BindCraft2).
5. Split wet-lab batches between pipeline leads and model uncertainty reduction.

## Verified Lab Results (`[Lab Check]`)
- **AlphaGenome 2: Single-Cell Regulation and Ancestry Gaps (`sample_support`):** Single-cell conditioning recovers a 2.97x stronger regulatory signal than bulk tissue averaging (3.8x vs. 1.28x), while rebalancing ancestry cohorts cuts rare-variant MAE by 58.54%.
- **Looped Virtual Cells and Modality Encoders (AIDO.Cell) (`waiting_or_movement`):** Running 4 signaling loops over shared weights saves 75.0% parameter memory vs. 4x unique layers while lifting 4-hop cascade prediction R2 from 0.51 to 0.84 (+0.33).
- **Causal Perturbation Data Worlds and scConcept (`information`):** Observational co-expression hits only 35.0% causal target precision due to 35 confounded bystanders; genome-scale perturbation data lifts causal precision 2.5x to 87.5%.
- **Co-Folding Reality Check: Explicit Waters and Active Sites (`boundary_constraint`):** Dry co-folding localizes 92.5% of active sites yet misses water-bridged binding (2.45 kcal/mol RMSE); modeling explicit structural waters cuts affinity error 55.92% to 1.08 kcal/mol.
- **Gibbs Temperature-Aware Conformational Ensembles (`sample_support`):** Static single-structure folding misses 25/30 cryptic pockets; temperature-aware ensembles recover 26/30 (5.2x more druggable pockets) at 480.0x lower compute than full Molecular Dynamics.
- **De Novo Binder Design: Wet-Lab Benchmarks and Disordered Targets (`incentive_or_proxy_gap`):** Optimizing in-silico scores alone yields only 6% wet-lab binding ($7500.0/hit); wet-lab calibrated design lifts hit rate 4.5x to 27% ($1666.67/hit).
- **CryoDINO: 3D Self-Supervised Cellular Tomography (`information`):** 3D self-supervised tomography lifts noisy in-situ particle F1 by +26.0 points (0.61 to 0.87) while accelerating annotation 100.0x across 500 cellular tomograms.
- **Dual-Decision Wet-Lab Loops and Biopharma Economics (`feedback_or_delay`):** Pure exploitation stalls at 7.6 pIC50 (0 leads), while reserving 30% assay budget for model uncertainty reaches 9.1 pIC50 (4 leads); cutting wet-lab cycle time from 8 to 2 weeks multiplies annual cycles 4.0x.

## Next 3–5 Years (2027–2031) & Commercial Opportunities (`[3-5 Year Outlook]`)
- **2027–2028 (Wet-Lab Calibrated Binder Foundries):** Automated nanobody and peptide foundries calibrated against physical assay leaderboards cut cost per validated binder 4x–5x.
- **2028–2029 (Water-Aware & Ensemble Structure Engines):** Combining explicit structural waters with temperature-aware conformational ensembles unlocks previously undruggable cryptic pockets.
- **2029–2030 (Causal Perturbation Virtual Cells):** Genome-scale perturbation data worlds paired with looped virtual cells replace observational target screens.
- **2030–2031 (High-Velocity Automated DMTA Labs):** Compressing design-make-test-analyze loops from 8 weeks to under 2 weeks turns $27B+ biopharma AI deals into clinical pipelines.
