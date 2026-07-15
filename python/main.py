import keyboard
import time

from serial_controller import RobotSerial
from config import *


try:
    robot = RobotSerial("COM6")
except Exception as e:
    print(f"\n[WARNING] Failed to establish serial connection on COM6: {e}")
    print("Troubleshooting Steps:")
    print("  1. Verify the microcontroller is connected via USB.")
    print("  2. Ensure the COM port is correct. Change the port string in python/main.py if necessary.")
    print("  3. Close any conflicting applications (like the Arduino IDE Serial Monitor) using the port.")
    print("\n[INFO] Starting in Simulator Mode. Commands will output to the console but will not write to physical hardware.")
    class DummyRobot:
        def send(self, base, arm1, arm2, gripper):
            pass
    robot = DummyRobot()



base = 90
arm1 = 45
arm2 = 90
gripper = 120


def clamp(value: float, minimum: float, maximum: float) -> float:
    """Clamps a numeric value between a minimum and maximum boundary."""
    return max(minimum, min(maximum, value))


print("\n=== Robot Arm Controller ===")
print("Arrow Keys  : Base / Arm1")
print("W / S       : Arm2")
print("A / D       : Gripper")
print("ESC         : Quit\n")

# Send initial position
robot.send(base, arm1, arm2, gripper)

while True:

    changed = False

    # --------------------
    # BASE
    # --------------------

    if keyboard.is_pressed("right"):
        new_base = clamp(
            base + STEP,
            BASE_MIN,
            BASE_MAX
        )

        if new_base != base:
            base = new_base
            changed = True

    if keyboard.is_pressed("left"):
        new_base = clamp(
            base - STEP,
            BASE_MIN,
            BASE_MAX
        )

        if new_base != base:
            base = new_base
            changed = True

    # --------------------
    # ARM1
    # --------------------

    if keyboard.is_pressed("up"):
        new_arm1 = clamp(
            arm1 + STEP,
            ARM1_MIN,
            ARM1_MAX
        )

        if new_arm1 != arm1:
            arm1 = new_arm1
            changed = True

    if keyboard.is_pressed("down"):
        new_arm1 = clamp(
            arm1 - STEP,
            ARM1_MIN,
            ARM1_MAX
        )

        if new_arm1 != arm1:
            arm1 = new_arm1
            changed = True

    # --------------------
    # ARM2
    # --------------------

    if keyboard.is_pressed("w"):
        new_arm2 = clamp(
            arm2 + STEP,
            ARM2_MIN,
            ARM2_MAX
        )

        if new_arm2 != arm2:
            arm2 = new_arm2
            changed = True

    if keyboard.is_pressed("s"):
        new_arm2 = clamp(
            arm2 - STEP,
            ARM2_MIN,
            ARM2_MAX
        )

        if new_arm2 != arm2:
            arm2 = new_arm2
            changed = True

    # --------------------
    # GRIPPER
    # --------------------

    if keyboard.is_pressed("a"):
        new_gripper = clamp(
            gripper + STEP,
            GRIPPER_MIN,
            GRIPPER_MAX
        )

        if new_gripper != gripper:
            gripper = new_gripper
            changed = True

    if keyboard.is_pressed("d"):
        new_gripper = clamp(
            gripper - STEP,
            GRIPPER_MIN,
            GRIPPER_MAX
        )

        if new_gripper != gripper:
            gripper = new_gripper
            changed = True

    # --------------------
    # SEND ONLY IF CHANGED
    # --------------------

    if changed:

        robot.send(
            base,
            arm1,
            arm2,
            gripper
        )

        print(
            f"\rBase:{base:3d} | "
            f"Arm1:{arm1:3d} | "
            f"Arm2:{arm2:3d} | "
            f"Grip:{gripper:3d}",
            end=""
        )

    if keyboard.is_pressed("esc"):
        print("\nExiting...")
        break

    time.sleep(LOOP_DELAY)