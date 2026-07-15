import math
import sys
import os
from typing import List, Tuple, Dict, Any

# Dynamic path addition to import config from the parent directory
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
try:
    from config import LINK_BASE_HEIGHT, LINK_UPPER_ARM, LINK_FOREARM, LINK_GRIPPER
except ImportError:
    # Fallback default values if imported outside runtime
    LINK_BASE_HEIGHT = 100.0
    LINK_UPPER_ARM = 120.0
    LINK_FOREARM = 120.0
    LINK_GRIPPER = 50.0


def servo_to_dh_angles(
    base_servo: float, arm1_servo: float, arm2_servo: float, gripper_servo: float
) -> Tuple[float, float, float, float]:
    """
    Converts raw servo command angles (in degrees) to DH joint angles (in radians).

    Mapping Rules:
    1. Base Yaw (theta1):
       - Servo center is at 90 degrees (facing forward along X0).
       - theta1 = (base_servo - 90) * pi / 180
    2. Shoulder Pitch (theta2):
       - Servo 0 degrees corresponds to upper arm being horizontal.
       - theta2 = arm1_servo * pi / 180
    3. Elbow Pitch (theta3):
       - Servo 90 degrees corresponds to forearm being collinear with the upper arm.
       - theta3 = (arm2_servo - 90) * pi / 180
    4. Gripper:
       - Does not alter end-effector spatial frame positioning.
       - Represented as theta4 = 0 for standard DH chain.
    """
    theta1 = math.radians(base_servo - 90.0)
    theta2 = math.radians(arm1_servo)
    theta3 = math.radians(arm2_servo - 90.0)
    theta4 = 0.0
    return theta1, theta2, theta3, theta4


def dh_matrix(theta: float, d: float, a: float, alpha: float) -> List[List[float]]:
    """
    Calculates the 4x4 Homogeneous Transformation Matrix for a single link
    based on standard Denavit-Hartenberg parameters.

    Matrix structure:
    [ cos(theta), -sin(theta)*cos(alpha),  sin(theta)*sin(alpha), a*cos(theta) ]
    [ sin(theta),  cos(theta)*cos(alpha), -cos(theta)*sin(alpha), a*sin(theta) ]
    [     0,            sin(alpha),               cos(alpha),          d       ]
    [     0,                 0,                       0,               1       ]
    """
    cos_t = math.cos(theta)
    sin_t = math.sin(theta)
    cos_a = math.cos(alpha)
    sin_a = math.sin(alpha)

    return [
        [cos_t, -sin_t * cos_a, sin_t * sin_a, a * cos_t],
        [sin_t, cos_t * cos_a, -cos_t * sin_a, a * sin_t],
        [0.0, sin_a, cos_a, d],
        [0.0, 0.0, 0.0, 1.0]
    ]


def multiply_matrices(A: List[List[float]], B: List[List[float]]) -> List[List[float]]:
    """Multiplies two 4x4 homogeneous transformation matrices."""
    result = [[0.0] * 4 for _ in range(4)]
    for i in range(4):
        for j in range(4):
            result[i][j] = sum(A[i][k] * B[k][j] for k in range(4))
    return result


def extract_rpy(R: List[List[float]]) -> Tuple[float, float, float]:
    """
    Extracts Roll, Pitch, and Yaw angles from a 3x3 rotation matrix
    using Z-Y-X convention (R = Rz(yaw) * Ry(pitch) * Rx(roll)).
    """
    # pitch = atan2(-r31, sqrt(r11^2 + r21^2))
    pitch = math.atan2(-R[2][0], math.sqrt(R[0][0]**2 + R[1][0]**2))

    if math.cos(pitch) > 1e-6:
        roll = math.atan2(R[2][1], R[2][2])
        yaw = math.atan2(R[1][0], R[0][0])
    else:
        # Gimbal lock (pitch is +/- 90 degrees)
        roll = 0.0
        yaw = math.atan2(-R[0][1], R[1][1])

    return math.degrees(roll), math.degrees(pitch), math.degrees(yaw)


def compute_forward_kinematics(
    base_servo: float, arm1_servo: float, arm2_servo: float, gripper_servo: float
) -> Dict[str, Any]:
    """
    Computes analytical Forward Kinematics for the robotic arm.

    Given four servo angles (in degrees), returns:
    - End effector position [x, y, z] in mm
    - Full 4x4 transformation matrix (homogeneous list-of-lists)
    - Orientation details:
        - 3x3 rotation matrix
        - RPY angles in degrees (roll, pitch, yaw)
    """
    # 1. Convert to DH angles
    theta1, theta2, theta3, _ = servo_to_dh_angles(
        base_servo, arm1_servo, arm2_servo, gripper_servo
    )

    # 2. Extract link parameters
    d1 = LINK_BASE_HEIGHT
    a2 = LINK_UPPER_ARM
    a3 = LINK_FOREARM
    a4 = LINK_GRIPPER

    # 3. Define DH transformation matrices for individual frames
    A1_0 = dh_matrix(theta1, d1, 0.0, math.pi / 2.0)
    A2_1 = dh_matrix(theta2, 0.0, a2, 0.0)
    A3_2 = dh_matrix(theta3, 0.0, a3, 0.0)
    Aee_3 = dh_matrix(0.0, 0.0, a4, 0.0)

    # 4. Chain transformations
    T2_0 = multiply_matrices(A1_0, A2_1)
    T3_0 = multiply_matrices(T2_0, A3_2)
    T_ee = multiply_matrices(T3_0, Aee_3)

    # 5. Extract position coordinates
    position = [T_ee[0][3], T_ee[1][3], T_ee[2][3]]

    # 6. Extract rotation matrix
    rotation_matrix = [
        [T_ee[0][0], T_ee[0][1], T_ee[0][2]],
        [T_ee[1][0], T_ee[1][1], T_ee[1][2]],
        [T_ee[2][0], T_ee[2][1], T_ee[2][2]]
    ]

    # 7. Extract Euler orientation angles
    roll, pitch, yaw = extract_rpy(rotation_matrix)

    return {
        "position": position,
        "transformation_matrix": T_ee,
        "orientation": {
            "rotation_matrix": rotation_matrix,
            "rpy_deg": [roll, pitch, yaw]
        }
    }
