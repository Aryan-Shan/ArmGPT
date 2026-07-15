import os
import sys
import argparse
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Resolve paths
script_dir = os.path.dirname(os.path.abspath(__file__))
workspace_root = os.path.dirname(script_dir)
data_dir = os.path.join(script_dir, "data")
figures_dir = os.path.join(workspace_root, "Figures", "Experiments")

def main():
    parser = argparse.ArgumentParser(description="Process robotic arm experimental evaluation data.")
    parser.add_argument("--demo", action="store_true", help="Generate synthetic measurement data for demonstration and validation.")
    args = parser.parse_args()
    
    print("=== Robotic Arm Experimental Data Processing ===")
    
    if args.demo:
        print("[INFO] Generating synthetic experimental data for validation...")
        generate_demo_data()
        
    os.makedirs(figures_dir, exist_ok=True)
    
    # Process experiments
    process_joint_repeatability()
    process_ee_repeatability()
    process_motion_accuracy()
    process_payload_test()

def generate_demo_data():
    """Populates the CSV templates with typical physical measurement data for testing."""
    os.makedirs(data_dir, exist_ok=True)
    
    # 1. Joint Repeatability Demo Data
    # Command: Base=120, Arm1=60, Arm2=110. Adding minor noise (std_dev ~0.15 deg)
    rows = []
    np.random.seed(42)
    for run in range(1, 21):
        rows.append({"run_id": run, "joint_name": "Base", "target_deg": 120.0, "measured_deg": round(120.0 + np.random.normal(0, 0.12), 2)})
        rows.append({"run_id": run, "joint_name": "Arm1", "target_deg": 60.0, "measured_deg": round(60.0 + np.random.normal(0, 0.15), 2)})
        rows.append({"run_id": run, "joint_name": "Arm2", "target_deg": 110.0, "measured_deg": round(110.0 + np.random.normal(0, 0.18), 2)})
    pd.DataFrame(rows).to_csv(os.path.join(data_dir, "joint_repeatability.csv"), index=False)
    
    # 2. EE Repeatability Demo Data
    # Target: [200.0, 0.0, 150.0] mm. Add normal distribution noise (std_dev ~0.4 mm)
    ee_rows = []
    for run in range(1, 21):
        ee_rows.append({
            "run_id": run,
            "target_x": 200.0,
            "target_y": 0.0,
            "target_z": 150.0,
            "measured_x": round(200.0 + np.random.normal(0, 0.35), 2),
            "measured_y": round(0.0 + np.random.normal(0, 0.40), 2),
            "measured_z": round(150.0 + np.random.normal(0, 0.25), 2)
        })
    pd.DataFrame(ee_rows).to_csv(os.path.join(data_dir, "ee_repeatability.csv"), index=False)
    
    # 3. Motion Accuracy Demo Data
    # Show minor servo offset / scaling errors (e.g. up to 1.5 deg error at limit extremes)
    accuracy_data = []
    for val in [0.0, 30.0, 60.0, 90.0, 120.0, 150.0, 180.0]:
        accuracy_data.append({"joint_name": "Base", "commanded_deg": val, "measured_deg": round(val + 0.02 * val * np.random.choice([1, -1]) + np.random.normal(0, 0.2), 2)})
    for val in [0.0, 15.0, 30.0, 45.0, 60.0, 75.0, 90.0]:
        accuracy_data.append({"joint_name": "Arm1", "commanded_deg": val, "measured_deg": round(val + 0.015 * val * np.random.choice([1, -1]) + np.random.normal(0, 0.15), 2)})
    for val in [0.0, 30.0, 60.0, 90.0, 120.0, 150.0, 180.0]:
        accuracy_data.append({"joint_name": "Arm2", "commanded_deg": val, "measured_deg": round(val + 0.022 * val * np.random.choice([1, -1]) + np.random.normal(0, 0.2), 2)})
    pd.DataFrame(accuracy_data).to_csv(os.path.join(data_dir, "motion_accuracy.csv"), index=False)
    
    # 4. Payload Test Demo Data
    payloads = [
        {"payload_g": 0, "stability_status": "Stable"},
        {"payload_g": 20, "stability_status": "Stable"},
        {"payload_g": 50, "stability_status": "Stable"},
        {"payload_g": 100, "stability_status": "Stable"},
        {"payload_g": 150, "stability_status": "Slight Jitter"},
        {"payload_g": 200, "stability_status": "Stall / Sag"},
        {"payload_g": 250, "stability_status": "Stall"},
    ]
    pd.DataFrame(payloads).to_csv(os.path.join(data_dir, "payload_test.csv"), index=False)
    print("[SUCCESS] Demo data generated in Experiments/data/.")

def process_joint_repeatability():
    csv_path = os.path.join(data_dir, "joint_repeatability.csv")
    if not os.path.exists(csv_path):
        print("[WARNING] joint_repeatability.csv not found.")
        return
        
    df = pd.read_csv(csv_path)
    if df["measured_deg"].isnull().all():
        print("[STATUS] joint_repeatability.csv is empty. Measurement required.")
        return
        
    print("\n--- Joint Repeatability Analysis ---")
    results = []
    
    plt.figure(figsize=(7, 5))
    
    for joint in df["joint_name"].unique():
        sub = df[df["joint_name"] == joint]
        measured = sub["measured_deg"].dropna()
        if len(measured) == 0:
            continue
            
        target = sub["target_deg"].iloc[0]
        deviations = measured - target
        
        mean_dev = np.mean(deviations)
        std_dev = np.std(deviations)
        
        print(f"Joint: {joint:5s} | Target: {target:6.1f} deg | Mean Dev: {mean_dev:6.3f} deg | Std Dev: {std_dev:6.3f} deg")
        results.append({"joint": joint, "mean_dev": mean_dev, "std_dev": std_dev})
        
        plt.hist(deviations, bins=8, alpha=0.5, label=f"{joint} Dev (std={std_dev:.2f} deg)")
        
    plt.xlabel('Angular Deviation (deg)')
    plt.ylabel('Frequency')
    plt.title('Joint Position Repeatability Distribution')
    plt.grid(True, linestyle='--', alpha=0.5)
    plt.legend()
    plt.tight_layout()
    fig_path = os.path.join(figures_dir, 'joint_repeatability_distribution.png')
    plt.savefig(fig_path, dpi=300)
    plt.savefig(fig_path.replace('.png', '.svg'))
    plt.savefig(fig_path.replace('.png', '.pdf'))
    plt.close()
    
def process_ee_repeatability():
    csv_path = os.path.join(data_dir, "ee_repeatability.csv")
    if not os.path.exists(csv_path):
        return
        
    df = pd.read_csv(csv_path)
    if df["measured_x"].isnull().all():
        print("[STATUS] ee_repeatability.csv is empty. Measurement required.")
        return
        
    print("\n--- End-Effector Cartesian Repeatability Analysis ---")
    measured_pts = df[["measured_x", "measured_y", "measured_z"]].dropna()
    targets = df[["target_x", "target_y", "target_z"]].dropna()
    
    if len(measured_pts) == 0:
        return
        
    # Calculate distance errors
    errors = np.sqrt(
        (measured_pts["measured_x"] - targets["target_x"])**2 +
        (measured_pts["measured_y"] - targets["target_y"])**2 +
        (measured_pts["measured_z"] - targets["target_z"])**2
    )
    
    mean_err = np.mean(errors)
    std_err = np.std(errors)
    max_err = np.max(errors)
    
    # ISO 9283 Repeatability measure (Mean + 3 * StdDev)
    repeatability = mean_err + 3 * std_err
    
    print(f"Mean Cartesian Error:   {mean_err:.3f} mm")
    print(f"Standard Deviation:     {std_err:.3f} mm")
    print(f"Max Cartesian Error:    {max_err:.3f} mm")
    print(f"Repeatability (Mean+3*sigma): {repeatability:.3f} mm (ISO 9283)")
    
    # 2D Scatter Plot of XY Plane deviation
    plt.figure(figsize=(6, 5))
    dev_x = measured_pts["measured_x"] - targets["target_x"]
    dev_y = measured_pts["measured_y"] - targets["target_y"]
    
    plt.scatter(dev_x, dev_y, c=errors, cmap='viridis', edgecolors='k', s=40, alpha=0.8)
    plt.axhline(0, color='red', linestyle='--', alpha=0.3)
    plt.axvline(0, color='red', linestyle='--', alpha=0.3)
    plt.xlabel('X Deviation (mm)')
    plt.ylabel('Y Deviation (mm)')
    plt.title('End-Effector Precision: Scatter Plot around Target')
    plt.grid(True, linestyle='--', alpha=0.5)
    plt.colorbar(label='Radial Cartesian Error (mm)')
    plt.tight_layout()
    fig_path = os.path.join(figures_dir, 'ee_scatter_plot.png')
    plt.savefig(fig_path, dpi=300)
    plt.savefig(fig_path.replace('.png', '.svg'))
    plt.savefig(fig_path.replace('.png', '.pdf'))
    plt.close()

def process_motion_accuracy():
    csv_path = os.path.join(data_dir, "motion_accuracy.csv")
    if not os.path.exists(csv_path):
        return
        
    df = pd.read_csv(csv_path)
    if df["measured_deg"].isnull().all():
        print("[STATUS] motion_accuracy.csv is empty. Measurement required.")
        return
        
    print("\n--- Joint Motion Accuracy Analysis ---")
    df["error_deg"] = np.abs(df["measured_deg"] - df["commanded_deg"])
    
    for joint in df["joint_name"].unique():
        sub = df[df["joint_name"] == joint]
        max_err = sub["error_deg"].max()
        avg_err = sub["error_deg"].mean()
        print(f"Joint: {joint:5s} | Max Absolute Error: {max_err:5.2f} deg | Avg Absolute Error: {avg_err:5.2f} deg")

def process_payload_test():
    csv_path = os.path.join(data_dir, "payload_test.csv")
    if not os.path.exists(csv_path):
        return
        
    df = pd.read_csv(csv_path)
    if df["stability_status"].isnull().all():
        print("[STATUS] payload_test.csv is empty. Measurement required.")
        return
        
    print("\n--- Payload Stability Capacity Summary ---")
    for _, row in df.iterrows():
        print(f"Payload Weight: {row['payload_g']:3d}g | Stability Status: {row['stability_status']}")

if __name__ == "__main__":
    main()
