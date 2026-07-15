import os
import sys
import numpy as np
import matplotlib.pyplot as plt

# Resolve paths to import kinematics
script_dir = os.path.dirname(os.path.abspath(__file__))
python_dir = os.path.dirname(script_dir)
workspace_root = os.path.dirname(python_dir)
sys.path.append(python_dir)

from kinematics.trajectory import TrajectoryPlanner

def main():
    print("=== Joint-Space Trajectory Comparison Simulation ===")
    
    # 1. Setup simulation parameters
    q_start = 90.0   # Start position in deg
    q_goal = 150.0   # Goal position in deg
    duration = 2.0   # Duration in seconds
    dt = 0.02        # Time step in seconds (50 Hz)
    
    # 2. Generate Cubic Trajectory
    planner = TrajectoryPlanner(q_start, q_goal, duration, loop_delay=dt)
    time_steps, pos_cubic, vel_cubic, acc_cubic = planner.generate_trajectory()
    
    # Convert lists to numpy arrays for calculation
    time_steps = np.array(time_steps)
    pos_cubic = np.array(pos_cubic)
    vel_cubic = np.array(vel_cubic)
    acc_cubic = np.array(acc_cubic)
    
    # 3. Simulate Stepped Stepping Control
    # Moves at STEP = 1.0 deg every 0.02s loop, which is a constant speed of 50 deg/s
    pos_step = []
    current_q = q_start
    for t in time_steps:
        pos_step.append(current_q)
        if current_q < q_goal:
            current_q = min(q_goal, current_q + 1.0)
    pos_step = np.array(pos_step)
    
    # Calculate numerical velocity and acceleration for stepped control
    # Using np.gradient to capture the transient spikes at boundaries
    vel_step = np.gradient(pos_step, dt)
    acc_step = np.gradient(vel_step, dt)
    
    # Apply a small amount of numerical gradient to cubic as well for consistency, 
    # or use analytical. Let's use analytical for cubic and numerical for stepped, 
    # as it demonstrates the physical spikes of the stepped method.
    
    # 4. Create directory
    figures_dir = os.path.join(workspace_root, "Figures", "Trajectory")
    os.makedirs(figures_dir, exist_ok=True)
    
    # 5. Plotting Comparison
    plt.rcParams.update({
        'font.size': 10,
        'axes.labelsize': 11,
        'axes.titlesize': 12,
        'xtick.labelsize': 9,
        'ytick.labelsize': 9,
        'figure.titlesize': 14
    })
    
    fig, (ax1, ax2, ax3) = plt.subplots(3, 1, figsize=(8, 10), sharex=True)
    
    # Plot 1: Position
    ax1.plot(time_steps, pos_step, 'r--', label='Linear Stepping (Current)', linewidth=2.0)
    ax1.plot(time_steps, pos_cubic, 'b-', label='Cubic Trajectory (Planner)', linewidth=2.0)
    ax1.set_ylabel('Joint Angle (deg)')
    ax1.set_title('Joint Position Comparison')
    ax1.grid(True, linestyle='--', alpha=0.5)
    ax1.legend(loc='lower right')
    
    # Plot 2: Velocity
    ax2.plot(time_steps, vel_step, 'r--', label='Linear Stepping (Current)', linewidth=2.0)
    ax2.plot(time_steps, vel_cubic, 'b-', label='Cubic Trajectory (Planner)', linewidth=2.0)
    ax2.set_ylabel('Joint Velocity (deg/s)')
    ax2.set_title('Joint Velocity Comparison')
    ax2.grid(True, linestyle='--', alpha=0.5)
    ax2.legend(loc='upper right')
    
    # Plot 3: Acceleration
    ax3.plot(time_steps, acc_step, 'r--', label='Linear Stepping (Current)', linewidth=2.0)
    ax3.plot(time_steps, acc_cubic, 'b-', label='Cubic Trajectory (Planner)', linewidth=2.0)
    ax3.set_xlabel('Time (s)')
    ax3.set_ylabel('Joint Acceleration (deg/s²)')
    ax3.set_title('Joint Acceleration Comparison')
    ax3.grid(True, linestyle='--', alpha=0.5)
    ax3.legend(loc='upper right')
    
    plt.suptitle(f'Trajectory Performance Profile: {q_start}° to {q_goal}° over {duration}s')
    plt.tight_layout()
    
    fig_path = os.path.join(figures_dir, 'trajectory_comparison.png')
    fig.savefig(fig_path, dpi=300)
    fig.savefig(fig_path.replace('.png', '.svg'))
    fig.savefig(fig_path.replace('.png', '.pdf'))
    plt.close(fig)
    
    print(f"Trajectory comparison plot generated successfully at: {fig_path}")
    print("\nComparison Summary:")
    print(f"Stepped Control Max Velocity: {np.max(np.abs(vel_step)):.2f} deg/s")
    print(f"Stepped Control Max Acceleration: {np.max(np.abs(acc_step)):.2f} deg/s² (Boundary Impulses)")
    print(f"Cubic Planner Max Velocity: {np.max(np.abs(vel_cubic)):.2f} deg/s")
    print(f"Cubic Planner Max Acceleration: {np.max(np.abs(acc_cubic)):.2f} deg/s²")

if __name__ == "__main__":
    main()
