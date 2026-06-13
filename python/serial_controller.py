import serial
import time


class RobotSerial:

    def __init__(self, port):
        self.ser = serial.Serial(
            port,
            115200,
            timeout=1
        )

        time.sleep(2)

        self.last_packet = None

    def send(self, base, arm1, arm2, gripper):

        packet = f"{base},{arm1},{arm2},{gripper}"

        # Prevent duplicate packets
        if packet == self.last_packet:
            return

        self.last_packet = packet

        self.ser.write(
            (packet + "\n").encode()
        )