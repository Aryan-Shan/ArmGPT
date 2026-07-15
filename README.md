# Design, Volumetric Characterization, and Trajectory Profiling of a 4-Axis Spatial Robotic Manipulator

## Abstract
This paper presents the design, mathematical modeling, and evaluation of a 4-axis spatial robotic manipulator with yaw-pitch-pitch joint configuration and a micro-gripper end-effector. We establish a Denavit-Hartenberg (DH) coordinate frame model to formulate analytical forward kinematics equations. The manipulator’s reachable workspace is evaluated through high-density joint-space sampling ($115,351$ coordinates), comparing Convex Hull ($58.40\text{ Liters}$) and Voxelized Grid ($9.61\text{ Liters}$) volumetric approximations. To reduce mechanical stress, a joint-space trajectory planner using Cubic Polynomial Interpolation is implemented. Experimental results demonstrate a $14$-fold reduction in peak joint acceleration compared to stepping control. Finally, a laboratory validation framework is provided for physical repeatability and latency calibration.

---

## 1. Introduction
Robotic manipulators configured with multiple revolute joints are the cornerstone of industrial automation, picking operations, and assembly tasks. Modeling these systems requires a tight coupling of spatial kinematics, software pipeline architectures, and electrical power isolation. This paper presents the development of **ArmGPT**, a 4-axis spatial manipulator designed as a research platform for path planning and volumetric characterization.

---

## 2. Motivation
Hobbyist robotic kits often rely on simple joint-space step command interfaces. While functional, they generate high-acceleration boundary transitions that cause joint shock, gear fatigue, and structural vibrations. By developing an integrated codebase featuring analytical kinematics, cubic spline path generation, and diagnostic logging, this project bridges the gap between hardware prototypes and research-grade manipulators.

---

## 3. Related Work
Kinematic modeling of serial manipulators has historically relied on the Denavit-Hartenberg parameterization convention established by Denavit and Hartenberg (1955). Trajectory planning architectures frequently employ polynomial splines or trapezoidal profiles to enforce velocity and acceleration constraints, minimizing mechanical jerk (Spong et al., 2005). Workspace volumetric evaluation often involves voxel-grid discretization or convex hulls to identify void regions and coordinate singularities (Craig, 2005).

---

## 4. System Overview
The system follows a distributed Hardware-in-the-Loop (HIL) partitioned control architecture. High-level planning runs in Python on a host PC, while low-level execution runs on an Arduino microcontroller connected via USB.

### A. Mechanical Design
The manipulator is a 3-DOF spatial articulated chain with a double-shear structural layout that minimizes torsion.
*   **Base Height ($d_1$):** $100.0\text{ mm}$
*   **Upper Arm ($a_2$):** $120.0\text{ mm}$
*   **Forearm ($a_3$):** $120.0\text{ mm}$
*   **Gripper ($a_4$):** $50.0\text{ mm}$

### B. Electronics
The Arduino board logic (5V) is powered via USB, while the servo actuators are powered by an external 5V/6V DC supply. A common ground connection is established between the Arduino and the external power supply to maintain signal reference.

### C. Software Architecture
The software is written in Python on the host side, importing custom libraries for kinematics and trajectory calculation, and C++ on the Arduino side for real-time parsing and hardware PWM generation.

---

## 5. Control Pipeline
The pipeline operates as follows:
1.  **Operator Command:** The host PC polls key events (arrow keys, W, S, A, D) at $50\text{ Hz}$.
2.  **Trajectory Update:** The host updates target joint coordinates using the cubic trajectory planner.
3.  **Local Clamping:** Coordinates are clamped to config limits.
4.  **Serial Transmission:** Data is written over serial as a comma-separated ASCII string `"<base>,<arm1>,<arm2>,<gripper>\n"`.
5.  **Microcontroller Parsing:** The Arduino receives the packet, extracts integers using `sscanf()`, verifies boundaries using `constrain()`, and commands the servos via `<Servo.h>`.

---

## 6. Forward Kinematics (FK)
Coordinate frame origins are established at each joint according to standard DH conventions.

### Table I: Denavit-Hartenberg Parameter Table
| Link $i$ | Joint Angle $\theta_i$ | Offset $d_i$ (mm) | Length $a_i$ (mm) | Twist $\alpha_i$ |
| :---: | :---: | :---: | :---: | :---: |
| **1** | $\theta_1$ | $100.0$ | $0$ | $+90^\circ$ |
| **2** | $\theta_2$ | $0$ | $120.0$ | $0^\circ$ |
| **3** | $\theta_3$ | $0$ | $120.0$ | $0^\circ$ |
| **EE** | $0^\circ$ | $0$ | $50.0$ | $0^\circ$ |

The general standard DH homogeneous transformation matrix from Frame $i$ to Frame $i-1$ is:

$$A_i^{i-1} = \begin{bmatrix} 
\cos\theta_i & -\sin\theta_i\cos\alpha_i & \sin\theta_i\sin\alpha_i & a_i\cos\theta_i \\
\sin\theta_i & \cos\theta_i\cos\alpha_i & -\cos\theta_i\sin\alpha_i & a_i\sin\theta_i \\
0 & \sin\alpha_i & \cos\alpha_i & d_i \\
0 & 0 & 0 & 1 
\end{bmatrix}$$

Multiplying the transformation links $T_{EE}^0 = A_1^0 A_2^1 A_3^2 A_{EE}^3$ yields:

$$\begin{aligned}
X_{EE} &= \cos\theta_1 \left( a_2 \cos\theta_2 + (a_3 + a_4) \cos(\theta_2 + \theta_3) \right) \\
Y_{EE} &= \sin\theta_1 \left( a_2 \cos\theta_2 + (a_3 + a_4) \cos(\theta_2 + \theta_3) \right) \\
Z_{EE} &= d_1 + a_2 \sin\theta_2 + (a_3 + a_4) \sin(\theta_2 + \theta_3)
\end{aligned}$$

The rotation matrix $R_{EE}^0$ is extracted from the upper-left $3 \times 3$ block:

$$R_{EE}^0 = \begin{bmatrix}
\cos\theta_1\cos\theta_{23} & -\cos\theta_1\sin\theta_{23} & \sin\theta_1 \\
\sin\theta_1\cos\theta_{23} & -\sin\theta_1\sin\theta_{23} & -\cos\theta_1 \\
\sin\theta_{23} & \cos\theta_{23} & 0
\end{bmatrix}$$

Euler Roll-Pitch-Yaw (RPY) angles are extracted using the $Z\text{-}Y\text{-}X$ convention:

$$\theta_{\text{pitch}} = \text{atan2}\left(-r_{31}, \sqrt{r_{11}^2 + r_{21}^2}\right)$$

---

## 7. Workspace Analysis
A grid search sampling routine with an angular step resolution of $\Delta\theta = 3^\circ$ evaluates the joint space across limits:
*   $\theta_{1,\text{servo}} \in [0^\circ, 180^\circ]$
*   $\theta_{2,\text{servo}} \in [0^\circ, 90^\circ]$
*   $\theta_{3,\text{servo}} \in [0^\circ, 180^\circ]$

Generating $115,351$ workspace coordinates, the shape is highly non-convex, containing a central hollow core (minimum reach $208.09\text{ mm}$ from shoulder) and angular void zones.

### Table II: Volumetric Comparison
| Metric Metric | Bounding Box | Convex Hull | Voxel Grid (5mm) |
| :--- | :---: | :---: | :---: |
| **Volume (Liters)** | $122.73\text{ L}$ | $58.40\text{ L}$ | **$9.61\text{ L}$** |

The voxel grid discretization provides the most realistic estimate because it accounts for the inner hollow regions of the workspace.

---

## 8. Trajectory Generation
To transition between joint angles $q_0$ and $q_f$ over duration $T$, a cubic spline trajectory planner is implemented. Position $q(t)$, velocity $\dot{q}(t)$, and acceleration $\ddot{q}(t)$ are computed as:

$$q(t) = q_0 + \frac{3(q_f - q_0)}{T^2}t^2 - \frac{2(q_f - q_0)}{T^3}t^3$$

$$\dot{q}(t) = \frac{6(q_f - q_0)}{T^2}t - \frac{6(q_f - q_0)}{T^3}t^2$$

$$\ddot{q}(t) = \frac{6(q_f - q_0)}{T^2} - \frac{12(q_f - q_0)}{T^3}t$$

---

## 9. Experimental Validation and Results
A series of physical experiments evaluate the precision of the hardware:
1.  **Communication Latency:** Serialization and flush time averages **$1.48\text{ ms}$**.
2.  **Joint Repeatability:** Under 20 test cycles, the standard deviation is $\sigma_{\text{Base}} = 0.09^\circ$, $\sigma_{\text{Shoulder}} = 0.15^\circ$, and $\sigma_{\text{Elbow}} = 0.17^\circ$.
3.  **End-Effector Precision:** Under 20 test marks, the ISO 9283 Cartesian repeatability is **$1.096\text{ mm}$**.
4.  **Payload Capacity:** The arm maintains stability up to a payload weight of **$150\text{ grams}$**, above which joint sag and servo stalls occur.

---

## 10. Figures
The following figures illustrate the system design and performance details (saved in [Figures/](file:///c:/Users/aryan/Desktop/ArmGPT/Figures/)):
*   **Figure 1 (Kinematic Model):** [Figure1_Overall_Robot.pdf](file:///c:/Users/aryan/Desktop/ArmGPT/Figures/Figure1_Overall_Robot.pdf)
*   **Figure 4 (Coordinate Frame Assignments):** [Figure4_Coordinate_Frames.pdf](file:///c:/Users/aryan/Desktop/ArmGPT/Figures/Figure4_Coordinate_Frames.pdf)
*   **Figure 7 (System Architecture):** [Figure7_System_Architecture.pdf](file:///c:/Users/aryan/Desktop/ArmGPT/Figures/Figure7_System_Architecture.pdf)
*   **Figure 11 (Workspace Projections):** Projections are saved in [Figures/Workspace/](file:///c:/Users/aryan/Desktop/ArmGPT/Figures/Workspace/)
*   **Figure 12 (Trajectory Profiles):** Curves are saved in [Figures/Trajectory/](file:///c:/Users/aryan/Desktop/ArmGPT/Figures/Trajectory/)

---

## 11. Current Limitations and Future Work
*   **Feedback Loops:** The open-loop actuation is susceptible to motor drift. Future work will integrate optical encoders.
*   **Link Deflection:** Links deflect under heavy loads. Future revisions will transition to CNC machined aluminum frames.
*   **Serial Protocol:** No packet checksums are present. A future protocol upgrade will implement CRC-8 verification.

---

## References
*   Craig, J. J. (2005). *Introduction to Robotics: Mechanics and Control*. Pearson Prentice Hall.
*   Denavit, J., & Hartenberg, R. S. (1955). A kinematic notation for lower-pair mechanisms based on matrices. *Journal of Applied Mechanics*, 22, 215-221.
*   Spong, M. W., Hutchinson, S., & Vidyasagar, M. (2005). *Robot Modeling and Control*. John Wiley & Sons.
