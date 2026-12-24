"""Lab 06: In-Silico Filter Proxy vs. Wet-Lab VHH Nanobody Hit Rate (BindCraft2 Pattern)."""
from __future__ import annotations
import json

def simulate() -> dict:
    # 100 synthesized de novo VHH candidates per method
    candidates = 100
    insilico_only_pass = 68  # High computational score
    insilico_only_wetlab_hits = 6  # Proxy gap: only 6% bind in real wet lab
    calibrated_wetlab_hits = 27    # Wet-lab calibrated pipeline (BindCraft2 pattern)
    hit_rate_multiplier = round(calibrated_wetlab_hits / insilico_only_wetlab_hits, 2)
    cost_per_hit_uncalibrated_usd = round((candidates * 450.0) / insilico_only_wetlab_hits, 2)
    cost_per_hit_calibrated_usd = round((candidates * 450.0) / calibrated_wetlab_hits, 2)

    return {
        "lab_id": "lab06_wetlab_binder_hit_rate",
        "topic": "De Novo Binder Design: Wet-Lab Benchmarks and Disordered Targets",
        "fundamental_limit": "incentive_or_proxy_gap",
        "metrics": {
            "synthesized_candidates": candidates,
            "insilico_only_wetlab_hits": insilico_only_wetlab_hits,
            "wetlab_calibrated_hits": calibrated_wetlab_hits,
            "wetlab_hit_rate_multiplier": hit_rate_multiplier,
            "cost_per_hit_uncalibrated_usd": cost_per_hit_uncalibrated_usd,
            "cost_per_hit_calibrated_usd": cost_per_hit_calibrated_usd,
        },
        "takeaway": (
            f"Optimizing in-silico scores alone yields only {insilico_only_wetlab_hits}% wet-lab binding (${cost_per_hit_uncalibrated_usd}/hit); "
            f"wet-lab calibrated design lifts hit rate {hit_rate_multiplier}x to {calibrated_wetlab_hits}% (${cost_per_hit_calibrated_usd}/hit)."
        ),
    }

if __name__ == "__main__":
    print(json.dumps(simulate(), indent=2))
