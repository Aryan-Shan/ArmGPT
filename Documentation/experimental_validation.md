# Experimental Validation and Repeatability Analysis Report

**Prepared for:** Robotics Innovations Lab, IISc  
**Document Type:** Laboratory Evaluation and Calibration Template  
**Date:** July 15, 2026  

---

## I. Introduction & Purpose
This document establishes the experimental evaluation framework for the 4-axis spatial manipulator. To meet the submission requirements for the Robotics Innovations Lab at IISc, the hardware performance must be evaluated quantitatively. 

This report provides the **methodology, calibration routines, and raw data logging templates** for five critical experiments:
1.  **Joint Repeatability:** Angular positioning deviations over a 20-cycle pose swing.
2.  **End-Effector Repeatability:** Spatial precision and dispersion analysis under repeated target positioning.
3.  **Communication Latency:** Serial UART command transmission times.
4.  **Joint Motion Accuracy:** commanded vs. physically measured angular positions across full joint spans.
5.  **Payload Capacity:** Load limits and servo stability boundaries.

---

## II. Automated Diagnostics and Logging
To run the automated components of these validation tests, use the scripts provided in the [Experiments/](file:///c:/Users/aryan/Desktop/ArmGPT/Experiments/) directory:

1.  **Run Latency Test:**
    Logs serialization and transmission latency over the COM link.
    ```powershell
    python Experiments/run_latency_test.py COM6
    ```
2.  **Run Pose Repeatability Routine:**
    Automates commanding the arm to swing back and forth 20 times between Pose A (Home) and Pose B (Target) to let the operator mark positions and record joint deviations.
    ```powershell
    python Experiments/run_movement_routine.py COM6
    ```
3.  **Process Logs & Render Plots:**
    Parses completed CSV files, calculates standard deviations, and exports performance figures.
    ```powershell
    python Experiments/process_experiments.py
    ```
    *Note: To validate the script pipelines using synthetic demonstration data, execute with the `--demo` flag:*
    ```powershell
    python Experiments/process_experiments.py --demo
    ```

---

## III. Experimental Procedures and Ready-to-Fill Tables

### Experiment 1: Joint Repeatability
*   **Objective:** Quantify the positioning scatter of individual servos.
*   **Methodology:** Command the arm to cycle between Pose A and Pose B 20 times. At Pose B, measure the actual angle of the Base, Shoulder, and Elbow joints using a digital inclinometer/protractor or IMU sensor.
*   **Data File:** `Experiments/data/joint_repeatability.csv`

#### Table I: Joint Repeatability Experimental Log
| Joint Name | Commanded Target (°) | Measured Mean Angle $\mu$ (°) | Mean Deviation (°) | Std. Deviation $\sigma$ (°) |
| :--- | :---: | :---: | :---: | :---: |
| **Base Yaw** | $120.0^\circ$ | *[To be filled]* | *[To be filled]* | *[To be filled]* |
| **Shoulder Pitch** | $60.0^\circ$ | *[To be filled]* | *[To be filled]* | *[To be filled]* |
| **Elbow Pitch** | $110.0^\circ$ | *[To be filled]* | *[To be filled]* | *[To be filled]* |

---

### Experiment 2: End-Effector Repeatability
*   **Objective:** Determine the spatial positioning repeatability of the end-effector tip.
*   **Methodology:** Secure a fine-tip pen or laser pointer to the gripper end-effector. Tape a sheet of millimeter graph paper to the table surface within the arm's workspace. Command the arm to cycle to Target Pose B $[X=200, Y=0, Z=150]\text{ mm}$ 20 times. For each cycle, mark the resting point on the paper. Measure the Cartesian offsets ($X_i$, $Y_i$) of the marks from the target center.
*   **Data File:** `Experiments/data/ee_repeatability.csv`

#### Table II: End-Effector Precision Metrics
| Parameter Metric | Value (mm) | Description / Equation |
| :--- | :---: | :--- |
| **Target Coordinates $[X, Y, Z]$** | $[200.0, 0.0, 150.0]$ | Ideal task-space position |
| **Mean Cartesian Error ($\bar{E}$)** | *[To be filled]* | $\bar{E} = \frac{1}{N}\sum\sqrt{(x_i - x_t)^2 + (y_i - y_t)^2}$ |
| **Standard Deviation ($\sigma_E$)** | *[To be filled]* | Dispersion of positional coordinates |
| **Max Cartesian Error ($E_{\max}$)** | *[To be filled]* | Greatest observed single-run deflection |
| **ISO 9283 Repeatability ($R$)** | *[To be filled]* | $R = \bar{E} + 3\sigma_E$ (99.7% confidence boundary) |

---

### Experiment 3: Communication Latency
*   **Objective:** Characterize UART transmission times and control loop timing.
*   **Methodology:** Execute the automated latency test script. This measures serialization and write flushing times over the serial port.
*   **Results Source:** Output of `run_latency_test.py`

#### Table III: Communication Interface Latency Profile
| Parameter | Measured Delay (ms) | Description |
| :--- | :---: | :--- |
| **Minimum Serialization Delay** | *[To be filled]* | Best-case transfer time |
| **Maximum Serialization Delay** | *[To be filled]* | Worst-case transfer time (including OS jitter) |
| **Average Latency (Tx + Flush)** | *[To be filled]* | Mean duration of packet transmission |
| **Jitter (Std. Deviation)** | *[To be filled]* | Consistency of the communications link |

---

### Experiment 4: Joint Motion Accuracy
*   **Objective:** Evaluate joint scaling errors and servo linear tracking accuracy.
*   **Methodology:** Command each joint individually to specific angles in steps of $15^\circ$ or $30^\circ$. Measure the actual physical angle of the joint relative to the link coordinate axis.
*   **Data File:** `Experiments/data/motion_accuracy.csv`

#### Table IV: Commanded vs. Measured Angular Accuracy
| Joint Name | Commanded Input (°) | Measured Position (°) | Absolute Error (°) | Error Percentage (%) |
| :--- | :---: | :---: | :---: | :---: |
| **Base** | $0.0^\circ$ | *[To be filled]* | *[To be filled]* | *[To be filled]* |
| | $90.0^\circ$ | *[To be filled]* | *[To be filled]* | *[To be filled]* |
| | $180.0^\circ$ | *[To be filled]* | *[To be filled]* | *[To be filled]* |
| **Shoulder** | $0.0^\circ$ | *[To be filled]* | *[To be filled]* | *[To be filled]* |
| | $45.0^\circ$ | *[To be filled]* | *[To be filled]* | *[To be filled]* |
| | $90.0^\circ$ | *[To be filled]* | *[To be filled]* | *[To be filled]* |
| **Elbow** | $0.0^\circ$ | *[To be filled]* | *[To be filled]* | *[To be filled]* |
| | $90.0^\circ$ | *[To be filled]* | *[To be filled]* | *[To be filled]* |
| | $180.0^\circ$ | *[To be filled]* | *[To be filled]* | *[To be filled]* |

---

### Experiment 5: Payload Limits
*   **Objective:** Define the payload boundaries and structural stability.
*   **Methodology:** Move the arm to maximum horizontal reach extension ($X \approx 250\text{ mm}$, $Z=100\text{ mm}$). Mount incrementally heavier weights to the gripper (e.g., $20\text{g}$, $50\text{g}$, $100\text{g}$, etc.). Observe if the joint servos stall, vibrate, sag, or maintain position.
*   **Data File:** `Experiments/data/payload_test.csv`

#### Table V: Payload Stability Matrix
| Payload Weight (g) | Stability Status (Stable / Jitter / Stall) | Physical Remarks / Observations |
| :---: | :---: | :--- |
| $0\text{ g}$ | *[To be filled]* | baseline empty gripper |
| $20\text{ g}$ | *[To be filled]* | |
| $50\text{ g}$ | *[To be filled]* | |
| $100\text{ g}$ | *[To be filled]* | |
| $150\text{ g}$ | *[To be filled]* | |
| $200\text{ g}$ | *[To be filled]* | |
| $250\text{ g}$ | *[To be filled]* | |
