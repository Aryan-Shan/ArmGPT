# Engineering Manual: Serial Communication Protocol

## I. Purpose
The purpose of the serial protocol is to define a standardized, lightweight communication interface between the high-level Python host and the low-level Arduino joint controller. It guarantees that multi-axis angular commands are transmitted, parsed, and executed synchronously.

---

## II. Theory
1.  **Serial Transmission Delay:** At a Baud Rate of $115200\text{ bits/second}$, each character (1 byte = 10 bits including start/stop bits) takes:
    $$t_{\text{byte}} = \frac{10}{115200} \approx 86.8\text{ }\mu\text{s}$$
    For a typical 13-character ASCII command packet (e.g. `"120,90,110,120\n"`), the theoretical transmission time is:
    $$t_{\text{packet}} = 13 \times 86.8\text{ }\mu\text{s} \approx 1.13\text{ ms}$$
    This transmission overhead is well within the $20\text{ ms}$ control loop budget.
2.  **ASCII CSV Framing:** The choice of comma-separated values (CSV) with a newline (`\n`) terminator simplifies debugging, as commands can be monitored directly in any standard serial terminal.

---

## III. Implementation
*   **Physical Parameters:** Baud Rate: $115200$, Data Bits: $8$, Stop Bits: $1$, Parity: None (8N1).
*   **Packet Structure:**
    `"<base>,<arm1>,<arm2>,<gripper>\n"`
    Where:
    *   `<base>`: Target base angle in degrees (ASCII integer, e.g., `"90"`).
    *   `<arm1>`: Target shoulder angle in degrees (ASCII integer, e.g., `"45"`).
    *   `<arm2>`: Target elbow angle in degrees (ASCII integer, e.g., `"90"`).
    *   `<gripper>`: Target gripper angle in degrees (ASCII integer, e.g., `"120"`).
    *   `\n`: Newline frame terminator character (ASCII 10).
*   **Arduino Parsing:**
    *   Reads incoming stream until `\n` using `Serial.readStringUntil('\n')`.
    *   Parses values using C-standard `sscanf()` with format mask `"%d,%d,%d,%d"`.
    *   Verifies that exactly 4 integers are parsed successfully before commanding the servos.

---

## IV. Results
*   **Communication Latency:** Tested using [run_latency_test.py](file:///c:/Users/aryan/Desktop/ArmGPT/Experiments/run_latency_test.py), the average serialization and flushing latency is **$1.48\text{ ms}$**, which matches the theoretical expectation and leaves ample headroom in the control pipeline.
*   **Command Sync:** The 4 joint angles are updated simultaneously in the same loop iteration, preventing joint coordinate mismatches.

---

## V. Limitations
1.  **Lack of Error Detection:** The protocol does not include a checksum (like CRC-8 or parity bits) or frame header sync bytes. If a byte is lost or corrupted due to electrical noise, the packet is ignored (if sscanf fails) or misparsed, causing joint jumps.
2.  **Blocking Serial Read:** `Serial.readStringUntil()` is a blocking operation if the terminator character is delayed.
3.  **Low Payload Density:** ASCII representation uses more bandwidth (13 bytes) than a compact binary representation (4 bytes).

---

## VI. Future Work
1.  **Binary Packet Format:** Implement a binary protocol where each angle is sent as a single byte, reducing packet size to 4 bytes plus framing markers.
2.  **CRC-8 Checksum:** Append a CRC-8 checksum byte to the end of the packet, allowing the microcontroller to detect and discard corrupted packets.
3.  **Bidirectional Handshake:** Implement an ACK/NACK protocol to confirm packet reception and report low-level errors back to the host PC.
