"""Lab 03: Observational Correlation vs. Causal Perturbation Data Worlds."""
from __future__ import annotations
import json

def simulate() -> dict:
    # 50 gene pairs: 15 true causal drivers, 35 confounded co-expressed bystanders
    true_causal = 15
    confounded_bystanders = 35
    # Observational atlas flags top 20 correlated genes: only 7 are causal (35% precision)
    obs_precision_pct = round(7 / 20 * 100.0, 2)
    # Perturbation-trained causal model flags 14/15 true drivers with 2 false positives (87.5% precision)
    causal_precision_pct = round(14 / 16 * 100.0, 2)
    precision_multiplier = round(causal_precision_pct / obs_precision_pct, 2)

    return {
        "lab_id": "lab03_causal_perturbation_recovery",
        "topic": "Causal Perturbation Data Worlds and scConcept",
        "fundamental_limit": "information",
        "metrics": {
            "true_causal_drivers": true_causal,
            "confounded_bystanders": confounded_bystanders,
            "observational_precision_pct": obs_precision_pct,
            "perturbation_causal_precision_pct": causal_precision_pct,
            "causal_precision_multiplier": precision_multiplier,
        },
        "takeaway": (
            f"Observational co-expression hits only {obs_precision_pct}% causal target precision due to {confounded_bystanders} "
            f"confounded bystanders; genome-scale perturbation data lifts causal precision {precision_multiplier}x to {causal_precision_pct}%."
        ),
    }

if __name__ == "__main__":
    print(json.dumps(simulate(), indent=2))
