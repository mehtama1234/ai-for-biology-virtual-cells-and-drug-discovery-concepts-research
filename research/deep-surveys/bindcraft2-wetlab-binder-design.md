---
title: "Deep Survey 06: De Novo Binder Design: Wet-Lab Benchmarks & Disordered Targets"
slug: "bindcraft2-wetlab-binder-design"
fundamental_limit: "incentive_or_proxy_gap"
source: "raw-material/frontier-sources/bindcraft2-vhh-wetlab-benchmark-and-disordered-targets-2026.md"
source_sha256: "f0715aaee6bf9f6f3ce4fc206bbc2cb5412477da640de6f82960baaa4f55fb09"
inspection_scope: "complete_source_read"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Deep Survey 06: De Novo Binder Design: Wet-Lab Benchmarks & Disordered Targets

> **Pinned Frontier Source:** `raw-material/frontier-sources/bindcraft2-vhh-wetlab-benchmark-and-disordered-targets-2026.md` (`sha256: f0715aaee6bf9f6f...`)
> **Deterministic Lab:** `labs/lab06_wetlab_binder_hit_rate.py`

# De Novo Protein Binder Design: Wet-Lab Benchmarks and Disordered Targets (Dec 2026)

## 1. Wet-Lab Ground Truth Over In-Silico Scores (`[Published Paper / Practitioner Post]`)
- **Divergence Labs & Benchling VHH Benchmark (Dec 14, 2026):** Experimentally tested **7 open de novo nanobody (VHH) design tools** in real wet-lab binding assays; **BindCraft2** topped the wet-lab leaderboard (and Tamarind Bio accelerated it **2x**).
- **Disordered regions & partial scaffolding (Dec 9–10, 2026):** Magnus Kjaergaard (`bioRxiv 2026.12.07.772011`) audited which intrinsically disordered regions can actually be bound de novo, while PartialCraft (`HardyLaboratory/PartialCraft`) targets constrained partial scaffolds.

## Disproof Check
Run `python3 labs/lab06_wetlab_binder_hit_rate.py` to verify the exact mechanism under limit `incentive_or_proxy_gap`.
