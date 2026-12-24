---
title: "Deep Survey 07: CryoDINO: 3D Self-Supervised Cellular Tomography"
slug: "cryodino-3d-cellular-tomography"
fundamental_limit: "information"
source: "raw-material/frontier-sources/cryodino-3d-cellular-tomography-2026.md"
source_sha256: "42407352a50b0b1c0fd5966811d90b57792c464afc802d4f54f293b97a7671e4"
inspection_scope: "complete_source_read"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Deep Survey 07: CryoDINO: 3D Self-Supervised Cellular Tomography

> **Pinned Frontier Source:** `raw-material/frontier-sources/cryodino-3d-cellular-tomography-2026.md` (`sha256: 42407352a50b0b1c...`)
> **Deterministic Lab:** `labs/lab07_cryoet_snr_detection.py`

# CryoDINO: 3D Foundation Models for Cellular Cryo-Electron Tomography (Nov 2026)

## 1. Seeing Native Molecules Inside Whole Cells (`[Published Paper / Practitioner Post]`)
- Cryo-electron tomography (cryo-ET) images intact cells in 3D, but extreme imaging noise and missing-wedge artifacts make manual membrane tracing and particle picking painfully slow.
- **CryoDINO (`arXiv:2611.35228`, Nov 30, 2026):** Self-supervised 3D vision foundation model trained on unlabeled 3D tomograms to segment membranes and localize native molecular complexes in situ.

## Disproof Check
Run `python3 labs/lab07_cryoet_snr_detection.py` to verify the exact mechanism under limit `information`.
