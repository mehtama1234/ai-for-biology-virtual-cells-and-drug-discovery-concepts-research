# AI for Biology, Virtual Cells and Drug Discovery — Keynote Slide Deck

> **Review Gate:** `review_status: "draft_awaiting_meaning_review"` | `claims_allowed: false` | **Anchor:** Virtual Cells + Protein Co-Folding + Wet-Lab Active Learning

---

## Slide 01 · AI for Biology, Virtual Cells and Drug Discovery

*Predicting a Static Crystal Shape Is Easy Compared to Cause-and-Effect, Water Physics, and Living Cells*

---

## Slide 02 · Five Plain Steps Explain How Living Biology Limits AI Drug Discovery

*Virtual biology models succeed only when grounded in single-cell causality, real water physics, moving protein shapes, and fast physical lab tests.*

**Why-Question:** Why can an AI predict protein shapes accurately yet still fail to predict whether a drug will work inside a living human cell?

- **What happens:** Biological models pair cell-level measurements with fast physical lab tests that verify real binding and cause-and-effect directly.
- **Why it works:** Grounding computer predictions in real lab tests and binding physics stops models from chasing misleading patterns.
- **Why it breaks:** Models trained on narrow cell dishes or dry frozen crystals break when tested on unseen human tissues or moving targets.
- **Disproof test:** Ask a beginner to read these five steps and predict why chasing an uncalibrated computer score alone yields mostly dud molecules in water.
- **Evidence:** Real drug-discovery teams consistently find that static shape accuracy alone does not predict clinic success without cell causality and wet-lab testing.
- **Takeaway:** Use biological AI as an experiment planner paired with fast physical lab tests, never as a standalone oracle.

<!-- Speaker Notes: Contrast a frozen crystal with a living cell — every real win in AI biology closes the gap to physical experiment. -->

---

## Slide 03 · Single-Cell Reading and Diverse Human Data Expose Hidden Gene Switches

*Averaging gene activity across a whole tissue blurs out cell-specific disease switches, while narrow population data hides rare genetic variants.*

**Why-Question:** Why does averaging gene activity across a whole tissue sample hide the exact gene switches that cause disease?

- **What happens:** Gene-reading models condition predictions on individual cell types and train across genetically diverse human groups.
- **Why it works:** Separating cell types stops averaging blur, and balanced human groups supply real examples of rare genetic changes.
- **Why it breaks:** Missing cell types or narrow population samples leave real disease switches invisible to the model.
- **Disproof test:** Compare predicted gene activity in whole-tissue averages versus single cells, and test rare-variant accuracy on narrow versus diverse groups.
- **Evidence:** Single-cell gene atlases and multi-ancestry biobank studies confirm cell-level detail and cohort diversity drive real variant accuracy.
- **Takeaway:** Measure gene switches cell by cell and balance human diversity before trusting genetic risk predictions.

<!-- Speaker Notes: Whole-tissue averaging hides real switches, and narrow population samples miss rare variants — data coverage limits every model. -->

---

## Slide 04 · Looped Virtual Cells Trace Multi-Step Cell Signals With Compact Shared Weights

*Living cells pass signals across multi-step chemical chains; reusing shared layers across repeated loops tracks multi-step cascades without bloating model size.*

**Why-Question:** Why does a single quick pass through a model struggle to predict how a drug signal ripples across several steps inside a living cell?

- **What happens:** A virtual cell model passes cell state through shared layers across multiple repeated loops to trace multi-step chemical chains.
- **Why it works:** Repeated weight reuse mirrors multi-step cell signaling while keeping total model size compact.
- **Why it breaks:** Fixed loop counts spend extra compute on simple one-step pathways unless loop depth stops early once signals settle.
- **Disproof test:** Compare model size and multi-step cell-signal accuracy between a single pass, deep unique stacks, and shared repeated loops.
- **Evidence:** Looped virtual-cell models demonstrate strong multi-step signaling accuracy at a fraction of the size of unique deep stacks.
- **Takeaway:** Use repeated shared-weight loops to model multi-step cell cascades without multiplying model memory.

<!-- Speaker Notes: Matching repeated model loops to real multi-step cell signaling lifts accuracy while keeping models lean. -->

---

## Slide 05 · Active Gene-Knockout Tests Separate True Disease Causes From Innocent Bystanders

*Passive patient snapshots show dozens of genes moving together under shared stress; knocking out one gene at a time isolates the true levers worth drugging.*

**Why-Question:** Why do drug targets picked from passive patient gene correlations fail so often when tested in real clinics?

- **What happens:** Large lab screens knock out or nudge one gene at a time to measure direct cause-and-effect instead of passive co-movement.
- **Why it works:** Active testing breaks shared upstream blur so true disease drivers stand out cleanly from harmless bystanders.
- **Why it breaks:** Passive observational snapshots hold zero cause-and-effect proof and cannot tell a driver from a downstream passenger.
- **Disproof test:** Rank candidate disease drivers using passive co-movement versus active knockout screens and score precision against confirmed causes.
- **Evidence:** Large-scale gene-knockout atlases proved active intervention is essential to separate true drug targets from correlated bystanders.
- **Takeaway:** Build drug-target models on active cause-and-effect lab screens rather than passive snapshots alone.

<!-- Speaker Notes: Co-movement only tells you what changed together; active knockouts tell you what to drug. -->

---

## Slide 06 · Trapped Water Molecules Decide How Tightly a Drug Binds Its Protein Pocket

*Dry co-folding models locate protein binding pockets accurately, yet ignoring individual trapped water molecules causes major errors when ranking drug binding strength.*

**Why-Question:** Why can a co-folding model place a small drug in the exact right protein pocket and still misjudge how tightly it sticks?

- **What happens:** Co-folding locates the binding pocket shape, and explicit water physics scores water bridges and displacement energy.
- **Why it works:** Accounting for real water bridges fixes the largest missing physical force in dry structure predictions.
- **Why it breaks:** Ignoring real water physics breaks binding energy math and scrambles the rank order of similar drug candidates.
- **Disproof test:** Compare binding-strength rank accuracy on water-bridged drug targets using dry co-folding versus explicit water physics.
- **Evidence:** Medicinal chemistry free-energy studies confirm trapped water bridges frequently decide whether a lead drug sticks tightly or washes away.
- **Takeaway:** Use co-folding for fast pocket shapes, but model explicit trapped waters before ranking drug binding strength.

<!-- Speaker Notes: In real biology, water is never empty background — trapped water bridges often decide whether a drug works. -->

---

## Slide 07 · Moving Shape Ensembles Reveal Hidden Drug Pockets That Frozen Crystals Miss

*Proteins breathe and flex nonstop at body temperature; sampling groups of realistic moving shapes exposes hidden drug pockets invisible in frozen crystal snapshots.*

**Why-Question:** Why do many important disease proteins look completely smooth and undruggable in frozen crystal pictures?

- **What happens:** Temperature-aware models generate groups of realistic moving protein shapes instead of one frozen resting picture.
- **Why it works:** Sampling warm moving shapes reveals temporary hidden pockets at a small fraction of classical physics simulation cost.
- **Why it breaks:** Any single-pose predictor hides temporary pockets that never show up in frozen ground-state crystals.
- **Disproof test:** Test static single-pose folding versus moving shape ensembles on known hidden-pocket proteins and compare pockets found and compute time.
- **Evidence:** Moving shape-ensemble models demonstrate hidden-pocket discovery orders of magnitude faster than brute-force atom simulations.
- **Takeaway:** Sample moving warm protein shapes whenever targeting flexible or historically undruggable proteins.

<!-- Speaker Notes: Proteins move — frozen snapshots miss the very pockets drugs need to grip. -->

---

## Slide 08 · Calibrating Designed Binders on Real Lab Assays Stops Proxy Failures in Water

*Chasing raw computer shape scores alone rewards sticky or misfolded proteins that fail in water; tuning design filters against real lab binding tests cuts cost per real hit.*

**Why-Question:** Why do most computer-designed protein binders fail when biologists actually make and test them in water?

- **What happens:** Protein designers re-weight and filter candidates using real wet-lab binding results instead of raw computer confidence scores.
- **Why it works:** Real lab calibration removes blind spots like clumping and misfolding that pure computer scores miss.
- **Why it breaks:** Chasing uncalibrated computer scores rewards designs that flatter the scorer instead of actually sticking in water.
- **Disproof test:** Make and test candidates from an uncalibrated score-only filter versus a lab-calibrated filter and compare real binding hits and cost.
- **Evidence:** Open protein-binder lab contests prove lab-calibrated filters dramatically beat raw computer confidence scores on real water binding.
- **Takeaway:** Calibrate computer protein scores nonstop against real lab binding tests so every lab dollar buys real hits.

<!-- Speaker Notes: Real lab calibration is what turns computer protein demos into working medicine. -->

---

## Slide 09 · Self-Supervised 3D Cell Scans Map Working Proteins Inside Intact Frozen Cells

*Freezing intact cells requires tiny electron doses that yield very noisy 3D scans; self-supervised 3D vision spots real cell machines far better than rigid templates.*

**Why-Question:** Why is seeing proteins directly inside intact frozen cells so much harder than imaging purified proteins in a test tube?

- **What happens:** Self-supervised 3D vision models learn recurring protein shapes straight from raw grainy cell scans without hand-built templates.
- **Why it works:** Learning directly from 3D volume patterns separates real molecular shapes from faint-dose grain far better than rigid matching.
- **Why it breaks:** Hard radiation damage ceilings cap raw scan clarity, making rare tiny complexes hard to spot without better detectors.
- **Disproof test:** Compare particle detection accuracy and labeling speed across grainy cell scans for rigid template matching versus self-supervised 3D models.
- **Evidence:** Self-supervised 3D cell-scan models detect crowded native proteins inside intact frozen cells far faster and more accurately than manual templates.
- **Takeaway:** Use self-supervised 3D cell scanning to map proteins inside real crowded cells rather than relying solely on purified crystals.

<!-- Speaker Notes: We are finally moving from isolated test-tube proteins to watching molecular machines work inside intact crowded cells. -->

---

## Slide 10 · Splitting Lab Rounds Between Top Picks and Learning Probes Breaks Discovery Stalls

*Testing only the model's top-predicted molecules every round traps drug search in local plateaus; spending part of every fast round to shrink uncertainty uncovers real leads.*

**Why-Question:** Why does testing only the model's top-predicted drug molecules every round cause discovery campaigns to stall before reaching clinic strength?

- **What happens:** Each lab round spends most tests on top drug picks and a planned share on uncertain molecules that sharpen the model.
- **Why it works:** Active uncertainty testing widens where the model is accurate while faster lab cycles multiply those gains every year.
- **Why it breaks:** Slow multi-month lab queues and pure top-picking lock drug search inside local dead ends.
- **Disproof test:** Run multi-round active search comparing pure top-picking versus two-part uncertainty testing and count strong leads found per year.
- **Evidence:** Active-learning chemistry campaigns and automated lab foundries confirm uncertainty probing plus fast cycle times beat pure top-picking.
- **Takeaway:** Save a steady share of every lab round to shrink model uncertainty, and speed up lab turnaround first because cycle rate multiplies everything.

<!-- Speaker Notes: Pure top-picking stalls locally — spending part of every fast lab round to learn breaks through to real drug leads. -->

---

## Slide 11 · Fast Wet-Lab Cause-and-Effect Loops Will Separate Real Drugs From Computer Demos Through 2031

*[3-5 Year Outlook] Between 2027 and 2031, real drug winners will combine fast automated wet labs, active cause-and-effect cell data, and real water binding physics.*

**Why-Question:** Why will fast automated lab data and cycle speed build a stronger drug-discovery edge than bigger models alone over the next five years?

- **What happens:** Leading drug and biology teams wire fast knockout and binding lab loops directly into calibrated cell and moving-shape models.
- **Why it works:** Private cause-and-effect lab data and fast physical cycle times grow stronger across every future model release.
- **Why it breaks:** Teams stuck on slow multi-month lab queues cannot gather enough real causal feedback to beat biological uncertainty.
- **Disproof test:** Compare real lead discovery rates and cost per verified binder over two years between computer-only teams and fast closed-loop lab teams.
- **Evidence:** [3-5 Year Outlook] Grounded in real lab cycle math, single-cell knockout scaling, and explicit water-binding studies.
- **Takeaway:** Pair every biological AI model with fast, causal, uncertainty-guided lab cycles — living biology always has the final vote.

<!-- Speaker Notes: Software suggests molecules, but fast causal wet-lab loops decide who discovers real medicine. -->
