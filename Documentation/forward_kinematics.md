# Analytical Forward Kinematics (FK) Documentation

This document provides the mathematical model and coordinate frame assignments for the 4-axis robotic arm using the standard **Denavit-Hartenberg (DH) Convention**.

---

## 1. Robot Configuration and Coordinate System
The manipulator is a **3-DOF spatial revolute manipulator (3R)** plus a gripper end-effector offset. The three active degrees of freedom are:
1.  **Base Rotation (Yaw):** Joint 1 rotates about the vertical axis ($Z_0$).
2.  **Shoulder Joint (Pitch):** Joint 2 rotates about a horizontal axis ($Z_1$), pitching the upper arm.
3.  **Elbow Joint (Pitch):** Joint 3 rotates about a horizontal axis ($Z_2$) parallel to the shoulder joint, pitching the forearm.
4.  **Gripper Offset:** The gripper does not introduce a spatial degree of freedom for positioning; it acts as a rigid extension along the forearm link (Link 3).

---

## 2. Denavit-Hartenberg (DH) Model

### DH Parameter Definitions
According to the standard DH convention, each link is defined by four parameters:
*   $\theta_i$ (Joint Angle): Rotation about $Z_{i-1}$ from $X_{i-1}$ to $X_i$.
*   $d_i$ (Link Offset): Distance along $Z_{i-1}$ from the origin $O_{i-1}$ to the intersection of the common normal with $Z_{i-1}$.
*   $a_i$ (Link Length): Distance along the common normal $X_i$ from $Z_{i-1}$ to $Z_i$.
*   $\alpha_i$ (Link Twist): Rotation about $X_i$ from $Z_{i-1}$ to $Z_i$.

### Frame Assignments
*   **Frame 0 (Base):** Centered at the base of the robot. $Z_0$ points vertically upwards. $X_0$ points forward.
*   **Frame 1 (Shoulder):** Located at the intersection of the base vertical axis $Z_0$ and the shoulder pitch axis $Z_1$. $Z_1$ is horizontal.
*   **Frame 2 (Elbow):** Located at the elbow pitch joint. $Z_2$ is horizontal and parallel to $Z_1$. $X_2$ points along the upper arm link.
*   **Frame 3 (Wrist/Forearm End):** Located at the end of the forearm link. $Z_3$ is parallel to $Z_2$.
*   **Frame EE (End-Effector):** Located at the tip of the gripper fingers.

### DH Table

| Link $i$ | Joint Variable | $\theta_i$ | $d_i$ (Offset) | $a_i$ (Length) | $\alpha_i$ (Twist) | Description |
| :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **1** | Base Yaw | $\theta_1$ | $d_1$ (`LINK_BASE_HEIGHT`) | $0$ | $+90^\circ$ | Base rotation |
| **2** | Shoulder Pitch | $\theta_2$ | $0$ | $a_2$ (`LINK_UPPER_ARM`) | $0^\circ$ | Upper arm length |
| **3** | Elbow Pitch | $\theta_3$ | $0$ | $a_3$ (`LINK_FOREARM`) | $0^\circ$ | Forearm length |
| **EE** | Fixed | $0^\circ$ | $0$ | $a_4$ (`LINK_GRIPPER`) | $0^\circ$ | Gripper tip offset |

---

## 3. Homogeneous Transformation Matrices

The general standard DH homogeneous transformation matrix from Frame $i$ to Frame $i-1$ is:

$$A_i^{i-1} = \text{Rot}_{z,\theta_i} \text{Trans}_{z,d_i} \text{Trans}_{x,a_i} \text{Rot}_{x,\alpha_i}$$

$$A_i^{i-1} = \begin{bmatrix} 
\cos\theta_i & -\sin\theta_i\cos\alpha_i & \sin\theta_i\sin\alpha_i & a_i\cos\theta_i \\
\sin\theta_i & \cos\theta_i\cos\alpha_i & -\cos\theta_i\sin\alpha_i & a_i\sin\theta_i \\
0 & \sin\alpha_i & \cos\alpha_i & d_i \\
0 & 0 & 0 & 1 
\end{bmatrix}$$

Substituting our DH parameters:

### Link 1 Transformation Matrix ($\alpha_1 = 90^\circ$, $a_1 = 0$)
$$A_1^0 = \begin{bmatrix}
\cos\theta_1 & 0 & \sin\theta_1 & 0 \\
\sin\theta_1 & 0 & -\cos\theta_1 & 0 \\
0 & 1 & 0 & d_1 \\
0 & 0 & 0 & 1
\end{bmatrix}$$

### Link 2 Transformation Matrix ($\alpha_2 = 0^\circ$, $d_2 = 0$)
$$A_2^1 = \begin{bmatrix}
\cos\theta_2 & -\sin\theta_2 & 0 & a_2\cos\theta_2 \\
\sin\theta_2 & \cos\theta_2 & 0 & a_2\sin\theta_2 \\
0 & 0 & 1 & 0 \\
0 & 0 & 0 & 1
\end{bmatrix}$$

### Link 3 Transformation Matrix ($\alpha_3 = 0^\circ$, $d_3 = 0$)
$$A_3^2 = \begin{bmatrix}
\cos\theta_3 & -\sin\theta_3 & 0 & a_3\cos\theta_3 \\
\sin\theta_3 & \cos\theta_3 & 0 & a_3\sin\theta_3 \\
0 & 0 & 1 & 0 \\
0 & 0 & 0 & 1
\end{bmatrix}$$

### End-Effector (EE) Offset Matrix ($\alpha_4 = 0^\circ$, $d_4 = 0$, $\theta_4 = 0^\circ$)
$$A_{EE}^3 = \begin{bmatrix}
1 & 0 & 0 & a_4 \\
0 & 1 & 0 & 0 \\
0 & 0 & 1 & 0 \\
0 & 0 & 0 & 1
\end{bmatrix}$$

---

## 4. Analytical End-Effector Position and Orientation

By multiplying the individual matrices, we obtain the full transformation matrix $T_{EE}^0 = A_1^0 A_2^1 A_3^2 A_{EE}^3$.

Let:
$$\theta_{23} = \theta_2 + \theta_3$$
$$c_{23} = \cos(\theta_2 + \theta_3), \quad s_{23} = \sin(\theta_2 + \theta_3)$$
$$c_1 = \cos\theta_1, \quad s_1 = \sin\theta_1, \quad c_2 = \cos\theta_2, \quad s_2 = \sin\theta_2$$

The cumulative forward kinematics transformation matrix is:

$$T_{EE}^0 = \begin{bmatrix}
c_1 c_{23} & -c_1 s_{23} & s_1 & c_1 \left( a_2 c_2 + (a_3 + a_4) c_{23} \right) \\
s_1 c_{23} & -s_1 s_{23} & -c_1 & s_1 \left( a_2 c_2 + (a_3 + a_4) c_{23} \right) \\
s_{23} & c_{23} & 0 & d_1 + a_2 s_2 + (a_3 + a_4) s_{23} \\
0 & 0 & 0 & 1
\end{bmatrix}$$

### End-Effector Cartesian Position
$$\begin{aligned}
X_{EE} & = \cos\theta_1 \left( a_2 \cos\theta_2 + (a_3 + a_4) \cos(\theta_2 + \theta_3) \right) \\
Y_{EE} & = \sin\theta_1 \left( a_2 \cos\theta_2 + (a_3 + a_4) \cos(\theta_2 + \theta_3) \right) \\
Z_{EE} & = d_1 + a_2 \sin\theta_2 + (a_3 + a_4) \sin(\theta_2 + \theta_3)
\end{aligned}$$

### End-Effector Rotation Matrix ($R_{EE}^0$)
$$R_{EE}^0 = \begin{bmatrix}
\cos\theta_1\cos\theta_{23} & -\cos\theta_1\sin\theta_{23} & \sin\theta_1 \\
\sin\theta_1\cos\theta_{23} & -\sin\theta_1\sin\theta_{23} & -\cos\theta_1 \\
\sin\theta_{23} & \cos\theta_{23} & 0
\end{bmatrix}$$

---

## 5. Servo Angle to DH Joint Angle Mapping

Hobby RC servo motors have mechanical zero points and rotation limits that do not always align with DH conventions. We apply the following conversion equations to translate raw servo command angles (in degrees) to DH joint angles (in radians):

1.  **Base Servo Angle ($\text{servo\_base}$):**
    *   Servo center is at $90^\circ$ (pointing straight forward along $X_0$).
    *   $\theta_1 = (\text{servo\_base} - 90^\circ) \times \frac{\pi}{180}$
2.  **Shoulder Servo Angle ($\text{servo\_arm1}$):**
    *   Servo $0^\circ$ corresponds to the link lying horizontal.
    *   $\theta_2 = \text{servo\_arm1} \times \frac{\pi}{180}$
3.  **Elbow Servo Angle ($\text{servo\_arm2}$):**
    *   Servo $90^\circ$ corresponds to the forearm being parallel (collinear) with the upper arm.
    *   $\theta_3 = (\text{servo\_arm2} - 90^\circ) \times \frac{\pi}{180}$
