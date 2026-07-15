# Repository Audit Report: ArmGPT

This document presents a complete software and structural audit of the ArmGPT repository prior to restructuring. The issues identified are ranked by severity: **Critical**, **High**, **Medium**, and **Low**.

---

## I. Summary of Findings

The codebase exhibits solid core functionality with a mathematically verified kinematics library and a functioning teleoperation program. However, several software engineering gaps exist:
1.  **Dependency Gaps:** A lack of configured dependencies in `requirements.txt` will cause import errors for new users.
2.  **Hardcoded System Configuration:** Hardcoded Windows-specific port configs (`COM6`) restrict cross-platform compatibility.
3.  **Code Structure Gaps:** Several empty stub files (e.g. `keyboard_controller.py`, `docs/servo_limits.md`) constitute dead or incomplete code blocks.
4.  **Inconsistent Directory Layout:** Relocating test suites and firmware folders into standard root-level directories is necessary to align with typical research repository templates.

---

## II. Audit Log & Severity Rankings

### 1. High Severity Issues

#### Issue H-1: Empty Dependency Configuration
*   **File:** [requirements.txt](file:///c:/Users/aryan/Desktop/ArmGPT/requirements.txt)
*   **Description:** The file is completely empty. The host-side scripts require `pyserial`, `keyboard`, `numpy`, `matplotlib`, and `scipy`.
*   **Impact:** A fresh repository clone will fail to run.
*   **Remediation:** Populate `requirements.txt` with exact versioned dependencies.

#### Issue H-2: Hardcoded COM Port Configuration
*   **File:** [main.py](file:///c:/Users/aryan/Desktop/ArmGPT/python/main.py#L8)
*   **Description:** The serial communication class is instantiated with a hardcoded port string `"COM6"`.
*   **Impact:** If the microcontroller is assigned a different port, or if the script is run on Linux/macOS, it will crash.
*   **Remediation:** Introduce a serial port auto-discovery script or catch connection failures gracefully.

---

### 2. Medium Severity Issues

#### Issue M-1: Dead Code Stub Files
*   **Files:** [keyboard_controller.py](file:///c:/Users/aryan/Desktop/ArmGPT/python/keyboard_controller.py) and [servo_limits.md](file:///c:/Users/aryan/Desktop/ArmGPT/docs/servo_limits.md)
*   **Description:** Both files contain zero bytes of content. They act as stubs but are completely unused.
*   **Impact:** Redundant file footprint, confusing for secondary developers.
*   **Remediation:** Delete `docs/servo_limits.md` (to be superseded by the unified engineering documentation library) and delete or refactor `keyboard_controller.py`.

#### Issue M-2: Missing Port Connection Safety Guards
*   **File:** [main.py](file:///c:/Users/aryan/Desktop/ArmGPT/python/main.py#L8)
*   **Description:** The script initializes the serial channel without checking for connection availability, leading to raw traceback dumps on launch.
*   **Impact:** Poor user experience and diagnostic friction.
*   **Remediation:** Wrap serial initialization in a try-except block and print clear troubleshooting guidelines.

---

### 3. Low Severity Issues

#### Issue L-1: Inconsistent Naming in Firmware
*   **File:** [robot_arm.ino](file:///c:/Users/aryan/Desktop/ArmGPT/arduino/robot_arm/robot_arm.ino)
*   **Description:** Variable declarations mix formats: `baseServo` (camelCase) is mixed with `basePos` (camelCase) and `b, a1, a2, g` (abbreviated inputs).
*   **Impact:** Poor code readability.
*   **Remediation:** Standardize naming conventions and document local variables.

#### Issue L-2: Layout Inconsistencies
*   **Description:** Tests are hidden inside `python/tests` rather than in a root `tests/` folder. Firmware is inside `arduino/` rather than a standard `firmware/` folder.
*   **Impact:** Friction in standard CI/CD configurations.
*   **Remediation:** Perform a complete folder restructure in the next phase.

---

## III. Action Plan for Remediation
The above issues will be resolved in Phase 2:
1.  **Populate requirements.txt:** List all required host libraries.
2.  **Remove Empty Stubs:** Safely delete unused empty files.
3.  **Restructure Folders:** Move files to their final standard directories.
4.  **Add Serial Try-Except Guard:** Update `main.py` initialization to prevent raw crashes.
5.  **Refactor Naming:** Standardize variables where applicable without altering the kinematics logic.
