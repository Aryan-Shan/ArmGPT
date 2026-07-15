# Experimental Evaluation Framework and Replicability Guide

This directory contains the testing suite, data templates, and processing scripts used to evaluate the positioning repeatability, tracking accuracy, payload limits, and communication latency of the 4-axis robotic arm.

---

## I. Folder Contents

```
Experiments/
├── README.md                     # This documentation guide
├── run_latency_test.py           # Auto-logs serialization/communication latency
├── run_movement_routine.py       # Loop command script for repeatability markings
├── process_experiments.py        # Compiles statistics and renders plots
└── data/                         # CSV measurement files (edit these)
    ├── joint_repeatability.csv   # 20-run angular measurements
    ├── ee_repeatability.csv      # 20-run Cartesian coordinate measurements
    ├── motion_accuracy.csv       # target vs. measured joint positions
    └── payload_test.csv          # weight capacity logs
```

The data processing script renders visual charts and outputs summaries in:
*   **Plots:** [Figures/Experiments/](file:///c:/Users/aryan/Desktop/ArmGPT/Figures/Experiments/)
*   **Engineering Report:** [experimental_validation.md](file:///c:/Users/aryan/Desktop/ArmGPT/Documentation/experimental_validation.md)

---

## II. Lab Equipment Needed
1.  **Grid Paper:** 1 sheet of $1\text{ mm}$ grid graph paper taped to the table surface.
2.  **Pointer:** A fine-point pen, marker, or laser pointer secured to the end-effector.
3.  **Measurement Tools:** A digital protractor/inclinometer (accuracy $\le 0.1^\circ$) or a calibrated IMU.
4.  **Weights:** A set of calibration weights ($20\text{g}$, $50\text{g}$, $100\text{g}$, $150\text{g}$, $200\text{g}$, $250\text{g}$).

---

## III. Step-by-Step Test Procedures

### Test 1: Joint Repeatability
1.  Initialize the robot serial connection.
2.  Run the repeatability routine:
    ```powershell
    python Experiments/run_movement_routine.py COM6
    ```
3.  The arm will cycle between Pose A and Pose B 20 times. 
4.  At Pose B, measure the actual angle of the Base, Shoulder, and Elbow joints using the inclinometer.
5.  Record the values inside `data/joint_repeatability.csv` in the `measured_deg` column.

### Test 2: End-Effector Repeatability
1.  Tape the graph paper on the table under the target workspace zone.
2.  Align the end-effector pen pointer with the paper surface.
3.  Run the repeatability routine (`run_movement_routine.py`).
4.  Each time the arm stops at Pose B, mark the pen location on the paper and label it with the cycle index.
5.  After 20 cycles, measure the coordinate offsets ($X$, $Y$ in mm) from the target origin.
6.  Write these coordinates inside `data/ee_repeatability.csv` in the `measured_x` and `measured_y` columns.

### Test 3: Communication Latency
1.  Connect the microcontroller.
2.  Execute the automated latency scanner:
    ```powershell
    python Experiments/run_latency_test.py COM6
    ```
3.  The script will send 100 packets and display RTT latency stats directly in the console. Copy these parameters into [experimental_validation.md](file:///c:/Users/aryan/Desktop/ArmGPT/Documentation/experimental_validation.md).

### Test 4: Joint Motion Accuracy
1.  Command each joint individually to specific angles in steps ($0^\circ, 30^\circ, 60^\circ, 90^\circ...$).
2.  Measure the actual link angle physically.
3.  Write these coordinates inside `data/motion_accuracy.csv` in the `measured_deg` column.

### Test 5: Payload Stability
1.  Command the arm to maximum extension.
2.  Hang incremental weights from the gripper.
3.  Observe joint motor behavior. Write "Stable", "Slight Jitter", or "Stall / Sag" in the `stability_status` column of `data/payload_test.csv`.

---

## IV. Compiling Statistics and Plots
Once the CSV files in `data/` are updated:
1.  Execute the processor script:
    ```powershell
    python Experiments/process_experiments.py
    ```
2.  The script will verify the metrics, print out summary statistics, and generate:
    *   `Figures/Experiments/joint_repeatability_distribution.png` (deviation histograms)
    *   `Figures/Experiments/ee_scatter_plot.png` (position error scatter plot)

*To test the pipeline when no physical hardware is connected, run with the demonstration flag:*
```powershell
python Experiments/process_experiments.py --demo
```
This generates synthetic calibration datasets and validates the math modules.
