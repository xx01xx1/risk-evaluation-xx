import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Rectangle

from src.occupancy import (
    build_ground_truth_occupancy,
    build_predicted_occupancy,
    build_risk_map,
)


def _draw_rectangles(ax, rectangles, color, label_prefix):
    for rect in rectangles:
        patch = Rectangle(
            (rect["x"], rect["y"]),
            rect["w"],
            rect["h"],
            linewidth=1.5,
            edgecolor=color,
            facecolor="none",
        )
        ax.add_patch(patch)
        ax.text(
            rect["x"],
            rect["y"] - 0.4,
            f"{label_prefix}: {rect['label']}",
            color=color,
            fontsize=7,
        )


def _format_bev_axis(ax, scene, title):
    width, height = scene["grid_size"]
    ax.set_xlim(0, width)
    ax.set_ylim(height, 0)
    ax.set_aspect("equal")
    ax.set_title(title)
    ax.set_xlabel("BEV x cell")
    ax.set_ylabel("BEV y cell")
    ax.grid(True, alpha=0.2)


def plot_scene(scene):
    """Plot raw synthetic annotations."""
    fig, ax = plt.subplots(figsize=(7, 7))
    _format_bev_axis(ax, scene, "Synthetic Scene Annotations")

    _draw_rectangles(ax, scene["free_space_regions"], "#2ca02c", "free")
    _draw_rectangles(ax, scene["uncertain_regions"], "#ff7f0e", "uncertain")
    _draw_rectangles(ax, scene["ground_truth_obstacles"], "#d62728", "gt")

    robot = scene["robot_position"]
    target = scene["target_point"]
    ax.scatter(robot[0], robot[1], c="#1f77b4", s=90, marker="o", label="robot")
    ax.scatter(target[0], target[1], c="#9467bd", s=100, marker="*", label="target")
    ax.plot([robot[0], target[0]], [robot[1], target[1]], "--", color="#555555", alpha=0.6)
    ax.legend(loc="upper right")
    return fig


def plot_occupancy_grid(scene, method):
    """Plot predicted BEV occupancy grid for one method."""
    grid = build_predicted_occupancy(scene, method)
    fig, ax = plt.subplots(figsize=(7, 7))
    image = ax.imshow(grid, cmap="viridis", vmin=0.0, vmax=1.0, origin="upper")
    _format_bev_axis(ax, scene, f"Predicted Occupancy Grid: {method}")
    cbar = fig.colorbar(image, ax=ax, fraction=0.046, pad=0.04)
    cbar.set_label("0 free | 0.5 unknown | 1 occupied")
    return fig


def plot_risk_map(scene, method):
    """Plot uncertainty-aware risk values for one method."""
    risk = build_risk_map(scene, method)
    fig, ax = plt.subplots(figsize=(7, 7))
    image = ax.imshow(risk, cmap="magma", vmin=0.0, vmax=1.0, origin="upper")
    _format_bev_axis(ax, scene, f"Risk Map: {method}")
    cbar = fig.colorbar(image, ax=ax, fraction=0.046, pad=0.04)
    cbar.set_label("risk score")
    return fig


def plot_metric_comparison(metrics_df):
    """Plot grouped metric comparison for all methods."""
    plot_df = metrics_df.set_index("Method")
    fig, ax = plt.subplots(figsize=(10, 5))
    plot_df.plot(kind="bar", ax=ax)
    ax.set_ylim(0, 1.05)
    ax.set_ylabel("score")
    ax.set_title("Evaluation Metrics by Method")
    ax.legend(loc="lower right", fontsize=8)
    ax.tick_params(axis="x", rotation=20)
    fig.tight_layout()
    return fig


def plot_ground_truth_occupancy(scene):
    """Optional helper for comparing ground truth with predictions."""
    occupied, free = build_ground_truth_occupancy(scene)
    grid = np.full_like(occupied, 0.5, dtype=float)
    grid[free == 1.0] = 0.0
    grid[occupied == 1.0] = 1.0

    fig, ax = plt.subplots(figsize=(7, 7))
    image = ax.imshow(grid, cmap="viridis", vmin=0.0, vmax=1.0, origin="upper")
    _format_bev_axis(ax, scene, "Ground-truth Occupancy")
    fig.colorbar(image, ax=ax, fraction=0.046, pad=0.04)
    return fig
