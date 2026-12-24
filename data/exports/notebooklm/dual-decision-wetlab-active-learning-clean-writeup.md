# Why does testing only the model's top predicted molecules stall drug discovery? — Clean Companion Writeup

> **Domain:** `ai-for-biology-virtual-cells-and-drug-discovery-concepts-research` · **Fundamental Limit:** `feedback_or_delay` · **Status:** `draft_awaiting_meaning_review`

## 1. Plain-Language Takeaway
**Puzzle:** Why does testing only the model's top predicted molecules stall drug discovery?

Every wet-lab batch serves two distinct goals: testing top predicted leads and testing uncertain chemical regions so the model learns where it is wrong. Spending one hundred percent of lab slots on top predictions traps search inside one weak chemical family. Reserving thirty percent for uncertainty exploration and cutting lab turnaround multiplies real lead discovery.

## 2. 5-Rung Why-Ladder
1. **What changed:** Replacing static single-view biological modeling with grounded, experimentally coupled pipelines targeting dual-decision-wetlab-active-learning.
2. **Why it helps:** Directly addresses the physical or statistical bottleneck under feedback_or_delay instead of scaling uncalibrated computer proxies.
3. **Why that matters:** Clinical and wet-lab budgets are expensive and slow; fixing the true limiting mechanism multiplies real experimental hit rates.
4. **Simple picture:** A bridge builder tests real steel beam samples under changing weather temperatures rather than trusting one dry indoor computer drawing.
5. **What would disprove it:** Run the deterministic verification script for dual-decision-wetlab-active-learning comparing naive baseline against the grounded intervention; if naive baseline matches experimental accuracy and cost, the intervention is unnecessary.

## 3. Analogy & Where It Breaks
- **Familiar example:** A soil lab tests samples from every corner of a farm rather than repeatedly re-testing the one sunny patch beside the barn.
- **Where it breaks:** Living cells exhibit non-linear genetic feedback loops and transient 3D conformations far richer than static soil chemistry.

## 4. Active-Recall Transfer Check
- **Scenario:** A biotech team spends its entire quarterly assay budget synthesizing only the top 100 computer-scored molecules from one narrow scaffold.
- **Question:** *Why does potency stall by quarter two, and how should they split the next assay batch?*
- **Strong answer:** Diagnoses pure-exploitation trap and prescribes splitting batches between top leads and high-uncertainty exploration to shrink model error.
- **Common misconception:** Assumes running the same computer scorer for more epochs will discover a new scaffold without wet-lab feedback.
