import serial
import time
from typing import Optional


class RobotSerial:
    """
    Handles the low-level USB-UART serial communication with the Arduino microcontroller.
    """

    def __init__(self, port: str) -> None:
        """
        Initializes the serial interface connection and waits for the board to reboot.

        Args:
            port (str): The system COM port identifier (e.g., 'COM6' or '/dev/ttyUSB0').
        """
        self.ser: serial.Serial = serial.Serial(
            port,
            115200,
            timeout=1
        )
        
        # Wait 2 seconds for the Arduino DTR reboot cycle to complete
        time.sleep(2.0)
        self.last_packet: Optional[str] = None

    def send(self, base: int, arm1: int, arm2: int, gripper: int) -> None:
        """
        Formats the joint variables into an ASCII CSV packet and transmits it over serial.
        Implements sequential redundancy filtering to minimize UART channel traffic.

        Args:
            base (int): Base yaw target angle in degrees.
            arm1 (int): Shoulder pitch target angle in degrees.
            arm2 (int): Elbow pitch target angle in degrees.
            gripper (int): Gripper claw position target angle in degrees.
        """
        packet: str = f"{base},{arm1},{arm2},{gripper}"

        # Suppress duplicate sequential packets
        if packet == self.last_packet:
            return

        self.last_packet = packet
        self.ser.write((packet + "\n").encode())