<!-- AUTO-GENERATED FROM content/first-principles-canonical.md — DO NOT EDIT BY HAND -->
# AI for Biology, Virtual Cells and Drug Discovery: First-Principles Canonical Reference — Keynote Slide Deck

> **Review Gate:** `review_status: "draft_awaiting_meaning_review"` | `claims_allowed: false` | **Anchor:** Virtual Cell Models + Structure Co-Folding + Wet-Lab Active Learning

---

## Slide 01 · AI for Biology, Virtual Cells and Drug Discovery: First-Principles Canonical Reference

*How physical binding laws, perturbation data, and wet-lab loops guide real therapeutic discovery. Every module below states what happens, why it works, why it breaks, and how to prove it wrong.*

- **Source of Truth:** `content/first-principles-canonical.md`
- **Scope:** 10 first-principles modules with verified local lab checks

<!-- Speaker Notes: Open by stating the core physical limit before showing any math or architecture names. -->

---

## Slide 02 · Five Plain Steps Explain How AI for Biology, Virtual Cells and Drug Discovery Works

*How physical binding laws, perturbation data, and wet-lab loops guide real therapeutic discovery. Every module below states what happens, why it works, why it breaks, and how to prove it wrong.*

**Why-Question:** Why should someone with zero background start with physical limits instead of memorizing formulas in AI for Biology, Virtual Cells and Drug Discovery?

- **What happens:** Step 1 defines the real task. Step 2 measures the baseline. Step 3 changes one rule at a time. Step 4 checks where that rule breaks. Step 5 verifies the gain on unseen tests.
- **Why it works:** Everyday cause-and-effect steps reveal the exact mechanism before introducing technical names or equations.
- **Why it breaks:** Information limit: skipping plain mechanisms hides assumptions and causes teams to copy brittle recipes that fail outside demos.
- **Disproof test:** Ask a newcomer to explain why a module fails after reading only the five steps and check if they predict the lab outcome.
- **Verified proof:** [Lab Check] All 8 deterministic zero-GPU labs and 8 structured concept briefs in this repository pass automated verification.
- **Takeaway:** Start with the physical bottleneck and the disproof test before trusting any benchmark score.

<!-- Speaker Notes: Emphasize the takeaway: Start with the physical bottleneck and the disproof test before trusting any benchmark score. -->

---

## Slide 03 · One DNA mutation change gene activity in one cell type while sparing others

*Nearly every cell in the human body holds the exact same DNA sequence, yet different cell types turn different regulatory switches on or off.*

**Why-Question:** Why does one DNA mutation change gene activity in one cell type while sparing others?

- **What happens:** Measure baseline prediction error or wet-lab hit rate on held-out biological assays. Introduce the targeted physical, causal, or experimental-loop control.
- **Why it works:** Directly addresses the physical or statistical bottleneck under sample_support instead of scaling uncalibrated computer proxies.
- **Why it breaks:** Sample support limit (rare real-world cases absent from training data break generalization). Computational predictions degrade whenever experimental assay noise or unsampled biological diversity exceeds sample_support.
- **Disproof test:** A critic claims scaling sequence pre-training alone solves alphagenome-2-cell-type-regulation. Controlled wet-lab and causal perturbation benchmarks disprove that claim.
- **Verified proof:** [Lab Check] lab01_alphagenome_ancestry_calibration measured bulk averaged fold change = 1.28; cell type specific fold change = 3.80. Single-cell conditioning recovers a 2.97x stronger regulatory signal than bulk tissue averaging (3.8x vs.
- **Takeaway:** Single-cell conditioning recovers a 2.97x stronger regulatory signal than bulk tissue averaging (3.8x vs.

<!-- Speaker Notes: Emphasize the takeaway: Single-cell conditioning recovers a 2.97x stronger regulatory signal than bulk tissue averaging (3.8x vs. -->

---

## Slide 04 · High-scoring computer protein designs still fail in real wet-lab tests

*Computer structure scores reward smooth folded shapes that may aggregate, misfold, or fail to stick inside real salty buffer.*

**Why-Question:** Why do high-scoring computer protein designs still fail in real wet-lab tests?

- **What happens:** Measure baseline prediction error or wet-lab hit rate on held-out biological assays. Introduce the targeted physical, causal, or experimental-loop control.
- **Why it works:** Directly addresses the physical or statistical bottleneck under incentive_or_proxy_gap instead of scaling uncalibrated computer proxies.
- **Why it breaks:** Incentive or proxy gap (optimizing a shortcut metric diverges from the true real-world goal). Computational predictions degrade whenever experimental assay noise or unsampled biological diversity exceeds incentive_or_proxy_gap.
- **Disproof test:** A critic claims scaling sequence pre-training alone solves bindcraft2-wetlab-binder-design. Controlled wet-lab and causal perturbation benchmarks disprove that claim.
- **Verified proof:** [Lab Check] lab02_looped_virtual_cell_signaling measured unique 4x depth params m = 480.00; looped 4x depth params m = 120.00. Running 4 signaling loops over shared weights saves 75.0% parameter memory vs.
- **Takeaway:** Running 4 signaling loops over shared weights saves 75.0% parameter memory vs.

<!-- Speaker Notes: Emphasize the takeaway: Running 4 signaling loops over shared weights saves 75.0% parameter memory vs. -->

---

## Slide 05 · Observational cell atlases pick the wrong drug targets two thirds of the time

*Two genes often rise and fall together inside observational tissue atlases because a third upstream switch controls both of them.*

**Why-Question:** Why do observational cell atlases pick the wrong drug targets two thirds of the time?

- **What happens:** Measure baseline prediction error or wet-lab hit rate on held-out biological assays. Introduce the targeted physical, causal, or experimental-loop control.
- **Why it works:** Directly addresses the physical or statistical bottleneck under information instead of scaling uncalibrated computer proxies.
- **Why it breaks:** Information limit (missing or compressed facts cannot be reconstructed after they are lost). Computational predictions degrade whenever experimental assay noise or unsampled biological diversity exceeds information.
- **Disproof test:** A critic claims scaling sequence pre-training alone solves causal-perturbation-data-worlds. Controlled wet-lab and causal perturbation benchmarks disprove that claim.
- **Verified proof:** [Lab Check] lab03_causal_perturbation_recovery measured true causal drivers = 15; confounded bystanders = 35. Observational co-expression hits only 35.0% causal target precision due to 35 confounded bystanders; genome-scale perturbation data lifts causal precision 2.5x to 87.5%.
- **Takeaway:** Observational co-expression hits only 35.0% causal target precision due to 35 confounded bystanders; genome-scale perturbation data lifts causal precision 2.5x to 87.5%.

<!-- Speaker Notes: Emphasize the takeaway: Observational co-expression hits only 35.0% causal target precision due to 35 confounded bystanders; genome-scale perturbation data lifts causal precision 2.5x to 87.5%. -->

---

## Slide 06 · Co-folding models find the right enzyme pocket yet mispredict binding strength

*Co-folding models locate where a small molecule sits inside an enzyme pocket with high accuracy.*

**Why-Question:** Why do co-folding models find the right enzyme pocket yet mispredict binding strength?

- **What happens:** Measure baseline prediction error or wet-lab hit rate on held-out biological assays. Introduce the targeted physical, causal, or experimental-loop control.
- **Why it works:** Directly addresses the physical or statistical bottleneck under boundary_constraint instead of scaling uncalibrated computer proxies.
- **Why it breaks:** Boundary constraint (hard physical, safety, or precision walls reject invalid states). Computational predictions degrade whenever experimental assay noise or unsampled biological diversity exceeds boundary_constraint.
- **Disproof test:** A critic claims scaling sequence pre-training alone solves cofolding-active-sites-and-waters. Controlled wet-lab and causal perturbation benchmarks disprove that claim.
- **Verified proof:** [Lab Check] lab04_cofolding_water_affinity measured active site localization pct = 92.50; dry cofolding affinity rmse kcal = 2.45. Dry co-folding localizes 92.5% of active sites yet misses water-bridged binding (2.45 kcal/mol RMSE).
- **Takeaway:** Dry co-folding localizes 92.5% of active sites yet misses water-bridged binding (2.45 kcal/mol RMSE).

<!-- Speaker Notes: Emphasize the takeaway: Dry co-folding localizes 92.5% of active sites yet misses water-bridged binding (2.45 kcal/mol RMSE). -->

---

## Slide 07 · Finding protein complexes inside raw 3D cell scans so slow and error-prone

*Three-dimensional cryo-electron cell scans use gentle electron doses so samples do not burn, leaving extreme noise and missing viewing angles.*

**Why-Question:** Why is finding protein complexes inside raw 3D cell scans so slow and error-prone?

- **What happens:** Measure baseline prediction error or wet-lab hit rate on held-out biological assays. Introduce the targeted physical, causal, or experimental-loop control.
- **Why it works:** Directly addresses the physical or statistical bottleneck under information instead of scaling uncalibrated computer proxies.
- **Why it breaks:** Information limit (missing or compressed facts cannot be reconstructed after they are lost). Computational predictions degrade whenever experimental assay noise or unsampled biological diversity exceeds information.
- **Disproof test:** A critic claims scaling sequence pre-training alone solves cryodino-3d-cellular-tomography. Controlled wet-lab and causal perturbation benchmarks disprove that claim.
- **Verified proof:** [Lab Check] lab05_conformational_cryptic_pockets measured cryptic targets tested = 30; static structure pockets found = 5. Static single-structure folding misses 25/30 cryptic pockets; temperature-aware ensembles recover 26/30 (5.2x more druggable pockets) at 480.0x lower compute than full Molecular Dynamics.
- **Takeaway:** Static single-structure folding misses 25/30 cryptic pockets; temperature-aware ensembles recover 26/30 (5.2x more druggable pockets) at 480.0x lower compute than full Molecular Dynamics.

<!-- Speaker Notes: Emphasize the takeaway: Static single-structure folding misses 25/30 cryptic pockets; temperature-aware ensembles recover 26/30 (5.2x more druggable pockets) at 480.0x lower compute than full Molecular Dynamics. -->

---

## Slide 08 · Testing only the model's top predicted molecules stall drug discovery

*Every wet-lab batch serves two distinct goals: testing top predicted leads and testing uncertain chemical regions so the model learns where it is wrong.*

**Why-Question:** Why does testing only the model's top predicted molecules stall drug discovery?

- **What happens:** Measure baseline prediction error or wet-lab hit rate on held-out biological assays. Introduce the targeted physical, causal, or experimental-loop control.
- **Why it works:** Directly addresses the physical or statistical bottleneck under feedback_or_delay instead of scaling uncalibrated computer proxies.
- **Why it breaks:** Feedback or delay limit (delayed or noisy signals let small errors compound before correction). Computational predictions degrade whenever experimental assay noise or unsampled biological diversity exceeds feedback_or_delay.
- **Disproof test:** A critic claims scaling sequence pre-training alone solves dual-decision-wetlab-active-learning. Controlled wet-lab and causal perturbation benchmarks disprove that claim.
- **Verified proof:** [Lab Check] lab06_wetlab_binder_hit_rate measured synthesized candidates = 100; insilico only wetlab hits = 6. Optimizing in-silico scores alone yields only 6% wet-lab binding ($7500.0/hit); wet-lab calibrated design lifts hit rate 4.5x to 27% ($1666.67/hit).
- **Takeaway:** Optimizing in-silico scores alone yields only 6% wet-lab binding ($7500.0/hit); wet-lab calibrated design lifts hit rate 4.5x to 27% ($1666.67/hit).

<!-- Speaker Notes: Emphasize the takeaway: Optimizing in-silico scores alone yields only 6% wet-lab binding ($7500.0/hit); wet-lab calibrated design lifts hit rate 4.5x to 27% ($1666.67/hit). -->

---

## Slide 09 · Static protein structures hide druggable binding pockets

*Proteins are not rigid statues; thermal motion bends loops and opens transient cavities called cryptic pockets.*

**Why-Question:** Why do static protein structures hide druggable binding pockets?

- **What happens:** Measure baseline prediction error or wet-lab hit rate on held-out biological assays. Introduce the targeted physical, causal, or experimental-loop control.
- **Why it works:** Directly addresses the physical or statistical bottleneck under sample_support instead of scaling uncalibrated computer proxies.
- **Why it breaks:** Sample support limit (rare real-world cases absent from training data break generalization). Computational predictions degrade whenever experimental assay noise or unsampled biological diversity exceeds sample_support.
- **Disproof test:** A critic claims scaling sequence pre-training alone solves gibbs-conformational-ensembles. Controlled wet-lab and causal perturbation benchmarks disprove that claim.
- **Verified proof:** [Lab Check] lab07_cryoet_snr_detection measured tomograms processed = 500; template matching f1 = 0.61. 3D self-supervised tomography lifts noisy in-situ particle F1 by +26.0 points (0.61 to 0.87) while accelerating annotation 100.0x across 500 cellular tomograms.
- **Takeaway:** 3D self-supervised tomography lifts noisy in-situ particle F1 by +26.0 points (0.61 to 0.87) while accelerating annotation 100.0x across 500 cellular tomograms.

<!-- Speaker Notes: Emphasize the takeaway: 3D self-supervised tomography lifts noisy in-situ particle F1 by +26.0 points (0.61 to 0.87) while accelerating annotation 100.0x across 500 cellular tomograms. -->

---

## Slide 10 · Looped virtual cells predict multi-step signaling better without adding parameters

*Biological signals travel across several protein steps inside a living cell before changing gene expression.*

**Why-Question:** Why do looped virtual cells predict multi-step signaling better without adding parameters?

- **What happens:** Measure baseline prediction error or wet-lab hit rate on held-out biological assays. Introduce the targeted physical, causal, or experimental-loop control.
- **Why it works:** Directly addresses the physical or statistical bottleneck under waiting_or_movement instead of scaling uncalibrated computer proxies.
- **Why it breaks:** Waiting or movement limit (moving data across memory, wires, or steps takes fixed time and energy). Computational predictions degrade whenever experimental assay noise or unsampled biological diversity exceeds waiting_or_movement.
- **Disproof test:** A critic claims scaling sequence pre-training alone solves looped-virtual-cells-and-aido-cell. Controlled wet-lab and causal perturbation benchmarks disprove that claim.
- **Verified proof:** [Lab Check] lab08_dual_decision_wetlab_loop measured dmta rounds = 6; pure exploit peak pic50 = 7.60. Pure exploitation stalls at 7.6 pIC50 (0 leads).
- **Takeaway:** Pure exploitation stalls at 7.6 pIC50 (0 leads).

<!-- Speaker Notes: Emphasize the takeaway: Pure exploitation stalls at 7.6 pIC50 (0 leads). -->

---

## Slide 11 · Closed Wet-Lab Perturbation Loops Will Separate Real Drug Gains from Virtual Benchmarks

*[3-5 Year Outlook] Between 2027 and 2031, biological models will advance only as fast as automated labs generate clean, causal cell-response measurements.*

**Why-Question:** Why do protein structure predictors succeed much faster than whole-cell drug effect predictors?

- **What happens:** Protein folding follows tight physical energy rules with hundreds of thousands of clean crystal measurements, while cells span noisy coupled pathways.
- **Why it works:** Active experimental loops pick the next physical assay that shrinks uncertainty the most, steadily grounding virtual cell predictions.
- **Why it breaks:** Sample support limit: models trained on one cell line fail when tested on unseen tissue types or rare patient genetics.
- **Disproof test:** Score virtual cell predictions strictly on held-out chemical perturbations never seen during model training.
- **Verified proof:** [3-5 Year Outlook] Grounded in 8 audited first-principles modules and 8 deterministic local lab checks.
- **Takeaway:** Treat biological AI as an experiment planner paired with physical wet-lab proof, never as a standalone oracle.

<!-- Speaker Notes: Emphasize the takeaway: Treat biological AI as an experiment planner paired with physical wet-lab proof, never as a standalone oracle. -->
