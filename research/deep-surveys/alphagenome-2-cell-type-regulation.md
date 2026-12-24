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
