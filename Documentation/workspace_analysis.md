# Workspace Analysis and Volumetric Characterization of a 4-Axis Spatial Robotic Manipulator

**Authors:** Senior Research Engineer, Robotics Innovations Lab  
**Institution:** Submitted to the Robotics Innovations Lab, Indian Institute of Science (IISc)  
**Date:** July 15, 2026  

---

### Abstract
This paper presents a rigorous workspace analysis and volumetric characterization of a 4-axis spatial robotic manipulator. Utilizing the validated Denavit-Hartenberg (DH) forward kinematics model, we perform high-density joint-space sampling to generate a 3D point cloud of the reachable workspace. We calculate the maximum and minimum spatial reaches, maximum horizontal reach, and vertical boundaries. To characterize the workspace volume, we compare three bounding structures: the Bounding Box, the Convex Hull, and a Voxelized Grid (5 mm resolution). The analysis reveals significant internal concavities and void zones, leading to a voxelized volume of $9.6070\text{ Liters}$ compared to a convex hull volume of $58.3997\text{ Liters}$. Singularity configurations and self-collision boundaries are analyzed, and key engineering recommendations for structural mounting and trajectory generation are presented.

---

## I. Introduction
The characterization of a robotic manipulator's reachable workspace is fundamental to path planning, collision avoidance, and task allocation. In spatial manipulators, the geometry of the workspace is dictated by joint limits, link offsets, and joint axes orientations. 

This paper evaluates a 4-axis robotic arm configured with one yaw joint (Base) and two pitch joints (Shoulder and Elbow) followed by a rigid gripper end-effector offset. While joint-space teleoperation permits manual positioning, translating these bounds into Cartesian task space is required for trajectory execution. We present an analytical mapping from joint coordinates to Cartesian space and evaluate the spatial volume reachable by the end-effector tip.

---

## II. Kinematic Parameters and Link Specification
The link lengths and coordinate configurations of the manipulator are defined in the project's configuration file ([config.py](file:///c:/Users/aryan/Desktop/ArmGPT/python/config.py)). The nominal link lengths used for this workspace characterization are:
*   **Base Height ($d_1$):** $100.0\text{ mm}$ (ground mounting plane to shoulder pitch axis)
*   **Upper Arm Length ($a_2$):** $120.0\text{ mm}$ (shoulder pitch axis to elbow pitch axis)
*   **Forearm Length ($a_3$):** $120.0\text{ mm}$ (elbow pitch axis to gripper mounting base)
*   **Gripper Length ($a_4$):** $50.0\text{ mm}$ (gripper mounting base to finger tips)
*   **Total Extensible Forearm Length ($a_{34} = a_3 + a_4$):** $170.0\text{ mm}$

The joint operational boundaries are:
*   **Base Servo ($\text{servo\_base}$):** $0^\circ \le \theta_{1,\text{servo}} \le 180^\circ$ (corresponds to DH yaw $\theta_1 \in [-90^\circ, 90^\circ]$)
*   **Shoulder Servo ($\text{servo\_arm1}$):** $0^\circ \le \theta_{2,\text{servo}} \le 90^\circ$ (corresponds to DH pitch $\theta_2 \in [0^\circ, 90^\circ]$)
*   **Elbow Servo ($\text{servo\_arm2}$):** $0^\circ \le \theta_{3,\text{servo}} \le 180^\circ$ (corresponds to DH pitch $\theta_3 \in [-90^\circ, 90^\circ]$)

---

## III. Workspace Sampling and Volume Estimation Methodology

### A. Point Cloud Generation
We utilize a grid sampling method in joint space. The range of each joint variable is discretized with a uniform step size of $\Delta\theta_i = 3^\circ$. The joint grid is defined by the Cartesian product of the discretized sets:

$$\mathcal{Q} = \Theta_1 \times \Theta_2 \times \Theta_3$$

For our limits, this yields $61 \times 31 \times 61 = 115,351$ discrete joint configurations. For each configuration $q = [\theta_1, \theta_2, \theta_3] \in \mathcal{Q}$, the Cartesian end-effector coordinate $P_{EE} = [x, y, z]^T$ is computed via:

$$x = \cos\theta_1 \left( a_2 \cos\theta_2 + (a_3 + a_4) \cos(\theta_2 + \theta_3) \right)$$

$$y = \sin\theta_1 \left( a_2 \cos\theta_2 + (a_3 + a_4) \cos(\theta_2 + \theta_3) \right)$$

$$z = d_1 + a_2 \sin\theta_2 + (a_3 + a_4) \sin(\theta_2 + \theta_3)$$

### B. Volumetric Approximation Methods
Because the workspace of an anthropomorphic arm is highly non-convex with hollow internal void regions and planar slice cutouts, standard convex bounding techniques will overestimate the volume. We implement and compare three volumetric metrics:

1.  **Bounding Box Volume ($V_{\text{BBox}}$):** Evaluated from the orthogonal extrema of the point cloud:
    $$V_{\text{BBox}} = (x_{\max} - x_{\min}) \cdot (y_{\max} - y_{\min}) \cdot (z_{\max} - z_{\min})$$
2.  **Convex Hull Volume ($V_{\text{Hull}}$):** The volume of the smallest convex set containing the point cloud, computed using the Quickhull algorithm:
    $$V_{\text{Hull}} = \iiint_{\Omega_{\text{Hull}}} dV$$
3.  **Voxelized Volume ($V_{\text{Voxel}}$):** The point cloud is discretized into a 3D grid of voxel size $\epsilon = 5.0\text{ mm}$. Each point is mapped to a voxel index:
    $$[i, j, k] = \left( \left\lfloor \frac{x}{\epsilon} \right\rceil, \left\lfloor \frac{y}{\epsilon} \right\rceil, \left\lfloor \frac{z}{\epsilon} \right\rceil \right)$$
    Let $N_{\text{occupied}}$ represent the number of unique voxel indices containing at least one sample point. The workspace volume is:
    $$V_{\text{Voxel}} = N_{\text{occupied}} \cdot \epsilon^3$$
    This method provides the most realistic approximation of the actual reachable workspace because it excludes inner hollow regions.

---

## IV. Results and Metric Analysis

The numerical results of the workspace analysis are summarized in Table I.

### Table I: Workspace Performance Metrics
| Metric Parameter | Value (Metric) | Description / Boundary Origin |
| :--- | :--- | :--- |
| **Max Spatial Reach ($R_{\max}$)** | $390.00\text{ mm}$ | From base coordinate origin $(0, 0, 0)$ |
| **Min Spatial Reach ($R_{\min}$)** | $138.92\text{ mm}$ | From base coordinate origin $(0, 0, 0)$ |
| **Max Kinematic Reach** | $290.00\text{ mm}$ | From shoulder coordinate center $(0, 0, d_1)$ |
| **Min Kinematic Reach** | $208.09\text{ mm}$ | From shoulder coordinate center $(0, 0, d_1)$ |
| **Max Horizontal Reach ($R_{xy,\max}$)** | $290.00\text{ mm}$ | Maximum projection radius in $X\text{-}Y$ plane |
| **Min Horizontal Reach ($R_{xy,\min}$)** | $0.00\text{ mm}$ | Minimum projection radius in $X\text{-}Y$ plane |
| **Max Reachable Height ($Z_{\max}$)** | $390.00\text{ mm}$ | Maximum vertical reach (occurs when arm points straight up) |
| **Min Reachable Height ($Z_{\min}$)** | $-70.00\text{ mm}$ | Lowest vertical point (extends below mounting plane) |
| **Workspace Bounding Box** | $X \in [-170, 290]\text{ mm}$<br>$Y \in [-290, 290]\text{ mm}$<br>$Z \in [-70, 390]\text{ mm}$ | Enclosing cartesian coordinate limits |
| **Bounding Box Volume** | $122.7280\text{ Liters}$ | $1.2273 \times 10^8\text{ mm}^3$ |
| **Convex Hull Volume** | $58.3997\text{ Liters}$ | $5.8400 \times 10^7\text{ mm}^3$ |
| **Voxelized Workspace Volume** | **$9.6070\text{ Liters}$** | $9.6070 \times 10^6\text{ mm}^3$ ($5\text{ mm}$ voxel size) |

### Workspace Projections Discussion
The generated workspace figures are saved in [Figures/Workspace/](file:///c:/Users/aryan/Desktop/ArmGPT/Figures/Workspace/):
1.  **Isometric View (`isometric_view.png`):** Displays a 3D scatter plot of the point cloud. The color mapping illustrates the vertical distribution ($Z$) of the workspace.
2.  **Top View (`top_view.png`):** Shows the $X\text{-}Y$ projection of the workspace. The shape resembles a half-donut wedge spanning $180^\circ$ of base yaw. The inner circular cutout indicates the horizontal reach boundary.
3.  **Front View (`front_view.png`):** Illustrates the $X\text{-}Z$ projection. It displays the planar workspace boundaries and indicates that the arm can sweep below the horizontal plane ($Z < 0$).
4.  **Side View (`side_view.png`):** Shows the $Y\text{-}Z$ projection of the swept workspace.

---

## V. Singularity and Boundary Analysis

### A. Singularities
Kinematic singularities occur when the Jacobian matrix ($J(q)$) loses rank, meaning the robot loses degrees of freedom in certain directions.
1.  **Elbow Extension (Outer Boundary Singularity):** Occurs when the elbow is fully extended ($\theta_3 = 0^\circ$). The arm cannot move radially outward. This defines the maximum kinematic reach boundary ($290.00\text{ mm}$).
2.  **Base Alignment Singularity:** Occurs when the joint axes of the shoulder and elbow align with the base yaw rotation axis. If the shoulder and elbow bend such that the end-effector lies directly on the base vertical axis $Z_0$ ($X = 0, Y = 0$), the base joint yaw rotation results in zero spatial velocity of the end-effector. The robot loses the ability to move in the horizontal plane along directions orthogonal to the arm orientation.

### B. Void Regions and Bounding Limits
*   **Hollow Inner Core:** The minimum kinematic reach from the shoulder is $208.09\text{ mm}$. This inner boundary is dictated by joint limits: the shoulder pitch limit of $90^\circ$ and the elbow pitch limit of $180^\circ$ prevent the arm from folding completely back to the shoulder joint center.
*   **Angular Sweeping Void:** Because the base joint is limited to $[0^\circ, 180^\circ]$, the rear half-space ($X < 0$) is only reachable when the arm links pitch backward. Consequently, the workspace is a half-wedge.

---

## VI. Engineering Implications and Recommendations

1.  **Mounting Elevation to Avoid Table Collisions:**
    The workspace minimum height is $Z_{\min} = -70.00\text{ mm}$ (occurring when the shoulder is horizontal, $\theta_2 = 0^\circ$, and the elbow is fully bent down, $\theta_3 = -90^\circ$). If the robot is mounted directly on a flat workspace surface (e.g., table), attempting to command this configuration will lead to a high-force collision with the surface. 
    *   **Recommendation:** Elevate the base of the robot using a structural riser column of height **$h \ge 75.0\text{ mm}$** to allow collision-free movement throughout the entire joint space.
2.  **Workspace Volumetric Efficiency:**
    The voxelized volume ($9.6070\text{ L}$) is only **$7.83\%$** of the bounding box volume ($122.7280\text{ L}$) and **$16.45\%$** of the convex hull volume ($58.3997\text{ L}$). This indicates a highly sparse workspace with large void areas. 
    *   **Recommendation:** Avoid using bounding-box or convex-hull algorithms for path planning or collision detection, as they will cause massive over-approximations of the workspace. A voxel or distance-field based check is required for real-time safety.
3.  **Torque Leverage and Static Loading:**
    The maximum horizontal reach of $290.00\text{ mm}$ occurs when the arm is fully horizontal. In this configuration, the gravity loading on the shoulder joint is maximized.
    *   **Recommendation:** When writing trajectory generation software, limit the velocity/acceleration when operating near the outer horizontal boundary ($R_{xy} \ge 250\text{ mm}$) to prevent shoulder servo motor stall and gear fatigue.
