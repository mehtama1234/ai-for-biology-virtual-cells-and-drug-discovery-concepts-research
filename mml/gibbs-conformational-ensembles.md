# Why do static protein structures hide druggable binding pockets?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** motion, heat, pocket, static, ensemble

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** Why do static protein structures hide druggable binding pockets?

Proteins are not rigid statues; thermal motion bends loops and opens transient cavities called cryptic pockets. A single frozen crystal structure hides most of these temporary openings. Temperature-aware conformational ensemble predictors sample realistic thermal states hundreds of times faster than classical physics simulations.

## 5-Rung Why-Ladder (Fundamental Limit: `sample_support`)
1. **What changed:** Replacing static single-view biological modeling with grounded, experimentally coupled pipelines targeting gibbs-conformational-ensembles.
2. **Why it helps:** Directly addresses the physical or statistical bottleneck under sample_support instead of scaling uncalibrated computer proxies.
3. **Why that matters:** Clinical and wet-lab budgets are expensive and slow; fixing the true limiting mechanism multiplies real experimental hit rates.
4. **Simple picture:** A bridge builder tests real steel beam samples under changing weather temperatures rather than trusting one dry indoor computer drawing.
5. **What would disprove it:** Run the deterministic verification script for gibbs-conformational-ensembles comparing naive baseline against the grounded intervention; if naive baseline matches experimental accuracy and cost, the intervention is unnecessary.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** A soil lab tests samples from every corner of a farm rather than repeatedly re-testing the one sunny patch beside the barn.
- **Where the analogy breaks:** Living cells exhibit non-linear genetic feedback loops and transient 3D conformations far richer than static soil chemistry.
- **Boundary / counterexample:** Computational predictions degrade whenever experimental assay noise or unsampled biological diversity exceeds sample_support.
- **Transfer puzzle:** A biotech team spends its entire quarterly assay budget synthesizing only the top 100 computer-scored molecules from one narrow scaffold. *Why does potency stall by quarter two, and how should they split the next assay batch?*
  - *Strong answer:* Diagnoses pure-exploitation trap and prescribes splitting batches between top leads and high-uncertainty exploration to shrink model error.
  - *Common misconception:* Assumes running the same computer scorer for more epochs will discover a new scaffold without wet-lab feedback.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Gibbs Conformational Ensembles** (grounded computational-experimental mechanism addressing sample_support)
- **Source:** `research/deep-surveys/gibbs-conformational-ensembles.md` (SHA-256: `7b7e046b5cf4ea26…`)
- **What proof does not establish:** Does not prove that in-vitro binding or cellular perturbation accuracy guarantees human clinical Phase III safety.
