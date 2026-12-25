# AI for Biology, Virtual Cells and Drug Discovery — Keynote Slide Deck

> **Review Gate:** `review_status: "draft_awaiting_meaning_review"` | `claims_allowed: false` | **Anchor:** Virtual Cell Models + Structure Co-Folding + Wet-Lab Active Learning

---

## Slide 01 · AI for Biology, Virtual Cells and Drug Discovery

*Predicting a Static Crystal Shape Is Easy Compared to Causality, Water Physics, and Living Cells*

---

## Slide 02 · Five Plain Steps Explain How Physical Biology Limits AI Drug Discovery

*Virtual biological models succeed only when grounded in single-cell causality, explicit water physics, conformational motion, and fast physical wet-lab loops.*

**Why-Question:** Why can an AI model predict protein shapes accurately yet still fail to predict whether a drug will work inside a living human cell?

- **What happens:** Models pair multi-scale biological measurements with iterative wet-lab assays that test physical binding and cellular cause-and-effect directly.
- **Why it works:** Grounding predictions in causal perturbations and explicit binding physics prevents computational models from chasing misleading correlations.
- **Why it breaks:** Sample support limit: models trained on narrow cell lines or dry static crystals fail when deployed on unseen tissues or moving drug targets.
- **Disproof test:** Ask a newcomer to read these five steps and predict why optimizing an uncalibrated computer score alone yields mostly non-binding molecules in water.
- **Evidence:** Biopharma AI discovery pipelines consistently find that static structure accuracy alone does not predict clinical efficacy without causal cellular and wet-lab grounding.
- **Takeaway:** Treat biological AI as an experiment planner paired with fast physical wet-lab verification, never as a standalone oracle.

<!-- Speaker Notes: Open with the contrast between a crystal structure and a living cell — every breakthrough in AI biology comes from closing the gap to physical experiment. -->

---

## Slide 03 · Single-Cell Resolution and Diverse Ancestry Data Expose Hidden Gene Regulation

*Averaging gene activity across whole tissues dilutes cell-specific disease switches, while narrow ancestry cohorts hide rare population variants.*

**Why-Question:** Why does averaging gene activity across a whole tissue sample hide the exact DNA switches that cause disease?

- **What happens:** Genomic models condition regulatory predictions on individual cell types and train across genetically diverse human cohorts.
- **Why it works:** Separating distinct cell states stops averaging dilution, and balanced ancestry sampling provides direct support for rare population variants.
- **Why it breaks:** Sample support limit: missing cell states or under-represented ancestries leave real disease variants invisible to the model.
- **Disproof test:** Compare predicted regulatory activity in bulk tissue versus single-cell resolution, and measure rare-variant accuracy on narrow versus diverse ancestry cohorts.
- **Evidence:** Single-cell regulatory genomics (such as AlphaGenome) and multi-ancestry biobank studies confirm cell-type resolution and cohort diversity are primary drivers of variant accuracy.
- **Takeaway:** Measure regulation at single-cell resolution and balance human ancestry data before trusting genomic variant scores.

<!-- Speaker Notes: Cell-type averaging hides real switches, and narrow ancestry sampling misses rare variants — data resolution limits every downstream model. -->

---

## Slide 04 · Looped Virtual Cells Capture Multi-Hop Signaling Cascades With Compact Shared Weights

*Cells transmit signals across multi-step biochemical chains; reusing shared transformer weights across iterative loops models multi-hop cascades without exploding parameter counts.*

**Why-Question:** Why does a single feed-forward pass struggle to predict how a drug signal ripples across several steps inside a living cell?

- **What happens:** A virtual cell encoder passes cellular state through shared transformer weights across multiple signaling loops to model multi-hop cascades.
- **Why it works:** Iterative weight reuse matches multi-step biochemical dynamics while keeping total parameter footprint compact.
- **Why it breaks:** Waiting or movement limit: fixed loop counts spend extra compute on simple one-hop pathways unless step depth adapts to signal convergence.
- **Disproof test:** Compare parameter count and multi-hop signaling prediction accuracy between a single pass, unique deep stacks, and shared iterative loops.
- **Evidence:** Looped virtual-cell architectures (such as AIDO.Cell) demonstrate strong multi-hop signaling accuracy at a fraction of the parameter footprint of unique deep stacks.
- **Takeaway:** Use iterative looped state updates to model multi-hop cellular cascades without multiplying model parameter memory.

<!-- Speaker Notes: Matching neural recurrence to real multi-step cellular signaling boosts multi-hop accuracy while keeping models compact. -->

---

## Slide 05 · Genome-Scale Perturbations Separate True Causal Drivers From Confounded Bystanders

*Observational patient snapshots show dozens of genes moving together under shared stress; active genetic knockouts isolate the true causal levers worth drugging.*

**Why-Question:** Why do drug targets chosen from observational patient correlations fail so often when tested in the clinic?

- **What happens:** High-throughput perturbation assays knock out or activate individual genes to measure direct downstream effects rather than passive correlation.
- **Why it works:** Active intervention breaks upstream confounding so causal drivers separate cleanly from passive bystander genes.
- **Why it breaks:** Information limit: passive observational data contains zero interventional proof and cannot distinguish cause from shared downstream effect.
- **Disproof test:** Rank candidate disease drivers using observational co-expression versus perturbation-trained models and score precision against confirmed causal genes.
- **Evidence:** Perturb-seq and genome-scale CRISPR perturbation atlases proved active intervention is essential to separate causal therapeutic targets from correlated bystanders.
- **Takeaway:** Build drug-target models on causal perturbation experiments rather than passive observational correlations alone.

<!-- Speaker Notes: Correlation tells you what moved together; active perturbation tells you what to drug. -->

---

## Slide 06 · Explicit Structural Water Molecules Govern Co-Folding Binding Affinity

*Dry co-folding models locate protein binding pockets accurately, yet omitting trapped structural water molecules causes serious errors when ranking drug binding energy.*

**Why-Question:** Why can a co-folding model place a small-molecule drug in the exact right protein pocket and still mispredict how tightly it binds?

- **What happens:** Co-folding locates the binding pocket geometrically, and explicit water modeling scores hydrogen-bond bridges and solvent displacement energy.
- **Why it works:** Capturing physical water-mediated interactions fixes the largest missing thermodynamic term in dry structure predictions.
- **Why it breaks:** Boundary constraint: omitting solvent physics violates real binding thermodynamics, causing rank-order errors between chemically similar drug candidates.
- **Disproof test:** Compare binding-affinity rank accuracy on water-bridged protein-ligand complexes using dry co-folding versus explicit structural water physics.
- **Evidence:** Free-energy perturbation (FEP) and explicit-solvent medicinal chemistry studies confirm structural water bridges frequently decide lead potency across congeneric series.
- **Takeaway:** Use co-folding for fast pocket geometry, but model explicit structural waters before ranking drug binding affinity.

<!-- Speaker Notes: In living biology, water is never empty background space — structural water bridges often decide whether a drug binds tightly or washes away. -->

---

## Slide 07 · Temperature-Aware Ensembles Uncover Hidden Cryptic Pockets That Static Folding Misses

*Proteins breathe and flex continuously at body temperature; sampling thermal conformational ensembles exposes druggable cryptic pockets invisible in static crystal snapshots.*

**Why-Question:** Why do many important disease proteins look completely smooth and undruggable in static crystal structures?

- **What happens:** Temperature-aware generative models sample ensembles of realistic protein shapes instead of outputting a single static resting structure.
- **Why it works:** Sampling thermal conformations exposes transient cryptic pockets at a tiny fraction of classical simulation cost.
- **Why it breaks:** Sample support limit: any single-pose predictor hides transient conformations that never appear in static ground-state crystals.
- **Disproof test:** Test static single-structure folding versus temperature-aware ensembles on known cryptic-pocket proteins and compare pockets discovered and compute cost.
- **Evidence:** Boltzmann generators and conformational ensemble models (such as BioEmu and AlphaFlow) demonstrate cryptic-pocket recovery orders of magnitude faster than brute-force MD.
- **Takeaway:** Sample thermal conformational ensembles whenever targeting flexible or historically undruggable proteins.

<!-- Speaker Notes: Proteins move — static crystal snapshots miss the very pockets drugs need to bind. -->

---

## Slide 08 · Calibrating De Novo Binder Design Against Wet-Lab Data Stops Proxy Failures in Water

*Maximizing raw structure-confidence scores alone rewards sticky or misfolded proteins that fail in solution; calibrating design filters against real binding assays slashes cost per hit.*

**Why-Question:** Why do most computer-designed protein binders fail when biologists actually synthesize and test them in the lab?

- **What happens:** Computational binder generators re-weight and filter candidates using empirical wet-lab binding measurements rather than raw computer confidence scores.
- **Why it works:** Wet-lab calibration removes proxy blind spots like aggregation and misfolding that pure computer scores miss.
- **Why it breaks:** Incentive or proxy gap: maximizing uncalibrated structure-confidence scores rewards designs that game the computer metric instead of binding in solution.
- **Disproof test:** Synthesize candidates from an uncalibrated score-only pipeline versus a wet-lab calibrated pipeline and compare verified binding hits and cost per hit.
- **Evidence:** Open protein-binder competitions (such as Adaptyv Bio and AIntibody) show wet-lab calibrated filters dramatically outperform raw in-silico confidence scores on real binding.
- **Takeaway:** Calibrate de novo design scores continuously on real wet-lab binding data so every synthesis dollar buys verified hits.

<!-- Speaker Notes: Wet-lab calibration is what turns computer protein demos into real therapeutic economics. -->

---

## Slide 09 · Self-Supervised 3D Cellular Tomography Maps Proteins Inside Intact Crowded Cells

*Frozen intact cells require tiny electron doses that produce noisy 3D volumes; volumetric self-supervised vision models detect native molecular machines far better than rigid templates.*

**Why-Question:** Why is seeing proteins directly inside intact frozen cells so much harder than imaging purified proteins in a test tube?

- **What happens:** Self-supervised 3D vision encoders learn volumetric molecular features across hundreds of noisy cellular tomograms without hand-crafted templates.
- **Why it works:** Volumetric pre-training separates recurring macromolecular geometry from low-dose imaging noise far better than rigid template correlation.
- **Why it breaks:** Information limit: severe radiation dose ceilings limit raw signal-to-noise ratios, making rare small complexes hard to resolve without better detectors.
- **Disproof test:** Compare noisy in-situ particle detection F1 and annotation throughput across cellular tomograms for rigid template matching versus 3D self-supervised encoders.
- **Evidence:** Self-supervised cryo-ET models (such as CryoDINO) demonstrate strong noisy particle recognition inside crowded native cells without manual template engineering.
- **Takeaway:** Use 3D self-supervised tomography to map proteins inside real crowded cells at scale rather than relying solely on purified crystals.

<!-- Speaker Notes: We are finally moving from isolated purified proteins to seeing molecular machines work inside intact crowded cells. -->

---

## Slide 10 · Dual-Decision Wet-Lab Loops and Fast Synthesis Cycles Break Drug Discovery Stalls

*Spending every assay only on top-predicted molecules traps campaigns in local plateaus; reserving part of every round to shrink model uncertainty and cutting cycle time unlocks real leads.*

**Why-Question:** Why does testing only the model's top-predicted drug molecules every round cause discovery campaigns to stall before reaching clinical potency?

- **What happens:** Each wet-lab round allocates most assays to top potency candidates and a dedicated share to high-uncertainty molecules that maximize model learning.
- **Why it works:** Active uncertainty probing expands the model's accurate chemical domain while faster synthesis cycles compound those gains every year.
- **Why it breaks:** Feedback or delay limit: slow multi-month synthesis queues and pure exploitation lock campaigns into local potency ceilings.
- **Disproof test:** Run multi-round active learning comparing pure exploitation versus dual-decision uncertainty allocation and measure leads discovered per year.
- **Evidence:** Bayesian active-learning drug campaigns and automated synthesis foundries confirm uncertainty-aware exploration plus fast cycle times outperform pure exploitation.
- **Takeaway:** Reserve a fixed share of every wet-lab round to reduce model uncertainty, and engineer turnaround speed first because cycle rate compounds everything.

<!-- Speaker Notes: Pure exploitation stalls locally — allocating part of every fast wet-lab round to model uncertainty is what breaks through to clinical leads. -->

---

## Slide 11 · Closed Wet-Lab Perturbation Loops Will Separate Real Drug Gains From Virtual Benchmarks Through 2031

*[3-5 Year Outlook] Between 2027 and 2031, therapeutic winners will be organizations combining fast automated wet-lab loops, causal perturbation worlds, and explicit binding physics.*

**Why-Question:** Why will automated wet-lab data generation and cycle speed create a stronger drug-discovery moat than model size alone over the next five years?

- **What happens:** Leading biopharma and AI-bio labs integrate fast perturbation and binding loops directly into calibrated virtual-cell and ensemble-folding pipelines.
- **Why it works:** Proprietary causal perturbation data and fast physical cycle times compound continuously across every model generation.
- **Why it breaks:** Feedback or delay limit: organizations stuck on slow multi-month wet-lab queues cannot generate enough causal feedback to beat physical uncertainty.
- **Disproof test:** Track clinical lead discovery rate and cost per verified binder over twenty-four months between dry-compute teams and fast closed-loop wet-lab teams.
- **Evidence:** [3-5 Year Outlook] Grounded in verified biopharma DMTA cycle economics, single-cell perturbation scaling, and explicit-solvent physics benchmarks.
- **Takeaway:** Pair every biological AI model with fast, causal, uncertainty-guided wet-lab cycles — physical biology always has the final vote.

<!-- Speaker Notes: Software proposes molecules, but fast causal wet-lab loops decide who discovers real medicine. -->
