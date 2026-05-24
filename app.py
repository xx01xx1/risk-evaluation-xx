import streamlit as st

from src.data_loader import load_scenes
from src.evaluation import ablation_table, evaluate_all_methods
from src.occupancy import METHODS
from src.visualization import (
    plot_metric_comparison,
    plot_occupancy_grid,
    plot_risk_map,
    plot_scene,
)


st.set_page_config(
    page_title="BEV Occupancy Risk Map Evaluation Demo",
    layout="wide",
)


def format_method_name(method):
    return method.replace("_", " ").title()


def main():
    st.title("BEV Occupancy Risk Map Evaluation Demo")
    st.caption(
        "Educational algorithm evaluation demo inspired by public BEV and occupancy perception ideas."
    )

    st.markdown(
        """
This lightweight project evaluates synthetic outdoor robotics / autonomous-driving-style scenes.
It compares an object-only baseline, a BEV occupancy grid, and an uncertainty-aware risk map.

The demo uses hand-authored synthetic data only. It is not an autonomous driving system and does
not reproduce any proprietary vehicle stack.
"""
    )

    scenes = load_scenes()
    scene_names = {scene["name"]: scene for scene in scenes}

    with st.sidebar:
        st.header("Controls")
        selected_scene_name = st.selectbox("Synthetic scene", list(scene_names.keys()))
        method = st.selectbox(
            "Evaluation method",
            METHODS,
            format_func=format_method_name,
            index=2,
        )

    scene = scene_names[selected_scene_name]
    metrics_df = evaluate_all_methods(scene)
    selected_metrics = metrics_df[metrics_df["Method"] == method].drop(columns=["Method"])

    st.subheader(scene["name"])
    st.write(scene["description"])

    col_a, col_b, col_c = st.columns(3)
    col_a.metric("Robot position", str(scene["robot_position"]))
    col_b.metric("Target point", str(scene["target_point"]))
    col_c.metric("Grid size", f"{scene['grid_size'][0]} x {scene['grid_size'][1]}")

    st.divider()

    st.subheader("Scene and BEV Outputs")
    left, middle, right = st.columns(3)
    with left:
        st.pyplot(plot_scene(scene), clear_figure=True)
    with middle:
        st.pyplot(plot_occupancy_grid(scene, method), clear_figure=True)
    with right:
        st.pyplot(plot_risk_map(scene, method), clear_figure=True)

    st.subheader(f"Evaluation Metrics: {format_method_name(method)}")
    metric_cols = st.columns(len(selected_metrics.columns))
    for index, metric_name in enumerate(selected_metrics.columns):
        metric_cols[index].metric(metric_name, f"{selected_metrics.iloc[0][metric_name]:.3f}")

    st.subheader("Method Comparison")
    st.pyplot(plot_metric_comparison(metrics_df), clear_figure=True)
    st.dataframe(metrics_df.style.format(precision=3), use_container_width=True)

    st.subheader("Ablation-style Comparison")
    st.dataframe(
        ablation_table(metrics_df).style.format({"Mean metric score": "{:.3f}"}),
        use_container_width=True,
    )

    with st.expander("Metric definitions"):
        st.markdown(
            """
- **Obstacle Precision**: fraction of predicted occupied cells that overlap ground-truth obstacles.
- **Obstacle Recall**: fraction of ground-truth obstacle cells recovered by the method.
- **Free-space Accuracy**: fraction of known free-space cells predicted as free.
- **Risk IoU**: intersection-over-union between predicted and target high-risk cells.
- **Collision-risk Coverage**: fraction of true obstacle or uncertain cells covered by predicted high risk.
"""
        )


if __name__ == "__main__":
    main()
