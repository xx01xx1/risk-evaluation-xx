# BEV Occupancy Risk Map Evaluation Demo

This is a lightweight educational algorithm evaluation demo for BEV occupancy representation and uncertainty-aware risk-map evaluation in outdoor robotics and autonomous driving-inspired scenarios.

The project compares three simplified perception methods:

```text
object_only_baseline
bev_occupancy_grid
uncertainty_aware_risk_map
```

It uses synthetic scene data only and does not use any real autonomous driving dataset, proprietary system, or Tesla FSD technology.

This project is designed to demonstrate algorithmic thinking in spatial representation, occupancy modeling, risk-map generation, baseline comparison, and perception evaluation.

---

## Project Motivation

Autonomous driving and outdoor robotics require perception systems to understand not only individual objects, but also the spatial structure of the surrounding environment.

A robot or autonomous vehicle needs to know:

- where obstacles are located;
- which areas are free space;
- which regions are uncertain or occluded;
- which regions may create collision risk;
- how different perception representations affect downstream navigation safety.

This project explores a simplified BEV-based perception evaluation workflow:

```text
Synthetic Scene → BEV Occupancy Grid → Uncertainty-aware Risk Map → Evaluation Metrics
```

The goal is not to reproduce a production autonomous driving system.  
Instead, it is a small controlled experiment for understanding how different spatial representation strategies can be compared quantitatively.

---

## Core Idea

The project evaluates three perception strategies under synthetic outdoor scenes.

### 1. Object-only Baseline

This method only considers detected objects or obstacles.

It does not explicitly model free space, uncertainty, or spatial risk distribution.

### 2. BEV Occupancy Grid

This method converts the synthetic scene into a bird's-eye-view occupancy grid.

The grid represents:

- occupied regions;
- free-space regions;
- spatial layout around the robot.

### 3. Uncertainty-aware Risk Map

This method extends the BEV occupancy grid by incorporating uncertain regions and obstacle-proximity risk.

It is designed to better capture risky or occluded areas that may affect navigation.

---

## Evaluation Metrics

The project evaluates each method using five metrics.

### Obstacle Precision

Measures how many predicted obstacle regions are truly obstacles.

```text
Obstacle Precision = true predicted obstacles / all predicted obstacles
```

### Obstacle Recall

Measures how many true obstacles are successfully detected.

```text
Obstacle Recall = detected true obstacles / all true obstacles
```

### Free-space Accuracy

Measures how accurately the method identifies free-space regions.

### Risk IoU

Measures the overlap between the predicted risk region and the ground-truth risk region.

```text
Risk IoU = intersection / union
```

### Collision-risk Coverage

Measures whether high-risk collision regions are covered by the predicted risk map.

---

## Demo Screenshots

### 1. Urban Crosswalk with Occlusion

This scene demonstrates a crosswalk-like outdoor environment with possible occlusion and obstacle risk.

![Urban Crosswalk with Occlusion](assets/urban_crosswalk_with_occlusion.png)

---

### 2. Campus Path with Dynamic Obstacles

This scene simulates a campus path with dynamic or pedestrian-like obstacles.

![Campus Path with Dynamic Obstacles](assets/campus_path_with_dynamic_obstacles.png)

---

### 3. Service Road Blind Turn

This scene demonstrates a blind-turn service road scenario where uncertainty-aware risk modeling is important.

![Service Road Blind Turn](assets/service_road_blind_turn.png)

---

### 4. Method Comparison

This screenshot compares different perception methods using obstacle precision, obstacle recall, free-space accuracy, risk IoU, and collision-risk coverage.

![Method Comparison](assets/method_comparison.png)

---

## Assets

The `assets/` folder contains screenshots used in this README to visually demonstrate the Streamlit interface, synthetic scenes, BEV occupancy results, risk maps, and evaluation metrics.

Current screenshots include:

```text
assets/
├── urban_crosswalk_with_occlusion.png       # Urban crosswalk scene with occlusion
├── campus_path_with_dynamic_obstacles.png   # Campus path scene with dynamic obstacles
├── service_road_blind_turn.png              # Service road blind-turn scene
└── method_comparison.png                    # Evaluation metrics comparison across methods
```

These screenshots are for documentation and demonstration purposes only.

---

## Project Structure

```text
bev-occupancy-risk-evaluation/
├── app.py
├── README.md
├── requirements.txt
├── data/
│   └── scenes.json
├── src/
│   ├── data_loader.py
│   ├── occupancy.py
│   ├── evaluation.py
│   └── visualization.py
└── assets/
    ├── urban_crosswalk_with_occlusion.png
    ├── campus_path_with_dynamic_obstacles.png
    ├── service_road_blind_turn.png
    └── method_comparison.png
```

---

## Algorithmic Design

This project follows a modular algorithm evaluation workflow.

### 1. Synthetic Scene Definition

Each scene contains:

- robot position;
- target point;
- ground-truth obstacles;
- uncertain regions;
- free-space regions;
- predicted obstacles or risk regions from different methods.

### 2. BEV Occupancy Representation

The scene is converted into a 2D bird's-eye-view representation.

This representation allows the system to reason about the spatial layout around the robot.

### 3. Risk-map Generation

The uncertainty-aware method combines:

- obstacle occupancy;
- uncertain regions;
- obstacle proximity;
- navigation-relevant risk areas.

The output is a simplified risk map for perception evaluation.

### 4. Baseline Comparison

The project compares three methods:

```text
object_only_baseline
bev_occupancy_grid
uncertainty_aware_risk_map
```

This comparison is intended to demonstrate how adding spatial representation and uncertainty modeling can improve perception evaluation.

### 5. Quantitative Evaluation

Each method is evaluated using:

- Obstacle Precision;
- Obstacle Recall;
- Free-space Accuracy;
- Risk IoU;
- Collision-risk Coverage.

The results are displayed as both metrics and visual comparison charts.

---

## How to Run

Create a virtual environment:

```bash
python -m venv .venv
```

Install dependencies:

```bash
.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Run the Streamlit app:

```bash
.venv\Scripts\python.exe -m streamlit run app.py
```

If the default port is occupied, use another port:

```bash
.venv\Scripts\python.exe -m streamlit run app.py --server.port 8506
```

Then open the local URL shown in the terminal.

---

## Example Use

After launching the app, users can:

1. select a synthetic scene;
2. choose an evaluation method;
3. view the original synthetic scene;
4. inspect the BEV occupancy grid or risk map;
5. compare evaluation metrics across methods;
6. understand how representation choices affect perception evaluation.

---

## What This Project Demonstrates

This project demonstrates:

- BEV representation;
- occupancy grid modeling;
- uncertainty-aware risk-map generation;
- synthetic scene-based perception evaluation;
- baseline comparison;
- evaluation metric implementation;
- algorithmic thinking in autonomous driving-inspired perception.

It is intended as a small educational project for understanding evaluation-driven perception algorithm design.

---

## Limitations

This project is a simplified educational demo.

It does not:

- reproduce Tesla FSD;
- use proprietary autonomous driving technology;
- use real vehicle data;
- perform real-time perception;
- provide a deployable autonomous driving system;
- claim production-level safety performance.

The results should be interpreted only as a controlled algorithm evaluation demonstration.

---

## Safety and Privacy Note

This project uses only synthetic scene data.

It does not contain personal data, real driving logs, camera footage, LiDAR data, or proprietary vehicle data.

The project is for educational, research-prototype, and algorithm evaluation purposes only.