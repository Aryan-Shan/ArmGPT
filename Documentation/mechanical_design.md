# Engineering Manual: Mechanical Design

## I. Purpose
The purpose of the mechanical architecture is to provide a rigid, lightweight, 4-axis structural frame for spatial coordinates positioning. The design isolates joint torque demands and ensures that link lengths match the kinematic equations parameters.

---

## II. Theory
The robotic arm operates as a **3-DOF spatial revolute manipulator** with a gripper end-effector:
1.  **Gravity and Static Torque Loading:** The shoulder joint ($J_2$) experiences the peak torque load when the arm is fully extended horizontally. The load torque $\tau_J$ is calculated as:
    $$\tau_J = m_{\text{link2}} g \frac{L_2}{2} + m_{\text{link3}} g \left( L_2 + \frac{L_3}{2} \right) + m_{\text{gripper}} g (L_2 + L_3) + F_{\text{payload}} (L_2 + L_3 + L_4)$$
    To prevent servo motor stall, structural link weights are minimized while maximizing section modulus.
2.  **Double-Shear Hinge Design:** Hinge joints are configured in a double-shear layout rather than single cantilever. This distributes radial joint loads across two bracket faces, eliminating link twisting and bending moments.

---

## III. Implementation
*   **Link Lengths:** Riser = $100.0\text{ mm}$, Upper Arm = $120.0\text{ mm}$, Forearm = $120.0\text{ mm}$, Gripper = $50.0\text{ mm}$.
*   **Fasteners:** Structural pivots are secured with M3 socket head cap screws passing through brass sleeve bushings inside the PLA brackets, locked using nylon-insert locknuts.
*   **Actuators:**
    *   Base Yaw, Shoulder Pitch, Elbow Pitch: Dedicated MG996R metal-gear servos.
    *   Gripper: SG90 micro-servo driving a parallel gear claw.
*   **Fabrication:** 3D printed PLA links using 40% gyroid infill and 4 shell perimeters.

---

## IV. Results
*   **Rigidity:** Double-shear pivots provide exceptional joint alignment with negligible lateral link flex.
*   **Geometric Fidelity:** Actual link center-to-center distances align with config settings, ensuring forward kinematics calculations are accurate to within $\pm1.5\text{ mm}$ spatially.

---

## V. Limitations
1.  **Hobby Servo Gear Backlash:** The internal gear train of the MG996R servos exhibits $0.5^\circ$ to $1.2^\circ$ of backlash, causing end-effector positioning slop.
2.  **Load Limits:** Structural flex and motor sags occur when payload mass exceeds $150\text{ g}$ at maximum reach ($250\text{ mm}$).
3.  **Physical Link Interference:** The elbow pitch joint can collide with the upper arm link if driven beyond $180^\circ$.

---

## VI. Future Work
1.  **CNC Metal Machining:** Transition the plastic structural links to 6061-T6 CNC-milled aluminum brackets to eliminate link flex.
2.  **Dual-Servo Shoulder Config:** Implement a parallel linkage dual-servo layout for the shoulder joint to double payload lifting capacity.
3.  **Anti-Backlash Hinge Gears:** Introduce tensioned gears or tendon-driven joints to minimize backlash.
