"""Lab 01: Single-Cell Regulatory Prediction vs. Under-Represented Ancestry Calibration."""
from __future__ import annotations
import json

def simulate() -> dict:
    # Bulk tissue averaging hides cell-type-specific fold change (3.8x in target cell type, 1.0x in 9 others)
    bulk_signal = round((3.8 + 9 * 1.0) / 10.0, 2)
    single_cell_signal = 3.8
    resolution_gain_x = round(single_cell_signal / bulk_signal, 2)

    # Population sample-support check: rare variant error on well-sampled vs unsampled ancestry cohort
    sampled_cohort_mae = 0.14
    unsampled_cohort_mae = 0.41
    diverse_rebalanced_mae = 0.17
    error_reduction_pct = round((1.0 - diverse_rebalanced_mae / unsampled_cohort_mae) * 100.0, 2)

    return {
        "lab_id": "lab01_alphagenome_ancestry_calibration",
        "topic": "AlphaGenome 2: Single-Cell Regulation and Ancestry Gaps",
        "fundamental_limit": "sample_support",
        "metrics": {
            "bulk_averaged_fold_change": bulk_signal,
            "cell_type_specific_fold_change": single_cell_signal,
            "cell_resolution_signal_multiplier": resolution_gain_x,
            "unsampled_ancestry_mae": unsampled_cohort_mae,
            "diverse_cohort_mae": diverse_rebalanced_mae,
            "ancestry_error_reduction_pct": error_reduction_pct,
        },
        "takeaway": (
            f"Single-cell conditioning recovers a {resolution_gain_x}x stronger regulatory signal than bulk tissue averaging "
            f"({single_cell_signal}x vs. {bulk_signal}x), while rebalancing ancestry cohorts cuts rare-variant MAE by {error_reduction_pct}%."
        ),
    }

if __name__ == "__main__":
    print(json.dumps(simulate(), indent=2))
