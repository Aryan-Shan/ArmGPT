# Contributing to ArmGPT

Thank you for contributing to the **ArmGPT** project! To maintain the software quality, formatting, and mathematical consistency required for submissions to the **Robotics Innovations Lab (RIL), IISc Bangalore**, please adhere to the following developer guidelines.

---

## I. Repository Layout & Decoupling
To keep the codebase clean, files must be placed within their designated root-level directories:
*   **Firmware (`firmware/`):** All microcontroller and Arduino Wiring source files.
*   **Software (`python/`):** Host-side control code, kinematics sub-packages, and figure generation utilities.
*   **Documentation (`Documentation/`):** LaTeX-formatted markdown manuals.
*   **Experiments (`Experiments/`):** Repeatability validation routines and processing scripts.
*   **Tests (`tests/`):** Unit test suite.
*   **CAD / Electronics (`CAD/`, `Electronics/`):** Design specs, BOMs, schematics, and drawing sheets.

---

## II. Coding Standards

### Python Style Guide
*   Adhere strictly to **PEP-8** formatting standards.
*   **Naming Conventions:**
    *   Classes: `PascalCase` (e.g., `TrajectoryPlanner`).
    *   Functions & Variables: `snake_case` (e.g., `compute_forward_kinematics`, `base_servo`).
    *   Constants: `UPPER_CASE_SNAKE` (e.g., `LINK_UPPER_ARM`).
*   Include descriptive docstrings (using Google Style format) for all classes, methods, and functions.

### Arduino/C++ Style Guide
*   **Naming Conventions:**
    *   Variable and pin names: `camelCase` (e.g., `baseServo`, `arm1Pos`).
    *   Functions: `camelCase`.
*   Avoid using blocking delays (`delay()`) inside loops. Keep firmware routines non-blocking.
*   Enforce joint safety checks using `constrain()` before calling `Servo.write()`.

---

## III. Testing Protocols
Before opening a pull request or merging code:
1.  **Execute the Unit Test Suite:**
    ```powershell
    python tests/test_fk.py
    ```
2.  **Verify Trajectory Profile Output:**
    Ensure no acceleration or boundary spikes occur by running:
    ```powershell
    python python/scripts/trajectory_demo.py
    ```
3.  **Run System Restructure Checks:**
    Verify that all path integrations in scripts remain functional under the relocated folder structure.

---

## IV. Documentation Guidelines
*   Write reports and manuals in a formal, academic tone suitable for robotics conference papers (e.g., IEEE ICRA/IROS style).
*   Use standard LaTeX notation for all mathematical formulations, transformation matrices, and joint equations.
*   When adding figures, export them in both high-resolution raster (**PNG**) and vector (**SVG**, **PDF**) formats under the `Figures/` folder.

---

## V. Version Control & Git Guidelines

### Branch Naming Conventions
Follow the semantic prefix branch format:
*   `feature/<description>`: For new capabilities (e.g., `feature/trapezoidal-motion`).
*   `fix/<description>`: For bug corrections (e.g., `fix/serial-handshake`).
*   `docs/<description>`: For manual updates (e.g., `docs/dh-tables`).
*   `refactor/<description>`: For code reorganizations (e.g., `refactor/experiments-relocation`).

### Commit Message Format
Commit messages must adhere to [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/):
```
<type>(<scope>): <description>

[Optional Body explaining the context and mechanical rationale]
```
Where `<type>` is:
*   `feat`: A new feature or algorithm.
*   `fix`: A bug fix.
*   `docs`: Documentation adjustments.
*   `style`: Code style updates (formatting, spacing, naming).
*   `test`: Adding or modifying tests.
*   `refactor`: Code reorganization with no feature changes.
