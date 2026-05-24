import numpy as np
import pandas as pd

from src.occupancy import (
    FREE,
    METHODS,
    OCCUPIED,
    build_ground_truth_occupancy,
    build_ground_truth_risk,
    build_predicted_occupancy,
    build_risk_map,
    rectangle_mask,
)


def safe_divide(numerator, denominator):
    if denominator == 0:
        return 0.0
    return float(numerator / denominator)


def binary_iou(predicted_mask, target_mask):
    intersection = np.logical_and(predicted_mask, target_mask).sum()
    union = np.logical_or(predicted_mask, target_mask).sum()
    return safe_divide(intersection, union)


def evaluate_method(scene, method):
    """Compute all metrics for one scene and one perception method."""
    gt_obstacles, gt_free = build_ground_truth_occupancy(scene)
    predicted_grid = build_predicted_occupancy(scene, method)
    predicted_obstacles = predicted_grid == OCCUPIED
    predicted_free = predicted_grid == FREE

    true_positive = np.logical_and(predicted_obstacles, gt_obstacles == 1.0).sum()
    predicted_positive = predicted_obstacles.sum()
    actual_positive = (gt_obstacles == 1.0).sum()

    free_space_total = (gt_free == 1.0).sum()
    free_space_correct = np.logical_and(predicted_free, gt_free == 1.0).sum()

    predicted_risk = build_risk_map(scene, method)
    gt_risk = build_ground_truth_risk(scene)
    predicted_high_risk = predicted_risk >= 0.5
    gt_high_risk = gt_risk >= 0.5

    collision_zone = np.logical_or(
        gt_obstacles == 1.0,
        rectangle_mask(scene, scene["uncertain_regions"]) == 1.0,
    )
    covered_collision_risk = np.logical_and(predicted_high_risk, collision_zone).sum()

    return {
        "Method": method,
        "Obstacle Precision": safe_divide(true_positive, predicted_positive),
        "Obstacle Recall": safe_divide(true_positive, actual_positive),
        "Free-space Accuracy": safe_divide(free_space_correct, free_space_total),
        "Risk IoU": binary_iou(predicted_high_risk, gt_high_risk),
        "Collision-risk Coverage": safe_divide(covered_collision_risk, collision_zone.sum()),
    }


def evaluate_all_methods(scene):
    """Return a DataFrame with one row per method."""
    rows = [evaluate_method(scene, method) for method in METHODS]
    return pd.DataFrame(rows)


def ablation_table(metrics_df):
    """Create a simple feature/metric table for explaining the ablation."""
    features = {
        "object_only_baseline": {
            "Uses object detections": "yes",
            "Models free space": "no",
            "Models uncertainty": "no",
            "Uses proximity risk": "no",
        },
        "bev_occupancy_grid": {
            "Uses object detections": "yes",
            "Models free space": "yes",
            "Models uncertainty": "no",
            "Uses proximity risk": "limited",
        },
        "uncertainty_aware_risk_map": {
            "Uses object detections": "yes",
            "Models free space": "yes",
            "Models uncertainty": "yes",
            "Uses proximity risk": "yes",
        },
    }

    rows = []
    for _, metric_row in metrics_df.iterrows():
        method = metric_row["Method"]
        row = {"Method": method}
        row.update(features[method])
        row["Mean metric score"] = metric_row.drop(labels=["Method"]).mean()
        rows.append(row)
    return pd.DataFrame(rows)
