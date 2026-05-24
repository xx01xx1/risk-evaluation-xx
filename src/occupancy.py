import numpy as np


METHODS = [
    "object_only_baseline",
    "bev_occupancy_grid",
    "uncertainty_aware_risk_map",
]


FREE = 0.0
OCCUPIED = 1.0
UNKNOWN = 0.5


def empty_grid(scene, fill_value=UNKNOWN):
    """Create a BEV grid with shape (height, width)."""
    width, height = scene["grid_size"]
    return np.full((height, width), fill_value, dtype=float)


def rectangle_mask(scene, rectangles):
    """Rasterize rectangle annotations into a binary mask."""
    mask = empty_grid(scene, fill_value=0.0)
    height, width = mask.shape

    for rect in rectangles:
        x0 = max(0, int(rect["x"]))
        y0 = max(0, int(rect["y"]))
        x1 = min(width, x0 + int(rect["w"]))
        y1 = min(height, y0 + int(rect["h"]))
        mask[y0:y1, x0:x1] = 1.0

    return mask


def build_ground_truth_occupancy(scene):
    """Build ground-truth occupied and free-space masks."""
    occupied = rectangle_mask(scene, scene["ground_truth_obstacles"])
    free = rectangle_mask(scene, scene["free_space_regions"])
    free[occupied == 1.0] = 0.0
    return occupied, free


def build_predicted_occupancy(scene, method):
    """Build predicted occupancy for one method."""
    predicted = scene["predicted_obstacles"].get(method, [])
    occupied = rectangle_mask(scene, predicted)

    if method == "object_only_baseline":
        grid = empty_grid(scene, fill_value=UNKNOWN)
        grid[occupied == 1.0] = OCCUPIED
        return grid

    grid = empty_grid(scene, fill_value=UNKNOWN)
    free = rectangle_mask(scene, scene["free_space_regions"])
    grid[free == 1.0] = FREE
    grid[occupied == 1.0] = OCCUPIED
    return grid


def obstacle_proximity_risk(occupied_mask, radius=5):
    """Create a smooth risk field that decays with distance from obstacles."""
    height, width = occupied_mask.shape
    occupied_cells = np.argwhere(occupied_mask == 1.0)
    risk = np.zeros_like(occupied_mask, dtype=float)

    if len(occupied_cells) == 0:
        return risk

    yy, xx = np.indices((height, width))
    for oy, ox in occupied_cells:
        distance = np.sqrt((yy - oy) ** 2 + (xx - ox) ** 2)
        local_risk = np.clip(1.0 - distance / radius, 0.0, 1.0)
        risk = np.maximum(risk, local_risk)

    return risk


def build_risk_map(scene, method):
    """Build a normalized risk map for evaluation and visualization."""
    occupied_mask = rectangle_mask(scene, scene["predicted_obstacles"].get(method, []))
    risk = 0.85 * occupied_mask + 0.45 * obstacle_proximity_risk(occupied_mask)

    if method == "uncertainty_aware_risk_map":
        uncertain = rectangle_mask(scene, scene["uncertain_regions"])
        risk = np.maximum(risk, 0.55 * uncertain)
        risk = np.maximum(risk, 0.65 * obstacle_proximity_risk(occupied_mask, radius=7))

    return np.clip(risk, 0.0, 1.0)


def build_ground_truth_risk(scene):
    """Ground-truth risk combines true obstacles, uncertainty, and obstacle proximity."""
    occupied, _ = build_ground_truth_occupancy(scene)
    uncertain = rectangle_mask(scene, scene["uncertain_regions"])
    risk = 0.9 * occupied
    risk = np.maximum(risk, 0.5 * uncertain)
    risk = np.maximum(risk, 0.7 * obstacle_proximity_risk(occupied, radius=6))
    return np.clip(risk, 0.0, 1.0)
