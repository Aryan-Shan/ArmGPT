import os
import sys
import time

# Resolve paths
script_dir = os.path.dirname(os.path.abspath(__file__))
workspace_root = os.path.dirname(script_dir)
python_dir = os.path.join(workspace_root, "python")
sys.path.append(python_dir)

try:
    import serial
except ImportError:
    serial = None

def run_routine(port="COM6", cycles=20):
    print("=== Robotic Arm Repeatability Movement Routine ===")
    print(f"Cycles: {cycles} | Port: {port}")
    print("Target Poses:")
    print("  Pose A (Home):   [90, 45, 90, 120]")
    print("  Pose B (Target):  [120, 60, 110, 120]")
    
    # Try opening connection
    ser = None
    try:
        if serial is None:
            raise ImportError("pyserial is not installed.")
        ser = serial.Serial(port, 115200, timeout=1.0)
        time.sleep(2.0) # Wait for reboot
        print("[INFO] Physical serial connection open. Starting routine in 3 seconds...")
        time.sleep(3.0)
    except Exception as e:
        print(f"[WARNING] Physical serial interface unavailable: {e}")
        print("[INFO] Running in Simulation/Tutorial mode.")
        run_simulated_routine(cycles)
        return

    try:
        for cycle in range(1, cycles + 1):
            print(f"\n--- Cycle {cycle}/{cycles} ---")
            
            # Move to Pose A (Home)
            print("Commanding Pose A (Home)...")
            ser.write(b"90,45,90,120\n")
            ser.flush()
            time.sleep(2.0) # Allow time to reach and stabilize
            
            # Move to Pose B (Target)
            print("Commanding Pose B (Target)...")
            ser.write(b"120,60,110,120\n")
            ser.flush()
            
            print("Stabilized at Pose B. RECORD YOUR MEASUREMENTS NOW.")
            # Pause for 3 seconds to let user record measurements (e.g. coordinates or joint angles)
            for delay in range(3, 0, -1):
                print(f"  Hold Pose B... {delay}s")
                time.sleep(1.0)
                
    except KeyboardInterrupt:
        print("[INFO] Routine aborted by operator.")
    finally:
        if ser:
            # Return to Home before closing
            ser.write(b"90,45,90,120\n")
            ser.flush()
            ser.close()
            print("[INFO] Serial interface closed.")
            
    print("\n[SUCCESS] Routine completed. Please ensure all measurements are entered in the CSV files inside Experiments/data/.")

def run_simulated_routine(cycles):
    print("\n--- Tutorial Mode: How to Conduct the Experiment ---")
    print("1. Align a sheet of millimeter graph paper under the robot arm workspace.")
    print("2. Attach a fine-point pen or pointer to the gripper end-effector tip.")
    print("3. When the script commands 'Pose B (Target)', note the point where the pointer rests.")
    print("4. Mark this point on the graph paper and label it with the Cycle ID.")
    print("5. After all cycles, measure the X and Y coordinates of each mark in millimeters.")
    print("6. Enter these values into 'ee_repeatability.csv' in the 'measured_x' and 'measured_y' columns.")
    print("7. For joint repeatability, use a digital protractor/IMU to measure the joint angles and update 'joint_repeatability.csv'.")
    print("--------------------------------------------------\n")
    
    print("Simulating execution cycles...")
    for cycle in range(1, 4): # Simulate first 3 cycles for demonstration
        print(f"Cycle {cycle}/3: Moving to Home -> Moving to Target -> Pausing 3s for measurement...")
        time.sleep(0.5)
    print("[MOCK SUCCESS] Tutorial completed.")

if __name__ == "__main__":
    port_to_use = "COM6"
    if len(sys.argv) > 1:
        port_to_use = sys.argv[1]
    run_routine(port=port_to_use)
