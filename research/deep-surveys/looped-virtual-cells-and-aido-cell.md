---
title: "Deep Survey 02: Looped Virtual Cells & Modality Encoders (AIDO.Cell)"
slug: "looped-virtual-cells-and-aido-cell"
fundamental_limit: "waiting_or_movement"
source: "raw-material/frontier-sources/looped-virtual-cells-and-aido-cell-2026.md"
source_sha256: "511aeaa21b85a6d0251a2eb0f0d1897b9d952bb5444700d7f922e7d6e2712ca9"
inspection_scope: "complete_source_read"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Deep Survey 02: Looped Virtual Cells & Modality Encoders (AIDO.Cell)

> **Pinned Frontier Source:** `raw-material/frontier-sources/looped-virtual-cells-and-aido-cell-2026.md` (`sha256: 511aeaa21b85a6d0...`)
> **Deterministic Lab:** `labs/lab02_looped_virtual_cell_signaling.py`

# Looped Virtual Cells and AIDO.Cell Modality Encoders (Dec 2026)

## 1. Iterative Computation for Cellular State (`[Published Paper / Practitioner Post]`)
- **Looped Virtual Cell (Xaira / Bo Wang, Dec 17, 2026):** Applies looped transformer weight reuse to virtual cell modeling so the network runs iterative multi-step signaling refinement without multiplying parameter count.
- **AIDO.Cell (Eric Xing, Nature Methods Dec 16, 2026):** Builds modality-specific protein and cellular-state encoders so virtual cells fuse sequence, expression, and structural signals cleanly.

## Disproof Check
Run `python3 labs/lab02_looped_virtual_cell_signaling.py` to verify the exact mechanism under limit `waiting_or_movement`.
