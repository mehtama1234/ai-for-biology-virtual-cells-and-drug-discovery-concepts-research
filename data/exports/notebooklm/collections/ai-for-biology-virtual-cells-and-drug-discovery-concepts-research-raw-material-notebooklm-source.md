# ai-for-biology-virtual-cells-and-drug-discovery-concepts-research — Collection: raw-material

> Auto-compiled by Signal-Desk Backfill Engine (`2026-12-28`) | Files: 103

## Source: `raw-material/auto-ingested/https-arcinstitute-org.txt`

SOURCE_URL: https://arcinstitute.org/

Arc Institute A full-stack institute for AI and biology research. Headquartered in Palo Alto, California, Arc Institute is a nonprofit research organization founded on the belief that many important scientific programs can be enabled by new organizational models. Arc’s mission is to accelerate scientific progress, understand the root causes of complex diseases, and narrow the gap between discoveries and impact on patients. Arc operates in partnership with Stanford University, UCSF, and UC Berkeley. Arc provides scientists with multi-year funding to work on their most important ideas and invests in the rapid development of experimental and computational technological tools. As individuals, Arc researchers collaborate across diverse disciplines to advance our understanding—and eventual treatment—of complex diseases, including cancer, neurodegeneration, and immune dysfunction. Featured Research See all research 08.2026 Cell Computational 08.2026 Cell Computational Predicting cellular responses to perturbation across diverse contexts with STATE While machine learning models offer potential for predicting transcriptomic effects of perturbation, they currently struggle to generalize across cellular contexts. Here, we introduce State, a machine learning model that predicts perturbation effects while accounting for cellular heterogeneity within and across experiments. Read 08.2026 Nature Hsu Lab Konermann Lab 08.2026 Nature Hsu Lab Konermann Lab Structural mechanism governing the directionality of bridge recombination Bridge recombinases from the IS110 family of transposons, such as IS621, associate with a bridge RNA (bRNA) to mediate programmable recombination. Here we show that bRNA is weakly expressed from IS621 loci in the E. coli genome and that the IS621 recombinase–bRNA complex mediates excision less efficiently than insertion. Read 08.2026 Science Hie Lab 08.2026 Science Hie Lab Generative design of bacteriophages with genome language models Many important biological functions arise not from single genes but from complex interactions encoded by entire genomes. We report the first generative design of complete bacteriophage genomes using genome language models. We generated viable bacteriophages with target host tropism, using the phage ΦX174 as our design template. Read 03.2026 Nature Thaiss Lab Levy Lab 03.2026 Nature Thaiss Lab Levy Lab Intestinal interoceptive dysfunction drives age-associated cognitive decline Here, by charting a high-resolution map of microbiome ageing and its functional consequences throughout the lifespan of mice, we identify a mechanism by which inhibition of gut–brain signalling during ageing results in impaired neuronal activation in the hippocampus and loss of memory encoding. Read 03.2026 Nature Hsu Lab Hie Lab Goodarzi Lab Computational 03.2026 Nature Hsu Lab Hie Lab Goodarzi Lab Computational Genome modelling and design across all domains of life with Evo 2 AI models that learn information from genomic sequences have advanced prediction and design capabilities. Here we introduce Evo 2, a biological foundation model trained on 9 trillion DNA base pairs from a highly curated genomic atlas spanning all domains of life to have a 1 million token context window with single-nucleotide resolution. Read 02.2026 Cell Jain Lab 02.2026 Cell Jain Lab Vitamin B2 and B3 nutrigenomics reveals a therapy for NAXD disease Vitamins are essential metabolites that must be obtained from external sources. In modern times, they have become widely available, leading to their ad hoc consumption. We developed a nutritional genomics framework to systematically identify monogenic diseases responsive to micronutrient modulation. Read Arc&#x27;s Model More About Our Model Join Arc Institute Help us advance our mission to understand and treat complex human diseases. Explore a career See our current programs Sign up to receive Arc Institute updates Get Arc research delivered to your inbox: Sign Up

## Source: `raw-material/frontier-sources/alphagenome-2-cell-type-regulation-and-ancestry-gap-2026.md`

---
source_id: "frontier:alphagenome-2-cell-type-regulation-and-ancestry-gap-2026"
title: "AlphaGenome 2: Condition-Specific Single-Cell Regulatory Genomics and Population Ancestry Gaps (Nov 2026)"
authors: ["Google DeepMind", "Pavol Drotar", "Elliot Hershberg", "Gerardo Jimenez-Sanchez"]
year: 2026
primary_sources:
  - "raw-material/uploaded/linkedin/2026-11-11-pavol-drot-r-721873739777.md"
  - "raw-material/uploaded/linkedin/2026-11-11-elliot-hershberg-298474119169.md"
  - "raw-material/uploaded/linkedin/2026-11-13-gerardo-jimenez-sanchez-md-p-812780417024.md"
  - "raw-material/uploaded/linkedin/2026-11-15-google-deepmind-625914146816.md"
  - "https://deepmind.google/blog/alphagenome-2-deciphering-how-cells-read-dna-to-better-understand-disease"
inspection_scope: "complete_source_read"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# AlphaGenome 2: Single-Cell Regulatory Genomics and Ancestry Gaps (Nov 2026)

## 1. Shift from Bulk DNA to Condition-Specific Regulation (`[Published Paper / Practitioner Post]`)
- AlphaGenome 1 accepted 1-megabase (1 Mb) DNA sequence trained on bulk tissue tracks.
- **AlphaGenome 2 (Nov 11, 2026)** accepts explicit condition inputs—tissue, cell line, cell type, cell state, and species—predicting how one single-base DNA mutation changes gene activity in one cell type while leaving others untouched across 100M+ single-cell profiles.

## 2. Population Sample-Support Gap
- Gerardo Jimenez-Sanchez (Nov 13, 2026) highlighted a critical sample-support limit: training cohorts still under-represent non-European populations (such as Latin American genomes), risking miscalibrated rare-variant clinical predictions until diverse reference cohorts are added.

## Source: `raw-material/frontier-sources/bindcraft2-vhh-wetlab-benchmark-and-disordered-targets-2026.md`

---
source_id: "frontier:bindcraft2-vhh-wetlab-benchmark-and-disordered-targets-2026"
title: "BindCraft2 Wet-Lab VHH Nanobody Benchmark, PartialCraft, and Disordered Targets (Dec 2026)"
authors: ["Deniz Kavi", "Samuel Sledzieski", "Bowen Jing", "Joshua Hardy", "Magnus Kjaergaard"]
year: 2026
primary_sources:
  - "raw-material/uploaded/linkedin/2026-12-14-deniz-kavi-656096722945.md"
  - "raw-material/uploaded/linkedin/2026-12-10-joshua-hardy-758347767809.md"
  - "raw-material/uploaded/linkedin/2026-12-09-magnus-kj-rgaard-866976292866.md"
  - "https://divergencelabs.com/publications/vhh-benchmark.pdf"
  - "https://github.com/HardyLaboratory/PartialCraft"
inspection_scope: "complete_source_read"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# De Novo Protein Binder Design: Wet-Lab Benchmarks and Disordered Targets (Dec 2026)

## 1. Wet-Lab Ground Truth Over In-Silico Scores (`[Published Paper / Practitioner Post]`)
- **Divergence Labs & Benchling VHH Benchmark (Dec 14, 2026):** Experimentally tested **7 open de novo nanobody (VHH) design tools** in real wet-lab binding assays; **BindCraft2** topped the wet-lab leaderboard (and Tamarind Bio accelerated it **2x**).
- **Disordered regions & partial scaffolding (Dec 9–10, 2026):** Magnus Kjaergaard (`bioRxiv 2026.12.07.772011`) audited which intrinsically disordered regions can actually be bound de novo, while PartialCraft (`HardyLaboratory/PartialCraft`) targets constrained partial scaffolds.

## Source: `raw-material/frontier-sources/causal-perturbation-data-worlds-and-scconcept-2026.md`

---
source_id: "frontier:causal-perturbation-data-worlds-and-scconcept-2026"
title: "Genome-Scale Causal Perturbation Data Worlds (Arc Institute) and scConcept (Nov-Dec 2026)"
authors: ["Hani Goodarzi (Arc Institute)", "Fabian Theis (Helmholtz Munich)"]
year: 2026
primary_sources:
  - "raw-material/uploaded/linkedin/2026-12-04-arc-institute-760814575616.md"
  - "raw-material/uploaded/linkedin/2026-11-23-fabian-theis-997437579264.md"
  - "raw-material/uploaded/linkedin/2026-11-25-fabian-theis-444610592768.md"
  - "https://www.nature.com/articles/s41592-026-03356-8"
  - "https://huggingface.co/theislab/scConcept"
inspection_scope: "complete_source_read"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Causal Perturbation Data Worlds and Interpretable Single-Cell Models (2026)

## 1. Moving from Passive Atlases to Causal Control (`[Published Paper / Practitioner Post]`)
- **Nature Methods 2026 Methods of the Year (Arc Institute / Hani Goodarzi, Dec 4, 2026):** Observational single-cell atlases capture correlation, not causal intervention; genome-scale perturbation data worlds are required to predict unseen gene-knockout and drug responses.
- **scConcept (Fabian Theis Lab, Nov 23, 2026):** Interpretable single-cell foundation model aligning latent features with biological concepts for predicting and controlling cell transitions.

## Source: `raw-material/frontier-sources/cofolding-active-sites-and-explicit-waters-2026.md`

---
source_id: "frontier:cofolding-active-sites-and-explicit-waters-2026"
title: "Co-Folding Reality Check: Explicit Structural Waters and Enzyme Active-Site Geometry (Nov 2026)"
authors: ["Woody Sherman", "Ariane Nunes Alves", "Daniil Lepikhov"]
year: 2026
primary_sources:
  - "raw-material/uploaded/linkedin/2026-11-24-woody-sherman-824615104512.md"
  - "raw-material/uploaded/linkedin/2026-11-17-ariane-nunes-alves-093599186945.md"
  - "https://omsf.substack.com/p/bringing-water-into-biomolecular"
  - "https://pubs.acs.org/jcisd8/article/doi/10.1021/acs.jcim.6c03068/5471438/Co-Folding-Models-Localize-Enzyme-Active-Sites-but"
inspection_scope: "complete_source_read"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Co-Folding Reality Check: Explicit Waters and Enzyme Active Sites (Nov 2026)

## 1. Where AlphaFold 3 and Boltz-2 Succeed vs. Break (`[Published Paper / Practitioner Post]`)
- **Active-site audit (JCIM Nov 17, 2026, Ariane Nunes Alves & Daniil Lepikhov):** Co-folding models (AlphaFold 3, Boltz-2) accurately localize enzyme active pockets, yet miss fine catalytic side-chain geometry needed for reaction mechanism and tight affinity ranking.
- **Explicit water omission (Woody Sherman / OpenFold, Nov 24, 2026):** Water molecules mediate key hydrogen bonds inside binding pockets; models trained without explicit waters systematically mispredict water-bridged ligand affinity.

## Source: `raw-material/frontier-sources/cryodino-3d-cellular-tomography-2026.md`

---
source_id: "frontier:cryodino-3d-cellular-tomography-2026"
title: "CryoDINO: Self-Supervised 3D Foundation Model for Cryo-Electron Tomography (Nov 2026)"
authors: ["Bo Wang et al."]
year: 2026
primary_sources:
  - "raw-material/uploaded/linkedin/2026-11-30-bo-wang-616515792896.md"
  - "http://arxiv.org/abs/2611.35228"
  - "https://cryodino.github.io"
inspection_scope: "complete_source_read"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# CryoDINO: 3D Foundation Models for Cellular Cryo-Electron Tomography (Nov 2026)

## 1. Seeing Native Molecules Inside Whole Cells (`[Published Paper / Practitioner Post]`)
- Cryo-electron tomography (cryo-ET) images intact cells in 3D, but extreme imaging noise and missing-wedge artifacts make manual membrane tracing and particle picking painfully slow.
- **CryoDINO (`arXiv:2611.35228`, Nov 30, 2026):** Self-supervised 3D vision foundation model trained on unlabeled 3D tomograms to segment membranes and localize native molecular complexes in situ.

## Source: `raw-material/frontier-sources/dual-decision-wetlab-loops-and-biopharma-economics-2026.md`

---
source_id: "frontier:dual-decision-wetlab-loops-and-biopharma-economics-2026"
title: "Dual-Decision Wet-Lab Active Learning and $27B 2026 AI Biopharma Economics (Nov-Dec 2026)"
authors: ["Ray (Rui) Chen", "Oliver Sprague Kelly", "Chai Discovery"]
year: 2026
primary_sources:
  - "raw-material/uploaded/linkedin/2026-11-11-ray-rui-chen-608128823296.md"
  - "raw-material/uploaded/linkedin/2026-12-17-oliver-sprague-kelly-993650606081.md"
  - "raw-material/uploaded/linkedin/2026-12-08-chai-discovery-449847623680.md"
inspection_scope: "complete_source_read"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Dual-Decision Wet-Lab Loops and 2026 Biopharma Deal Economics (2026)

## 1. Pipeline Decision vs. Model Decision (`[Practitioner Post]`)
- Ray Chen (Nov 11, 2026) formalized the core closed-loop tension: every wet-lab experiment serves two competing decisions—(1) a **pipeline decision** (exploit top predicted molecules to advance a drug candidate) and (2) a **model decision** (explore uncertain regions to shrink model error for the next round).
- **Commercial scale (Dec 2026):** The 15 largest 2026 biopharma × AI partnerships reached roughly **$27 billion** in potential deal value (with over **$470M** in identifiable upfront cash across 10 deals, including Chai Discovery + Gilead on Dec 8, 2026), shifting value toward teams with tight wet-lab feedback velocity.

## Source: `raw-material/frontier-sources/gibbs-conformational-ensembles-2026.md`

---
source_id: "frontier:gibbs-conformational-ensembles-2026"
title: "Gibbs: Temperature-Aware All-Atom Protein Conformational Ensembles Within MD Error (Dec 2026)"
authors: ["Tristan Bepler (OpenProtein.AI)"]
year: 2026
primary_sources:
  - "raw-material/uploaded/linkedin/2026-12-01-tristan-bepler-508984823808.md"
  - "https://www.openprotein.ai/papers/gibbs-preprint.pdf"
inspection_scope: "complete_source_read"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Gibbs: Temperature-Aware Conformational Ensembles (Dec 2026)

## 1. Beyond Single Static Crystal Structures (`[Published Paper / Practitioner Post]`)
- Real proteins fluctuate across conformational states governed by temperature; cryptic drug pockets open only in transient conformations absent from static crystal structures.
- **Gibbs (OpenProtein.AI, Dec 1, 2026):** All-atom, temperature-aware conformational ensemble predictor that generalizes to multimers and matches Molecular Dynamics (MD) replicate accuracy at orders-of-magnitude lower compute cost.

## Source: `raw-material/frontier-sources/looped-virtual-cells-and-aido-cell-2026.md`

---
source_id: "frontier:looped-virtual-cells-and-aido-cell-2026"
title: "Looped Virtual Cells (Xaira) and AIDO.Cell Modality Encoders (Nature Methods Dec 2026)"
authors: ["Bo Wang (Xaira)", "Eric Xing", "Nature Methods"]
year: 2026
primary_sources:
  - "raw-material/uploaded/linkedin/2026-12-17-bo-wang-387040829440.md"
  - "raw-material/uploaded/linkedin/2026-12-16-eric-xing-145147109376.md"
  - "https://www.xaira.com/news/looped-virtual-cell"
  - "https://www.nature.com/articles/s41592-026-03410-5"
inspection_scope: "complete_source_read"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Looped Virtual Cells and AIDO.Cell Modality Encoders (Dec 2026)

## 1. Iterative Computation for Cellular State (`[Published Paper / Practitioner Post]`)
- **Looped Virtual Cell (Xaira / Bo Wang, Dec 17, 2026):** Applies looped transformer weight reuse to virtual cell modeling so the network runs iterative multi-step signaling refinement without multiplying parameter count.
- **AIDO.Cell (Eric Xing, Nature Methods Dec 16, 2026):** Builds modality-specific protein and cellular-state encoders so virtual cells fuse sequence, expression, and structural signals cleanly.

## Source: `raw-material/uploaded/linkedin/2025-06-06-recursion-728001753089.md`

---
source_kind: "linkedin_post"
activity_urn: "urn:li:activity:7336751728001753089"
post_url: "https://www.linkedin.com/posts/recursion-pharmaceuticals_today-were-announcing-an-important-step-activity-7336751728001753089-jVIX"
date_published: "2025-06-06T13:52:02.183Z"
author_name: "Recursion"
author_url: "https://www.linkedin.com/company/recursion-pharmaceuticals"
series_day: null
source_query: "Boltz-2 AlphaFold 3 co-folding"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Today, we’re announcing an important step forward in modeling binding affinity alongside Massachusetts Institu...

- **Author:** Recursion (https://www.linkedin.com/company/recursion-pharmaceuticals)
- **Published:** 2025-06-06T13:52:02.183Z
- **Post URL:** https://www.linkedin.com/posts/recursion-pharmaceuticals_today-were-announcing-an-important-step-activity-7336751728001753089-jVIX

## Post Body

Today, we’re announcing an important step forward in modeling binding affinity alongside Massachusetts Institute of Technology and a research team led by Regina Barzilay.

Boltz-2 is the first open-source co-folding model to combine protein structure and binding affinity predictions – measuring how strongly a small molecule drug will bind to a target protein.

🔹 Highlights:

▪️ Boltz-2 goes beyond AlphaFold 3 and Boltz-1 by jointly modeling complex structures and binding affinities

▪️ It’s the first deep learning model to approach the accuracy of physics-based free-energy perturbation (FEP) methods, while running 1000x faster

▪️ It’s particularly useful in hit discovery and hit-to-lead, computationally predicting binding affinities directly from molecular structure and enabling teams to rapidly prioritize which molecules to synthesize and test

Boltz-2 code, model weights, and processing pipelines will be released under an open source MIT license, making this advance accessible to every scientist. 👇

## Captured Comments

- **Commenter:** This is massive. Open-sourcing a model that rivals FEP and runs 1000x faster isn’t just generous - it’s catalytic. Boltz-2 will accelerate discovery across the board.
- **Commenter:** Impressive work
- **Commenter:** Congrats! 🎉
- **Commenter:** Awesome!
- **Commenter:** Congratulations Gabriele Corso! This is strong work
- **Commenter:** 🚀 Exciting update

## Source: `raw-material/uploaded/linkedin/2025-06-25-google-deepmind-148545409025.md`

---
source_kind: "linkedin_post"
activity_urn: "urn:li:activity:7343643148545409025"
post_url: "https://www.linkedin.com/posts/googledeepmind_introducing-alphagenome-an-ai-model-to-help-activity-7343643148545409025-Za44"
date_published: "2025-06-25T14:16:04.878Z"
author_name: "Google DeepMind"
author_url: "https://uk.linkedin.com/company/googledeepmind"
series_day: null
source_query: "AlphaGenome genomics DNA"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Introducing AlphaGenome: an AI model to help scientists better understand our DNA – the instruction manual for...

- **Author:** Google DeepMind (https://uk.linkedin.com/company/googledeepmind)
- **Published:** 2025-06-25T14:16:04.878Z
- **Post URL:** https://www.linkedin.com/posts/googledeepmind_introducing-alphagenome-an-ai-model-to-help-activity-7343643148545409025-Za44

## Post Body

Introducing AlphaGenome: an AI model to help scientists better understand our DNA – the instruction manual for life 🧬

Researchers can now quickly predict what impact genetic changes could have - helping to generate new hypotheses and drive biological discoveries.

AlphaGenome is now available in preview via our API. Find out more ↓

https://goo.gle/4lnk6RJ

## Extracted Links

- `[web]` https://goo.gle/4lnk6RJ

## Captured Comments

- **Commenter:** I wonder : the gnome is just the data right? The ROM of our body. However the way cell are build is dependent of cell physics, geometry of organelles and chemistry. How far can an understanding of gtca get us? In what way are you also incorporating cell functions apart from genetics to make this human body model?
- **Commenter:** Dr. Djinaud Prophète, things get more interesting every day.
- **Commenter:** The true frontier for MedGemma isn't just diagnostic accuracy, but the informational and psychological state it creates in the patient.

A diagnosis without context is a data point that can create fear. A diagnosis delivered with clarity is the first step to healing.

An AI with a true 'informational bedside manner'—one that understands it's not just treating an image, but a person's entire reality—is the next real leap in AGI.
- **Commenter:** Congrats on this great work Žiga Avsec and team!
- **Commenter:** Google does not have a break pad in thier release car.🫡
- **Commenter:** Impressive achievement! AlphaGenome seems like a game-changer for genetic research. 🧬🎉 Exciting times ahead for scientific discoveries! #Innovation #AI #Biotechnology
 Please follow us at Nurona on LinkedIn
- **Commenter:** 🌟Witness the future of genetics with AlphaGenome! This AI marvel empowers scientists to unlock DNA's secrets faster than ever before. 🚀 Ready to revolutionize your research? Dive into its power at: https://goo.gle/4lnk6RJ #AIInnovation #Genetics
 Please follow us at Nurona on LinkedIn
- **Commenter:** C’est fascinant de voir une IA comme AlphaGenome décrypter le génome avec une telle précision. Mais au-delà de la prouesse technique, je me pose des questions plus larges :
 – Qui décidera de l’usage de ces prédictions sur notre ADN ?
 – Si l’IA identifie un “risque génétique”, comment éviter les dérives : surmédicalisation, exclusion, ou pression à la prévention anticipée ?
 – Et comment garantir que ce type d’outil reste au service de tous, sans creuser encore plus les inégalités d’accès aux soins ou à l'information génétique ?
- **Commenter:** das vundermodel
- **Commenter:** Congrats! 🎉

## Source: `raw-material/uploaded/linkedin/2025-06-26-patrick-hsu-376590651394.md`

---
source_kind: "linkedin_post"
activity_urn: "urn:li:activity:7344095376590651394"
post_url: "https://www.linkedin.com/posts/pdhsu_today-arc-institute-is-launching-the-first-activity-7344095376590651394-mZl9"
date_published: "2025-06-26T20:13:04.444Z"
author_name: "Patrick Hsu"
author_url: "https://www.linkedin.com/in/pdhsu"
series_day: null
source_query: "virtual cell single-cell foundation model"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Today, Arc Institute is launching the first Virtual Cell Challenge - a recurring, open, community-driven chall...

- **Author:** Patrick Hsu (https://www.linkedin.com/in/pdhsu)
- **Published:** 2025-06-26T20:13:04.444Z
- **Post URL:** https://www.linkedin.com/posts/pdhsu_today-arc-institute-is-launching-the-first-activity-7344095376590651394-mZl9

## Post Body

Today, Arc Institute is launching the first Virtual Cell Challenge - a recurring, open, community-driven challenge to benchmark cellular foundation models. Entrants will create AI models that will predict effects of single gene perturbations in cells. The 2025 competition has prizes up to $100,000, sponsored by NVIDIA, 10x Genomics, and Ultima Genomics. I hope your team enters!

See our announcement in Cell here: https://lnkd.in/git9pjPs!
And the Virtual Cell Challenge website: https://lnkd.in/gmCJ8CV7

For the inaugural challenge, Arc has generated a new single-cell transcriptomics dataset of 300,000 H1 human embryonic stem cells with 300 genetic perturbations, which will be deployed throughout the competition in segments for fine-tuning, validation, and testing.

The challenge will specifically evaluate how well models can predict changes in gene activity when individual genes are silenced. Competitors' interim performance will be shared on a live leaderboard, before the final assessment and announcement of the winners in December.

Arc plans to repeat the Virtual Cell Challenge each year with new single-cell datasets comprising different cell types, and with stiffer challenges requiring entrants’ models to predict the effects of more complicated changes.

## Extracted Links

- `[web]` https://www.cell.com/cell/fulltext/S0092-8674(25)00675-0 *(from https://lnkd.in/git9pjPs)*
- `[web]` https://virtualcellchallenge.org/ *(from https://lnkd.in/gmCJ8CV7)*

## Source: `raw-material/uploaded/linkedin/2025-08-10-virginia-savova-ph-d-175551639552.md`

---
source_kind: "linkedin_post"
activity_urn: "urn:li:activity:7360314175551639552"
post_url: "https://www.linkedin.com/posts/vsavova_deep-learning-based-gene-perturbation-effect-activity-7360314175551639552-mjBK"
date_published: "2025-08-10T14:20:47.450Z"
author_name: "Virginia Savova, Ph. D."
author_url: "https://www.linkedin.com/in/vsavova"
series_day: null
source_query: "virtual cell single-cell foundation model"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# I spent some time mulling over this paper and discussing it with my friend ChatGPT. Here is what we came up wi...

- **Author:** Virginia Savova, Ph. D. (https://www.linkedin.com/in/vsavova)
- **Published:** 2025-08-10T14:20:47.450Z
- **Post URL:** https://www.linkedin.com/posts/vsavova_deep-learning-based-gene-perturbation-effect-activity-7360314175551639552-mjBK

## Post Body

I spent some time mulling over this paper and discussing it with my friend ChatGPT. Here is what we came up with together. I am curious what you all think!

Why did simple linear models outperform cutting-edge deep learning in predicting gene perturbation effects?
In a recent benchmark published by Ahlmann-Eltze, Huber, and Anders in Nature Methods(2025), deep-learning foundation models were put to the test against classic linear baselines for forecasting single-cell transcriptomic responses to genetic perturbations¹. Surprisingly, the simple additive approach outperformed more complex models.
Reflecting on these findings, it seems several factors may explain the results:
The datasets were based on cancer cell lines, which are genetically homogeneous and cultured under uniform, simplified laboratory conditions. This reduces the biological complexity and variability usually present in tissues.
Most genes targeted for perturbation, and their combinations, produced effects that were largely independent or additive. Very few gene pairs elicited true synergistic or buffering interactions in the transcriptome.
Without complex physiological cues or diverse microenvironments, cellular responses are more likely to be predictable and linearly additive.
Taken together, this suggests that the superior performance of simple models may be driven as much by the design of the experiments—the types of cells, genes selected, and conditions tested—as by the underlying limitations of the machine learning architectures.
As we look to challenge and advance predictive modeling in biology, future studies could benefit from more heterogeneous systems, multi-cellular contexts, and targeted perturbations designed to elicit truly non-additive effects.
Reference: ¹ Ahlmann-Eltze, C., Huber, W., & Anders, S. (2025). Deep-learning-based gene perturbation effect prediction does not yet outperform simple linear baselines. Nature Methods, 22, 1657–1661. https://lnkd.in/eTtTJsXH

## Extracted Links

- `[web]` https://doi.org/10.1038/s41592-025-02772-6 *(from https://lnkd.in/eTtTJsXH)*

## Captured Comments

- **Commenter:** We think these problems will be solved w/ well-curated, massive, multi-scale, multimodal data; powering a universal foundational layer. Grounded w/ the complexity & interdependencies of real biology. It’s complex to plan & expensive.

IMO-With respect to built-for-purpose, “limited-scope” FMs:
1. Most models lack depth, scope and complexity to answer the big Qs
2. Patch-working multiple piecemeal models doesn’t work well
3. Have varied quality (some awesome, some garbage in-garbage out)
4. Limited scopes

W/ drug perturbations (not CRISPR)
1. Cell lines are clonal and lack heterogeneity & cellular co-dependencies. Screens lack the complexity of the 4th dimension-enough time to see the response, and the mechanisms that arise after a cell has turned on that survival machinery, most short endpoints don’t get at that.
2. Heterogeneous, 3D models with “ideal” culture conditions & a model peripheral immune system are rare
3. Histoculture is better, but expensive, tissue isn’t easy to get, rarely enough to do high # conditions, perturbations can be confounded with stress coming from so many directions. Can’t pick patients you want.
4. In-human sT & sC may be best, but expensive to produce, and limited to on-market, or on-trial therapies
- **Commenter:** Maybe the question is not why those AI models underperform here but why linear models perform so well! The reason could simply have to do in the mathematics of high-dimensional spaces
(regardless of cell type, experimental set

## Source: `raw-material/uploaded/linkedin/2025-10-27-regina-barzilay-955174612992.md`

---
source_kind: "linkedin_post"
activity_urn: "urn:li:activity:7388555955174612992"
post_url: "https://www.linkedin.com/posts/reginabarzilay_yesterday-we-officially-released-boltzgen-activity-7388555955174612992-bTdp"
date_published: "2025-10-27T12:43:32.410Z"
author_name: "Regina Barzilay"
author_url: "https://www.linkedin.com/in/reginabarzilay"
series_day: null
source_query: "de novo protein design binder"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Yesterday, we officially released BoltzGen, our universal binder generator. Based on my experience with past r...

- **Author:** Regina Barzilay (https://www.linkedin.com/in/reginabarzilay)
- **Published:** 2025-10-27T12:43:32.410Z
- **Post URL:** https://www.linkedin.com/posts/reginabarzilay_yesterday-we-officially-released-boltzgen-activity-7388555955174612992-bTdp

## Post Body

Yesterday, we officially released BoltzGen, our universal binder generator. Based on my experience with past releases, the first questions I receive from my pharma pals is about evaluation -- does the model really work? In other words, is it worth their time and resources to try it experimentally? The answer is sort of clear if one can evaluate the model retrospectively using existing data resources (e.g., PDB for Boltz). The matters become more complicated for models generating de-novo designs. Though we do not lack metrics for in-silico evaluation, we all know that they are not adequate proxies for experimental evaluation. It also doesn't help when evaluation focuses on targets with closely related known binders. It only inspires our favorite anti-AI skeptics to write another post about failure of ML models in drug design.

Hannes and the team decided to change the evaluation paradigm. He connected with a large network of labs that independently validated produced designs. Our collaborators covered many areas of biology ranging from antibiotics to cancer therapeutics, and of course GLP3 inhibitors. These researchers identified cases where they needed a binder as part of their own discovery program. The team sent them BoltzGendesigns which they tested in their labs. As you can see in the paper, in some cases, BoltzGen excelled.. At the same time, we also see targets where generated binders were weak. Including all of these cases in the paper, without cherry picking, we can see the real performance of this model. So if somebody asks me if BotlzGen works, I know that ​they didn't read the paper :) More seriously, I hope that Bo​ltz paper will establish a new standard for evaluating de-novo designs.

I want to say a big thank you to all our experimental collaborators. Without their contributions and insights, this paper will not exist. For most of them, it was the first experimentation with AI technology. Some of these researchers were personal friends, but we didn't know many others prior to this collaboration — they just took a chance with us. Hannes Stärk has an unbelievable power of persuasion. But in this case, he truly outdid himself :)

Model & code: https://lnkd.in/e5zKCDsy
Join our fast-growing Slack community: https://lnkd.in/eGNNwZPw
Blog post: https://boltz.bio/boltzgen 
Full manuscript: https://lnkd.in/eXteVX4c

And join us for live presentations, demos, and discussions:
1. MIT (Cambridge) – Thursday, October 30th https://luma.com/7474iho2
2. London – Thursday, November 6th https://luma.com/l2zgvfwt

## Extracted Links

- `[github]` https://github.com/HannesStark/boltzgen *(from https://lnkd.in/e5zKCDsy)*
- `[web]` https://boltz.bio/join-slack *(from https://lnkd.in/eGNNwZPw)*
- `[web]` https://boltz.bio/boltzgen
- `[pdf]` https://hannes-stark.com/assets/boltzgen.pdf *(from https://lnkd.in/eXteVX4c)*
- `[web]` https://luma.com/7474iho2
- `[web]` https://luma.com/l2zgvfwt

## Captured Comments

- **Commenter:** Beautifully done, Regina Barzilay - congratulations!
- **Commenter:** Such impressive work from the Boltz team — and a great example of how rigorous, prospective validation can help move the entire field forward. Transparency like this builds trust in AI as a true scientific tool, not just a computational one. 

Congratulations to Regina Barzilay, Hannes Stärk, Gabriele Corso and everyone else involved on setting a new standard!
- **Commenter:** Congratulations Regina and team!!
- **Commenter:** Professor Regina Barzilay and team, masterfully done! Two things captured my attention from the narrative above (My thoughts tagged):
1. “…they just t

## Source: `raw-material/uploaded/linkedin/2025-11-10-y-combinator-858207682560.md`

---
source_kind: "linkedin_post"
activity_urn: "urn:li:activity:7393678858207682560"
post_url: "https://www.linkedin.com/posts/y-combinator_exonic-is-crowdsourcing-drug-discovery-activity-7393678858207682560-lasY"
date_published: "2025-11-10T16:00:07.677Z"
author_name: "Y Combinator"
author_url: "https://www.linkedin.com/school/y-combinator/"
series_day: null
source_query: "AI drug discovery wet lab clinical"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Exonic is crowdsourcing drug discovery.

- **Author:** Y Combinator (https://www.linkedin.com/school/y-combinator/)
- **Published:** 2025-11-10T16:00:07.677Z
- **Post URL:** https://www.linkedin.com/posts/y-combinator_exonic-is-crowdsourcing-drug-discovery-activity-7393678858207682560-lasY

## Post Body

Exonic is crowdsourcing drug discovery.

By bringing biological AI and wet lab access to users around the world, Exonic is the first internet-native drug discovery company. It is building a global network of intelligence to fight disease.

On Exonic, users can build and share complex biological AI workflows without writing a single line of code. Recently on Exonic, founder & CEO Ben Brimacombe outperformed a 2024 Nature benchmark in liver cancer (HepG2) gene therapy, validated in the lab.

Central to Exonic are open, meritocratic drug discovery tournaments. The most promising inventions are tested in the lab. Exonic plans to make real biopharma deals with user-made leads and share the upside.

Congrats on the launch, Ben!

🚀 https://lnkd.in/g9gREYaH

## Extracted Links

- `[web]` https://www.ycombinator.com/launches/Onk-exonic-crowdsourcing-drug-discovery *(from https://lnkd.in/g9gREYaH)*

## Captured Comments

- **Commenter:** Love to see it! I know you've been working hard on this Ben
- **Commenter:** 🚀
- **Commenter:** Let's go!!!
- **Commenter:** Wow...that's really good.
- **Commenter:** Go Ben!! 🚀
- **Commenter:** Congratulations! Looking forward to staying in touch!
- **Commenter:** Amazing!!!
- **Commenter:** Congrats Exonic’s team!👍👍

Good luck on your way🚀🚀
- **Commenter:** Congrats, Ben & team! 👏
