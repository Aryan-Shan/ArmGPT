# Engineering Manual: Electronics and Power Distribution

## I. Purpose
The purpose of the electrical architecture is to deliver stable power rails and clean control signals to the joint actuators. It isolates the high-current demands of the servo motors from the sensitive logic of the microcontroller, preventing voltage drops and system resets.

---

## II. Theory
1.  **PWM Actuation Signal:** Hobby analog servos are controlled using a 50Hz Pulse Width Modulation (PWM) signal (period: $20\text{ ms}$). The high pulse width ranges from $1.0\text{ ms}$ (corresponds to $0^\circ$ rotation) to $2.0\text{ ms}$ (corresponds to $180^\circ$ rotation), with $1.5\text{ ms}$ defining the center ($90^\circ$).
2.  **Current Demands and Inductive Spikes:** Servo motors draw high transient currents (stall current up to $2.5\text{ A}$ per MG996R servo) during acceleration. This can cause voltage sags (brownouts) on the 5V microcontroller rail if powered from the same source. External decoupling and common grounding are required.

---

## III. Implementation
*   **Microcontroller:** Arduino Uno/Nano powered via USB logic (5V).
*   **Actuators Pin Configuration:**
    *   Base Servo Signal: Digital Pin 9 (PWM)
    *   Shoulder Servo Signal: Digital Pin 10 (PWM)
    *   Elbow Servo Signal: Digital Pin 11 (PWM)
    *   Gripper Servo Signal: Digital Pin 8 (PWM)
*   **Power Rails Configuration:**
    *   **Logic Rail:** Arduino board powered via USB 5V.
    *   **Actuator Power Rail:** External regulated 5V/6V DC power supply (capable of supplying at least 3A continuous). Connects directly to the positive (red) wires of all four servos.
    *   **Common Ground:** The negative (black) wire of the external power supply connects to all servo ground wires AND to the GND pin of the Arduino.

---

## IV. Results
*   **Logic Isolation:** The Arduino does not reset during sudden joint accelerations.
*   **Signal Integrity:** Command PWM signals are clean and free of noise, preventing servo jitter.

---

## V. Limitations
1.  **No Reverse Polarity Protection:** Connecting the external power supply backwards will instantly damage the servo controller boards.
2.  **No Fuse Protection:** The electrical circuit does not contain fuses, risking short-circuit damage.
3.  **High Wire Count:** Point-to-point breadboard wiring increases connection wear and reliability issues.

---

## VI. Future Work
1.  **Custom PCB Shield:** Design a custom Arduino Shield PCB with onboard screw terminals, reverse-polarity protection diodes, and inline fuses.
2.  **Decoupling Capacitors:** Add a large $1000\mu\text{F}$ electrolytic capacitor across the actuator power rail to absorb transient current spikes.
3.  **Opto-Isolators:** Integrate optocouplers on PWM signal lines to isolate the Arduino logic pins from electrical feedback.
