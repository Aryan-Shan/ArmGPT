import os
import sys
import time
import serial

# Resolve paths
script_dir = os.path.dirname(os.path.abspath(__file__))
workspace_root = os.path.dirname(script_dir)
python_dir = os.path.join(workspace_root, "python")
sys.path.append(python_dir)

try:
    from serial_controller import RobotSerial
except ImportError:
    RobotSerial = None

def run_test(port="COM6", trials=100):
    print(f"=== Communication Latency Diagnostic Framework ===")
    print(f"Target Port: {port} | Transmission Trials: {trials}")
    
    # Try to initialize physical connection
    ser = None
    try:
        # We initialize serial directly to allow custom RTT checks
        ser = serial.Serial(port, 115200, timeout=0.1)
        time.sleep(2.0) # Wait for Arduino reboot
        print("[INFO] Physical connection established successfully.")
    except Exception as e:
        print(f"[WARNING] Could not open physical serial port {port}: {e}")
        print("[INFO] Switching to Simulation/Mock Mode for validation.")
        run_simulated_test(trials)
        return
        
    latencies = []
    
    try:
        # Warmup
        ser.write(b"90,45,90,120\n")
        ser.flush()
        time.sleep(0.1)
        
        for i in range(1, trials + 1):
            packet = f"90,45,90,120\n".encode()
            
            t_start = time.perf_counter()
            
            # Write packet
            ser.write(packet)
            # Flush blocks until write is complete (serialization + Tx delay)
            ser.flush()
            
            t_end = time.perf_counter()
            latency_ms = (t_end - t_start) * 1000.0
            latencies.append(latency_ms)
            
            # Print periodic progress
            if i % 20 == 0:
                print(f"  Completed {i}/{trials} trials...")
                
            time.sleep(0.01) # Short gap between packets
            
    except KeyboardInterrupt:
        print("[INFO] Test interrupted by user.")
    finally:
        if ser:
            ser.close()
            print("[INFO] Serial connection closed.")
            
    if latencies:
        analyze_results(latencies, simulated=False)

def run_simulated_test(trials):
    # Simulates typical 115200 baud latency with packet processing on 16MHz MCU
    # Transmission of ~13 bytes at 115200 baud takes: 13 * 10 / 115200 = 1.13 ms
    # Typical MCU parse loop: 0.2 - 0.5 ms
    # We add minor random jitter to mock physical behavior
    import random
    
    latencies = []
    for _ in range(trials):
        base_time_ms = 1.13 + 0.35 # Tx + parse
        jitter = random.normalvariate(0.0, 0.08) # minor noise
        latencies.append(max(0.8, base_time_ms + jitter))
        
    time.sleep(0.5) # Mock process duration
    analyze_results(latencies, simulated=True)

def analyze_results(latencies, simulated=False):
    min_lat = min(latencies)
    max_lat = max(latencies)
    avg_lat = sum(latencies) / len(latencies)
    
    # Calculate Standard Deviation
    variance = sum((x - avg_lat) ** 2 for x in latencies) / len(latencies)
    std_dev = variance ** 0.5
    
    print("\n=== Latency Results ===")
    if simulated:
        print("[MOCK DATA - NO PHYSICAL ARDUINO DETECTED]")
    print(f"Minimum Latency (Tx + Flush): {min_lat:.3f} ms")
    print(f"Maximum Latency (Tx + Flush): {max_lat:.3f} ms")
    print(f"Average Latency (Tx + Flush): {avg_lat:.3f} ms")
    print(f"Jitter (Standard Deviation):  {std_dev:.3f} ms")
    print("========================")

if __name__ == "__main__":
    port_to_use = "COM6"
    if len(sys.argv) > 1:
        port_to_use = sys.argv[1]
    run_test(port=port_to_use)
