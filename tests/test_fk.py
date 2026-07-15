import unittest
import math
import sys
import os

# Dynamic path resolution to import kinematics and config from the python subfolder
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(os.path.join(project_root, "python"))
from kinematics.fk import compute_forward_kinematics, servo_to_dh_angles
from config import LINK_BASE_HEIGHT, LINK_UPPER_ARM, LINK_FOREARM, LINK_GRIPPER


class TestForwardKinematics(unittest.TestCase):

    def test_servo_to_dh_conversion(self):
        """Tests that raw servo angles are correctly converted to DH radians."""
        # 1. Yaw center, horizontal upper, collinear elbow
        t1, t2, t3, t4 = servo_to_dh_angles(90.0, 0.0, 90.0, 120.0)
        self.assertAlmostEqual(t1, 0.0)
        self.assertAlmostEqual(t2, 0.0)
        self.assertAlmostEqual(t3, 0.0)
        self.assertAlmostEqual(t4, 0.0)

        # 2. Maximum base limit, right shoulder, elbow straight
        t1, t2, t3, t4 = servo_to_dh_angles(180.0, 90.0, 90.0, 120.0)
        self.assertAlmostEqual(t1, math.pi / 2.0)
        self.assertAlmostEqual(t2, math.pi / 2.0)
        self.assertAlmostEqual(t3, 0.0)

    def test_home_position_fk(self):
        """
        Tests the Home position (Base=90, Arm1=0, Arm2=90).
        This corresponds to a fully outstretched arm pointing straight forward (DH angles = 0, 0, 0).
        Expected Cartesian Position:
        X = upper_arm + forearm + gripper = 120 + 120 + 50 = 290
        Y = 0
        Z = base_height = 100
        """
        fk_out = compute_forward_kinematics(90.0, 0.0, 90.0, 120.0)
        pos = fk_out["position"]
        rot = fk_out["orientation"]["rotation_matrix"]
        rpy = fk_out["orientation"]["rpy_deg"]

        self.assertAlmostEqual(pos[0], LINK_UPPER_ARM + LINK_FOREARM + LINK_GRIPPER)
        self.assertAlmostEqual(pos[1], 0.0)
        self.assertAlmostEqual(pos[2], LINK_BASE_HEIGHT)

        # Verify rotation matrix structure for [0, 0, 0] DH angles
        # [ 1,  0,  0 ]
        # [ 0,  0, -1 ]
        # [ 0,  1,  0 ]
        self.assertAlmostEqual(rot[0][0], 1.0)
        self.assertAlmostEqual(rot[0][1], 0.0)
        self.assertAlmostEqual(rot[0][2], 0.0)
        self.assertAlmostEqual(rot[1][0], 0.0)
        self.assertAlmostEqual(rot[1][1], 0.0)
        self.assertAlmostEqual(rot[1][2], -1.0)
        self.assertAlmostEqual(rot[2][0], 0.0)
        self.assertAlmostEqual(rot[2][1], 1.0)
        self.assertAlmostEqual(rot[2][2], 0.0)

        # Roll, Pitch, Yaw verification:
        # roll = atan2(1, 0) = 90 deg, pitch = 0, yaw = 0
        self.assertAlmostEqual(rpy[0], 90.0)
        self.assertAlmostEqual(rpy[1], 0.0)
        self.assertAlmostEqual(rpy[2], 0.0)

    def test_vertical_arm_fk(self):
        """
        Tests when the arm is pointed straight up (Base=90, Arm1=90, Arm2=90).
        This corresponds to DH angles = [0, 90, 0] deg.
        Expected Cartesian Position:
        X = 0
        Y = 0
        Z = base_height + upper_arm + forearm + gripper = 100 + 120 + 120 + 50 = 390
        """
        fk_out = compute_forward_kinematics(90.0, 90.0, 90.0, 120.0)
        pos = fk_out["position"]
        self.assertAlmostEqual(pos[0], 0.0)
        self.assertAlmostEqual(pos[1], 0.0)
        self.assertAlmostEqual(pos[2], LINK_BASE_HEIGHT + LINK_UPPER_ARM + LINK_FOREARM + LINK_GRIPPER)

    def test_base_rotation_fk(self):
        """
        Tests base rotation to 180 degrees (DH yaw = 90 deg, pitch = 0, elbow = 0).
        Expected Cartesian Position:
        X = 0
        Y = 290
        Z = 100
        """
        fk_out = compute_forward_kinematics(180.0, 0.0, 90.0, 120.0)
        pos = fk_out["position"]
        self.assertAlmostEqual(pos[0], 0.0)
        self.assertAlmostEqual(pos[1], LINK_UPPER_ARM + LINK_FOREARM + LINK_GRIPPER)
        self.assertAlmostEqual(pos[2], LINK_BASE_HEIGHT)

    def test_gimbal_lock_rpy(self):
        """Tests orientation extraction under extreme configurations."""
        # Check that singularity/gimbal lock extraction handles pitch division correctly
        fk_out = compute_forward_kinematics(90.0, 90.0, 180.0, 120.0)
        rpy = fk_out["orientation"]["rpy_deg"]
        # Validates no division-by-zero crash occurs and pitch/roll/yaw numbers are finite
        self.assertTrue(all(math.isfinite(val) for val in rpy))


if __name__ == "__main__":
    unittest.main()
