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
