# Robotic Arm Technical Specifications Sheet

This document compiles the formal system engineering parameters, actuator details, computational boundaries, and physical properties of the 4-axis spatial robotic manipulator.

---

## I. Technical Specifications Profile

| Specification Parameter | Technical Detail | Engineering Units / Remarks |
| :--- | :--- | :--- |
| **Manipulator Architecture** | Articulated Anthropomorphic (3R) | Yaw-Pitch-Pitch spatial chain + Gripper |
| **Degrees of Freedom (DOF)** | 3 active positioning + 1 clamping | 3 spatial axes, 1 end-effector grasp |
| **Active Joints** | Revolute (Hinge) | Rotary joints |
| **Base Elevation Height ($d_1$)** | $100.0\text{ mm}$ | Ground surface to shoulder joint |
| **Upper Arm Link Length ($a_2$)** | $120.0\text{ mm}$ | Hinge-to-hinge distance |
| **Forearm Link Length ($a_3$)** | $120.0\text{ mm}$ | Hinge-to-wrist distance |
| **End-Effector Length ($a_4$)** | $50.0\text{ mm}$ | Wrist to gripper fingertips center |
| **Total Kinematic Reach** | $290.00\text{ mm}$ | Shoulder center to gripper tips |
| **Peak Vertical Reach ($Z_{\max}$)** | $390.00\text{ mm}$ | Fully extended pointing upwards |
| **Lowest Vertical Reach ($Z_{\min}$)** | $-70.00\text{ mm}$ | Swings below the base mounting plane |
| **Workspace Volume (Voxel)** | **$9.6070\text{ Liters}$** | Estimated using 5mm grid discretization |
| **Workspace Volume (Convex)** | $58.3997\text{ Liters}$ | Enclosing Convex Hull volume boundary |
| **Control Frequency** | $50\text{ Hz}$ ($20\text{ ms}$ loop delay) | Synchronized command updates |
| **Communications Protocol** | Serial UART over USB | ASCII CSV format, 115200 Baud |

---

## II. Actuator Characteristics

### 1. Primary Joints (Base, Shoulder, Elbow)
*   **Model:** TowerPro MG996R High-Torque Servo
*   **Actuator Type:** Analog RC Servo (PWM position control)
*   **Gear Train:** Metal gears (copper/steel)
*   **Operating Voltage:** $4.8\text{ V}$ to $7.2\text{ V}$ DC
*   **Stall Torque:**
    *   $9.4\text{ kg}\cdot\text{cm}$ at $4.8\text{ V}$
    *   $11.0\text{ kg}\cdot\text{cm}$ at $6.0\text{ V}$
*   **Operating Speed:**
    *   $0.19\text{ sec}/60^\circ$ at $4.8\text{ V}$
    *   $0.15\text{ sec}/60^\circ$ at $6.0\text{ V}$
*   **Weight:** $55\text{ g}$
*   **Dead Band Width:** $5\text{ }\mu\text{s}$

### 2. End-Effector Joint (Gripper)
*   **Model:** TowerPro SG90 Micro Servo
*   **Actuator Type:** Analog RC Servo
*   **Gear Train:** Nylon / Plastic
*   **Operating Voltage:** $4.8\text{ V}$ DC
*   **Stall Torque:** $1.8\text{ kg}\cdot\text{cm}$ at $4.8\text{ V}$
*   **Operating Speed:** $0.12\text{ sec}/60^\circ$ at $4.8\text{ V}$
*   **Weight:** $9\text{ g}$

---

## III. Software and Controller Architecture
*   **Microcontroller Board:** Arduino Uno / Nano (ATmega328P chip, 8-bit AVR, 16MHz clock speed)
*   **Low-Level Interrupts:** Dedicated `<Servo.h>` interrupt service routines driving 50Hz PWM signals (pins 9, 10, 11, 8)
*   **High-Level Host Environment:** Python 3.12 executing asynchronous-like keyboard UI loop
*   **Kinematics Library:** Analytical Denavit-Hartenberg (DH) homogeneous solver
*   **Trajectory Interpolation:** Analytical Joint-Space Cubic Polynomial planner

---

## IV. Known System Limitations

1.  **Open-Loop Actuation:** The system relies on command position tracking. There is no encoder/potentiometer feedback loop from the servos to the Python host to correct for joint load errors or friction backlash.
2.  **Payload Threshold:** Instability (joint vibration, link sag, and servo stall) occurs when the payload mass at full horizontal extension ($250\text{ mm}$) exceeds **$150\text{ grams}$**.
3.  **Communication Framing Gaps:** The ASCII serial framing does not implement cyclic error check sums (CRC-8/16). Communication channel noise could lead to parsing slips, which are blocked only by Arduino-level safety constraints.
4.  **Table Interface Safety:** Because the minimum physical reach height is $Z_{\min} = -70\text{ mm}$, table surface collisions occur unless the base mounting flange is elevated by at least $75\text{ mm}$ using a riser stand.
