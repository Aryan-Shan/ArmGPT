# Engineering Manual: System Architecture

## I. Purpose
The purpose of the **ArmGPT** system architecture is to implement a robust, low-latency, distributed control system for a 4-axis spatial manipulator. By partitioning the system into a high-level task planner and a low-level real-time actuator driver, we ensure stable control loops and decouple coordinate conversions from real-time servo PWM generation.

---

## II. Theory
The controller topology follows the **Hardware-in-the-Loop (HIL) Partitioned Control Theory**:
1.  **High-Level Computation Layer (Non-Real-Time):** Focuses on user event polling, safety limits guarding, joint kinematics calculations, and trajectory profiling. These tasks are computationally demanding but tolerate standard operating system timing jitter (1-10 ms).
2.  **Low-Level Execution Layer (Hard Real-Time):** Dedicated to parsing serial streams and generating 50Hz PWM control signals. This layer requires strict, microsecond-level timing consistency to prevent servo jitter.
3.  **Communication Layer:** USB-UART link bridging the two layers.

---

## III. Implementation
*   **Host PC (High-Level):** Implements an event loop running in Python at $50\text{ Hz}$ ($20\text{ ms}$ updates). It polls key events, calls the kinematics library to verify joint configurations, handles cubic path interpolation, and formats joint data into serial packets.
*   **Communication Bridge:** Interfaced at $115200\text{ Baud}$ (UART-over-USB). Caches output packets to suppress duplicate frames.
*   **Controller MCU (Low-Level):** Implemented in C++ on an Arduino Uno/Nano. Reads serial bytes via standard buffering, parses angles, performs constraint checks, and calls `<Servo.h>` to write hardware PWM signals.

---

## IV. Results
*   **System Latency:** The serialization and write flushing time is less than $1.5\text{ ms}$ over 115200 Baud, easily fitting within the $20\text{ ms}$ control loop.
*   **Loop Stability:** The microcontroller generates consistent 50Hz PWM signals without logic delays, preventing servo vibration.
*   **User Interface:** Operator keyboard inputs result in smooth movements without command backlogs.

---

## V. Limitations
1.  **Open-Loop Pipeline:** Communication is uni-directional. The host PC cannot read back actual servo angles or currents, preventing closed-loop feedback control.
2.  **Jitter Susceptibility:** Because the Python script executes on a general-purpose operating system (Windows/Linux), background processes can occasionally cause timing jitter in the 50Hz loop.
3.  **Wired Connection:** The physical USB connection restricts the arm’s portability.

---

## VI. Future Work
1.  **Bidirectional Communication:** Modify the protocol to return joint current draws and estimated position feedback to the host PC.
2.  **ESP32 Integration:** Transition from Arduino Uno to an ESP32 microcontroller to enable wireless control (Wi-Fi/Bluetooth) and dual-core execution.
3.  **Real-Time OS (RTOS):** Implement a lightweight RTOS on the controller to guarantee multi-tasking safety.
