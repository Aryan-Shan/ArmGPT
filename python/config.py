# Base Servo
BASE_MIN = 0
BASE_MAX = 180

# Arm 1
ARM1_MIN = 0
ARM1_MAX = 90

# Arm 2
ARM2_MIN = 0
ARM2_MAX = 180

# Gripper
GRIPPER_MIN = 70
GRIPPER_MAX = 180

# Movement step in degrees
STEP = 1

# Update rate
LOOP_DELAY = 0.02

# Physical Link Dimensions (in mm)
# Adjust these values based on actual physical measurements
LINK_BASE_HEIGHT = 100.0   # d1: Ground to Shoulder Joint center
LINK_UPPER_ARM = 120.0     # a2: Shoulder Joint to Elbow Joint center
LINK_FOREARM = 120.0       # a3: Elbow Joint to Gripper Base center
LINK_GRIPPER = 50.0        # a4: Gripper Base to End-Effector Tip