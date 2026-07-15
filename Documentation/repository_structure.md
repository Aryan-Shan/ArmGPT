# Repository Structure Reference Manual

## I. Purpose
The purpose of this document is to map and describe the structural organization of the **ArmGPT** repository. It lists the files, directories, and configuration settings, ensuring compliance with professional research codebase standards.

---

## II. Theory
A well-organized codebase is essential for reproducible robotics research. Separating **firmware**, **host software**, **CAD specifications**, **electrical schematics**, **experimental testing suites**, and **verification tests** into clean, top-level directories:
*   Minimizes configuration friction.
*   Enables automated testing configurations.
*   Enables smooth collaboration and review by academic evaluators.

---

## III. Detailed Layout Mapping

The repository structure is organized as follows:

```
ArmGPT/
├── README.md                     # Condensed IEEE paper-style project document
├── LICENSE                       # MIT License file
├── requirements.txt              # Versioned Python dependencies listing
├── CHANGELOG.md                  # Milestone and version evolution log
├── CONTRIBUTING.md               # Code standards, formatting, and branch guide
│
├── firmware/                     # Microcontroller source code
│   └── robot_arm/
│       └── robot_arm.ino         # Arduino sketch (PWM drivers & parsing)
│
├── python/                       # Host controller modules
│   ├── config.py                 # Servo limits, link dimensions config
│   ├── main.py                   # Keyboard teleoperation UI & loop
│   ├── serial_controller.py      # RobotSerial communication helper
│   ├── kinematics/               # Analytical robotics package
│   │   ├── __init__.py           # Package exports init
│   │   ├── fk.py                 # Denavit-Hartenberg kinematics solver
│   │   └── trajectory.py         # Cubic spline path interpolator
│   └── scripts/                  # Figure generation utilities
│       ├── generate_figures.py   # Renders Figures 1-10, 13 (SVG/PNG/PDF)
│       └── generate_cad_drawings.py # Renders dimensioned link drawing sheets
│
├── CAD/                          # Mechanical drawings and bills
│   ├── .gitkeep
│   ├── cad_specifications.md     # Fasteners list, mechanical BOM & printing specs
│   ├── Drawing1_Base_Riser.pdf   # Base dimensioned drawing (and PNG, SVG)
│   ├── Drawing2_Upper_Arm.pdf    # Upper Arm dimensioned drawing (and PNG, SVG)
│   ├── Drawing3_Forearm.pdf      # Forearm dimensioned drawing (and PNG, SVG)
│   └── Drawing4_Gripper.pdf      # Gripper claw dimensioned drawing (and PNG, SVG)
│
├── Figures/                      # Publication figures directory
│   ├── .gitkeep
│   ├── Figure1_Overall_Robot.pdf # (and PNG, SVG)
│   ├── Figure2_Mechanical_Architecture.pdf # (and PNG, SVG)
│   ├── Figure3_Joint_Numbering.pdf # (and PNG, SVG)
│   ├── Figure4_Coordinate_Frames.pdf # (and PNG, SVG)
│   ├── Figure5_DH_Parameter_Assignment.pdf # (and PNG, SVG)
│   ├── Figure6_Kinematic_Chain.pdf # (and PNG, SVG)
│   ├── Figure7_System_Architecture.pdf # (and PNG, SVG)
│   ├── Figure8_Control_Pipeline.pdf # (and PNG, SVG)
│   ├── Figure9_Software_Architecture.pdf # (and PNG, SVG)
│   ├── Figure10_Serial_Communication.pdf # (and PNG, SVG)
│   ├── Figure13_Experimental_Workflow.pdf # (and PNG, SVG)
│   ├── Workspace/                # Point cloud projection figures (Fig 11)
│   │   ├── isometric_view.png    # (and SVG, PDF)
│   │   ├── top_view.png          # (and SVG, PDF)
│   │   ├── front_view.png        # (and SVG, PDF)
│   │   └── side_view.png         # (and SVG, PDF)
│   └── Trajectory/               # Trajectory comparison curves (Fig 12)
│       └── trajectory_comparison.png # (and SVG, PDF)
│
├── Electronics/                  # Wiring and circuit documentation
│   └── .gitkeep
│
├── Experiments/                  # Calibration and evaluation package
│   ├── README.md                 # Setup guide and instructions
│   ├── run_latency_test.py       # Serial RTT latency logger
│   ├── run_movement_routine.py   # Arm swing automation for testing
│   ├── process_experiments.py    # Statistical data processor & plotter
│   └── data/                     # Raw CSV templates
│       ├── joint_repeatability.csv
│       ├── ee_repeatability.csv
│       ├── motion_accuracy.csv
│       └── payload_test.csv
│
├── Simulation/                   # Kinematics simulator holder
│   └── .gitkeep
│
├── Videos/                       # Holder for demo runs
│   └── .gitkeep
│
├── Documentation/                # Technical manuals library
│   ├── repository_audit.md       # Audit and rank logs
│   ├── system_architecture.md    # Overall system overview
│   ├── mechanical_design.md      # Link shapes and forces manual
│   ├── electronics.md            # Wiring, pins and ground config
│   ├── software_architecture.md  # Class hierarchies and event loops
│   ├── serial_protocol.md        # UART bytes structures and delays
│   ├── hardware_specifications.md # Specifications sheet table
│   ├── forward_kinematics.md     # DH formulas reference manual
│   ├── workspace_analysis.md     # Points sampling & volumetric characterization
│   ├── trajectory_generation.md  # Cubic spline path profiling manual
│   ├── experimental_validation.md # Experimental calibration logs
│   └── repository_structure.md   # This folder layout documentation
│
├── tests/                        # Validation test suite
│   └── test_fk.py                # Kinematics unit tests
│
└── assets/                       # Common shared assets folder
    └── .gitkeep
```

---

## IV. Results
*   **Logical Partitioning:** Decoupling files by type makes finding code files fast.
*   **Navigability:** Clear standard folder names make the repository structure easily readable.

---

## V. Limitations
1.  **Dynamic Path Additions:** Because scripts inside `Experiments/` and `python/scripts/` import modules from parent directories, moving these files to other folders requires modifying the `sys.path` insertion lines.
2.  **Tracking Empty Diffs:** Standard Git configurations ignore empty folders, requiring `.gitkeep` placeholders to track the structure.

---

## VI. Future Work
1.  **Automated Dependency Checks:** Implement a pre-commit Git hook that scans `requirements.txt` to verify all imports are listed.
2.  **Sphinx API Documentation:** Integrate Sphinx to dynamically compile the C++ firmware and Python code headers into a unified HTML doc site.
