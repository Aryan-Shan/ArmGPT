# Engineering Manual: Software Architecture

## I. Purpose
The purpose of the software architecture is to provide a modular, structured codebase that coordinates high-level user commands and translates them into joint angles, executing smooth movements on the physical manipulator.

---

## II. Theory
The software design follows **Modular Object-Oriented Programming (OOP) and Event-Loop Architectures**:
1.  **State Machines and Polling Loops:** The host PC uses a periodic execution loop ($50\text{ Hz}$). Polling allows uniform check intervals for keyboard states, keeping loop schedules deterministic.
2.  **Redundant Data Validation:** Data validation is executed at both the sender (Python) and receiver (Arduino) layers to protect the mechanical linkages from out-of-bound target inputs.
3.  **Communication State Suppression:** Caching the last sent packet ensures that serial commands are only sent when joint angles change, minimizing CPU usage and preventing serial channel saturation.

---

## III. Implementation
The software is organized into decoupled Python modules and a C++ firmware library:
*   **API Configuration Module ([config.py](file:///c:/Users/aryan/Desktop/ArmGPT/python/config.py)):** Defines hard limits, movement increments, and physical link lengths.
*   **Serial Interface ([serial_controller.py](file:///c:/Users/aryan/Desktop/ArmGPT/python/serial_controller.py)):** Houses `RobotSerial` class, manages serial connections, and suppresses duplicate packets.
*   **Kinematics Engine ([kinematics/](file:///c:/Users/aryan/Desktop/ArmGPT/python/kinematics/)):**
    *   `fk.py`: Converts joint angles to 3D Cartesian coordinates.
    *   `trajectory.py`: Computes joint path points using cubic spline interpolation.
*   **Host Control Loop ([main.py](file:///c:/Users/aryan/Desktop/ArmGPT/python/main.py)):** Keyboard input handler, clamping manager, console feedback output, and serial writer.
*   **Firmware Layer ([robot_arm.ino](file:///c:/Users/aryan/Desktop/ArmGPT/firmware/robot_arm/robot_arm.ino)):** Non-blocking serial read loop, CSV sscanf parser, secondary constraint check, and servo PWM generator.

---

## IV. Results
*   **Modularity:** The kinematics module can be imported independently into test scripts or alternative UIs without modifying the core files.
*   **Efficiency:** Caching reduces UART packet traffic by over $90\%$ when the manipulator is stationary.
*   **Portability:** Dynamic path injections (`sys.path.append`) allow running test scripts and demos from any project folder without import failures.

---

## V. Limitations
1.  **Synchronous Loop execution:** The host script keyboard polling is synchronous. If serial writes block, the keyboard sampling rate drops.
2.  **Lack of Reconnect Logic:** If the USB cable is unplugged during operation, the Python script crashes and must be manually restarted.
3.  **Windows OS Keyboard Privilege Limits:** The `keyboard` module requires administrative/root privileges on Linux/macOS.

---

## VI. Future Work
1.  **Asynchronous GUI Integration:** Implement an asynchronous control GUI using PyQT or Tkinter running in a separate thread from the serial writer loop.
2.  **Auto COM Port Scanning:** Integrate port discovery (`serial.tools.list_ports`) to auto-detect Arduino boards based on USB VID/PID configurations.
3.  **Robust Error Reconnection:** Add automatic serial reconnection logic to restore operations if the USB link is temporarily dropped.
