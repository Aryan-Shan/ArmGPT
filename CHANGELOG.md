# Changelog

All notable changes to the **ArmGPT** project will be documented in this file. This project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

---

## [1.0.0] - 2026-07-15
### Added
*   **Engineering Diagrams (Task 5):** Added `python/scripts/generate_figures.py` script programmatically rendering Figures 1-10, 13 in PNG, SVG, and PDF formats.
*   **CAD specifications Sheet (Task 6):** Created `CAD/cad_specifications.md` listing the mechanical BOM, fastener hardware, 3D printing parameters, and step-by-step assembly guides.
*   **Dimensioned CAD Drawings:** Added `python/scripts/generate_cad_drawings.py` exporting dimensioned bracket, links, and base schematics.
*   **Specifications Reference Manual (Task 7):** Created `Documentation/hardware_specifications.md` compiling kinematic, electrical, software, and mechanical specifications.
*   **System Manual Library (Task 4):** Compiled 10 comprehensive manuals under `Documentation/` detailing the architecture, design, and calibration protocols.
*   **Replicability Package (Task 8):** Relocated testing tools to `Experiments/` and created `Experiments/README.md` to support experimental replication.
*   **Paper-Style Documentation (Task 3):** Wrote `README.md` structured as a condensed IEEE robotics paper (Abstract, Kinematics, Workspace, Trajectories, and Experiments).
*   **Standard Project Files:** Added `LICENSE` (MIT), `CHANGELOG.md`, and `CONTRIBUTING.md`.

### Changed
*   **Folder Restructuring (Task 2):** Restructured the codebase (firmware, host python scripts, documents, and tests) into standard root directories.
*   **Import Resolution:** Fixed dynamic path resolutions in all scripts and unit test configurations to support relocated directories.
*   **Serial Port Safety Guard:** Wrapped serial connections in `main.py` in try-except blocks, preventing crashes on different systems and providing troubleshooting hints.
*   **Versioned Dependencies:** Populated `requirements.txt` with required host Python libraries.

### Removed
*   **Stub Files Cleanup:** Safely removed empty placeholder files (`keyboard_controller.py`, `docs/servo_limits.md`).

---

## [0.3.0] - 2026-07-15
### Added
*   **Cubic Polynomial Trajectory Planner:** Implemented the `TrajectoryPlanner` class in `python/kinematics/trajectory.py` offering joint path S-curve profiling.
*   **Simulation Script:** Created `python/scripts/trajectory_demo.py` simulating joint sweeps and calculating velocity and acceleration profiles.
*   **Kinematics Reference:** Added `Documentation/trajectory_generation.md` deriving the polynomial coefficient equations.

---

## [0.2.0] - 2026-07-15
### Added
*   **Workspace Sampling Engine:** Implemented high-density grid discretization sampling in `python/scripts/workspace_analysis.py`.
*   **Volumetric Evaluation:** Integrated Voxelized Grid (5mm bins) and Convex Hull volume approximation logic.
*   **Analysis Reference:** Added `Documentation/workspace_analysis.md` outlining workspace singularities and base height mounting recommendations.

---

## [0.1.0] - 2026-07-15
### Added
*   **Forward Kinematics Solver:** Implemented analytical Denavit-Hartenberg (DH) coordinate frame solvers in `python/kinematics/fk.py`.
*   **Kinematics Reference:** Added `Documentation/forward_kinematics.md` detailing the DH frame assignments and matrices.
*   **Unit Tests:** Created `tests/test_fk.py` checking joint conversions and hand-calculated pose coordinates.

---

## [0.0.1] - 2026-07-15
### Added
*   **Hobby Prototype Baseline:** Initial import of basic 4-axis hobby arm files.
*   **Microcontroller Firmware:** Standard C++ Arduino sketch for receiving serial CSV signals and commanding servos.
*   **Keyboard Control:** Polling script driving simple linear joint-space steps.
