# CAD Specifications and Mechanical Bill of Materials (BOM)

This document provides the mechanical engineering specifications, dimension standards, assembly parameters, and complete Bill of Materials (BOM) for the 4-axis spatial robotic manipulator.

---

## I. Mechanical Design and Link Lengths
The physical links are designed to be fabricated via 3D printing (PLA/PETG) or CNC laser cutting (acrylic). The nominal dimensions are:
*   **Base Height ($d_1$):** $100.0\text{ mm}$ (distance from table mounting to shoulder axis center).
*   **Upper Arm Link ($a_2$):** $120.0\text{ mm}$ (center-to-center hinge pin distance).
*   **Forearm Link ($a_3$):** $120.0\text{ mm}$ (center-to-center hinge pin distance).
*   **Gripper Offset ($a_4$):** $50.0\text{ mm}$ (wrist joint pivot center to finger contact tips).

Refer to the dimensioned link drawings saved in this directory:
1.  **Base Riser:** [Drawing1_Base_Riser.pdf](file:///c:/Users/aryan/Desktop/ArmGPT/CAD/Drawing1_Base_Riser.pdf) / [Drawing1_Base_Riser.svg](file:///c:/Users/aryan/Desktop/ArmGPT/CAD/Drawing1_Base_Riser.svg)
2.  **Upper Arm Link:** [Drawing2_Upper_Arm.pdf](file:///c:/Users/aryan/Desktop/ArmGPT/CAD/Drawing2_Upper_Arm.pdf) / [Drawing2_Upper_Arm.svg](file:///c:/Users/aryan/Desktop/ArmGPT/CAD/Drawing2_Upper_Arm.svg)
3.  **Forearm Link:** [Drawing3_Forearm.pdf](file:///c:/Users/aryan/Desktop/ArmGPT/CAD/Drawing3_Forearm.pdf) / [Drawing3_Forearm.svg](file:///c:/Users/aryan/Desktop/ArmGPT/CAD/Drawing3_Forearm.svg)
4.  **Gripper Claw:** [Drawing4_Gripper.pdf](file:///c:/Users/aryan/Desktop/ArmGPT/CAD/Drawing4_Gripper.pdf) / [Drawing4_Gripper.svg](file:///c:/Users/aryan/Desktop/ArmGPT/CAD/Drawing4_Gripper.svg)

---

## II. Mechanical Bill of Materials (BOM)

| Item ID | Component Name | Qty | Fabrication Method | Description |
| :---: | :--- | :---: | :--- | :--- |
| **M-1** | Base Riser Column | 1 | 3D Printed (PLA) | Supports base servo, elevates joint axes by 100mm |
| **M-2** | Upper Arm Link | 1 | 3D Printed (PLA) | Double-shear bracket link of 120mm length |
| **M-3** | Forearm Link | 1 | 3D Printed (PLA) | Structural connection link of 120mm length |
| **M-4** | Gripper Chassis Plate | 1 | Laser Cut Acrylic/PLA | Rigid frame for micro-gripper assembly |
| **M-5** | Gripper Gear Claw Left | 1 | Laser Cut Acrylic/PLA | Actuated claw side |
| **M-6** | Gripper Gear Claw Right| 1 | Laser Cut Acrylic/PLA | Passive gear follower side |
| **A-1** | MG996R Metal Gear Servo| 3 | Standard Component | Actuates Base Yaw, Shoulder Pitch, Elbow Pitch |
| **A-2** | SG90 Micro Servo | 1 | Standard Component | Actuates Gripper End-Effector opening/closing |

---

## III. Fastener and Hardware Listing

| Hardware Type | Size / Length | Qty | Standard | Location / Application |
| :--- | :---: | :---: | :---: | :--- |
| **Socket Head Cap Screw** | M3 x 10 mm | 12 | ISO 4762 | Link joints and servo frame mounts |
| **Socket Head Cap Screw** | M3 x 16 mm | 6 | ISO 4762 | Main hinge bracket pivot points |
| **Socket Head Cap Screw** | M4 x 20 mm | 4 | ISO 4762 | Base riser table mounting flange |
| **Hexagon Nut** | M3 | 18 | ISO 4032 | Locking nut for structural hinges |
| **Hexagon Nut** | M4 | 4 | ISO 4032 | Base mounting retention |
| **Nylon Washer** | M3 (0.5mm thick)| 8 | ISO 7089 | Placed in double-shear hinges to reduce friction |
| **Brass Hinge Bushing** | 3mm ID x 5mm OD | 4 | Custom | Joint axis bearing surfaces |

---

## IV. 3D Printing Parameters for Fabrication
For structural durability under servo static load torque:
*   **Material:** PLA (Polylactic Acid) or PETG (for improved impact resistance).
*   **Layer Height:** $0.2\text{ mm}$ (optimal balance of resolution and layer bonding).
*   **Infill Density:** $40\%$ (Grid or Gyroid infill pattern for structural torsional stiffness).
*   **Shell/Wall Count:** 4 perimeters (minimum $1.6\text{ mm}$ wall thickness around bolt holes).
*   **Printing Temp:** $215^\circ\text{C}$ nozzle, $60^\circ\text{C}$ bed.

---

## V. Assembly Sequence Guide
1.  **Base Setup:** Mount the MG996R Base Servo inside the Base Riser column and secure using M3x10 screws.
2.  **Shoulder Hinge:** Align the Upper Arm Link double-shear fork with the Base column pivot axis. Insert a brass bushing and pass an M3x16 screw through the joint. Secure with an M3 locknut, ensuring smooth rotation.
3.  **Shoulder Servo:** Mount the MG996R Shoulder Servo inside the Upper Arm link recess. Attach the servo horn to the pivot shaft.
4.  **Elbow Assembly:** Connect the Forearm Link to the Upper Arm Hinge joint using an M3x16 screw and nylon washers. Mount the Elbow Servo.
5.  **Wrist and Gripper:** Screw the SG90 Micro Servo to the gripper chassis plate, align the gear claws (M-5 and M-6), and bolt the entire sub-assembly to the forearm link extension.
