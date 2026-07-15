import os
import sys
import numpy as np
import matplotlib.pyplot as plt
from scipy.spatial import ConvexHull

# Resolve paths to import config
script_dir = os.path.dirname(os.path.abspath(__file__))
python_dir = os.path.dirname(script_dir)
workspace_root = os.path.dirname(python_dir)
sys.path.append(python_dir)

try:
    from config import (
        BASE_MIN, BASE_MAX,
        ARM1_MIN, ARM1_MAX,
        ARM2_MIN, ARM2_MAX,
        LINK_BASE_HEIGHT, LINK_UPPER_ARM,
        LINK_FOREARM, LINK_GRIPPER
    )
except ImportError:
    # Fallback to defaults
    BASE_MIN, BASE_MAX = 0, 180
    ARM1_MIN, ARM1_MAX = 0, 90
    ARM2_MIN, ARM2_MAX = 0, 180
    LINK_BASE_HEIGHT = 100.0
    LINK_UPPER_ARM = 120.0
    LINK_FOREARM = 120.0
    LINK_GRIPPER = 50.0

def main():
    print("=== Robotic Arm Workspace Analysis ===")
    
    # 1. Joint space sampling
    # Use a step size of 3 degrees for high density (61 x 31 x 61 = 115,351 points)
    step_deg = 3.0
    base_angles = np.arange(BASE_MIN, BASE_MAX + 1e-3, step_deg)
    arm1_angles = np.arange(ARM1_MIN, ARM1_MAX + 1e-3, step_deg)
    arm2_angles = np.arange(ARM2_MIN, ARM2_MAX + 1e-3, step_deg)
    
    # Grid generation
    b, a1, a2 = np.meshgrid(base_angles, arm1_angles, arm2_angles, indexing='ij')
    b_flat = b.flatten()
    a1_flat = a1.flatten()
    a2_flat = a2.flatten()
    
    # 2. Convert to DH angles in radians
    theta1 = np.radians(b_flat - 90.0)
    theta2 = np.radians(a1_flat)
    theta3 = np.radians(a2_flat - 90.0)
    
    # 3. Physical link lengths
    d1 = LINK_BASE_HEIGHT
    a2_len = LINK_UPPER_ARM
    a3_len = LINK_FOREARM
    a4_len = LINK_GRIPPER
    a34 = a3_len + a4_len # Combined forearm + gripper extension
    
    # 4. Vectorized Forward Kinematics
    r = a2_len * np.cos(theta2) + a34 * np.cos(theta2 + theta3)
    x = np.cos(theta1) * r
    y = np.sin(theta1) * r
    z = d1 + a2_len * np.sin(theta2) + a34 * np.sin(theta2 + theta3)
    
    points = np.vstack((x, y, z)).T
    
    # 5. Compute reach and dimension metrics
    # Radial distance from base origin (0, 0, 0)
    radial_dist_base = np.sqrt(x**2 + y**2 + z**2)
    max_reach_base = np.max(radial_dist_base)
    min_reach_base = np.min(radial_dist_base)
    
    # Kinematic reach from shoulder center (0, 0, d1)
    radial_dist_shoulder = np.sqrt(x**2 + y**2 + (z - d1)**2)
    max_reach_shoulder = np.max(radial_dist_shoulder)
    min_reach_shoulder = np.min(radial_dist_shoulder)
    
    # Horizontal reach in XY plane
    radial_dist_xy = np.sqrt(x**2 + y**2)
    max_reach_xy = np.max(radial_dist_xy)
    min_reach_xy = np.min(radial_dist_xy)
    
    # Heights
    max_z = np.max(z)
    min_z = np.min(z)
    
    # Workspace dimensions (bounding box ranges)
    x_range = [np.min(x), np.max(x)]
    y_range = [np.min(y), np.max(y)]
    z_range = [np.min(z), np.max(z)]
    
    bbox_vol = (x_range[1] - x_range[0]) * (y_range[1] - y_range[0]) * (z_range[1] - z_range[0])
    
    # Volume: Convex Hull
    hull = ConvexHull(points)
    convex_hull_vol = hull.volume
    
    # Volume: Voxelized volume (voxel size = 5.0 mm)
    voxel_size = 5.0
    voxels = np.round(points / voxel_size).astype(int)
    unique_voxels = np.unique(voxels, axis=0)
    voxel_vol = len(unique_voxels) * (voxel_size ** 3)
    
    # Format outputs in mm and liters
    # 1 liter = 1,000,000 mm^3
    print("\n=== Workspace Performance Metrics ===")
    print(f"Sampling Resolution: {step_deg} deg ({len(points):,} points)")
    print(f"Base Height (d1): {d1:.1f} mm")
    print(f"Link Lengths (a2, a3, a4): {a2_len:.1f}, {a3_len:.1f}, {a4_len:.1f} mm")
    print(f"Max Reach (from Origin): {max_reach_base:.2f} mm")
    print(f"Min Reach (from Origin): {min_reach_base:.2f} mm")
    print(f"Max Kinematic Reach (from Shoulder): {max_reach_shoulder:.2f} mm (Theoretical: {a2_len + a34:.1f} mm)")
    print(f"Min Kinematic Reach (from Shoulder): {min_reach_shoulder:.2f} mm")
    print(f"Max Horizontal Reach (XY Plane): {max_reach_xy:.2f} mm")
    print(f"Min Horizontal Reach (XY Plane): {min_reach_xy:.2f} mm")
    print(f"Max Reachable Height (Z): {max_z:.2f} mm")
    print(f"Min Reachable Height (Z): {min_z:.2f} mm (Note: extends below ground by {abs(min_z) if min_z < 0 else 0:.1f} mm)")
    print(f"Workspace Bounding Box: X [{x_range[0]:.1f}, {x_range[1]:.1f}], Y [{y_range[0]:.1f}, {y_range[1]:.1f}], Z [{z_range[0]:.1f}, {z_range[1]:.1f}] mm")
    print(f"Bounding Box Volume: {bbox_vol / 1e6:.4f} Liters ({bbox_vol:.1f} mm^3)")
    print(f"Convex Hull Volume: {convex_hull_vol / 1e6:.4f} Liters ({convex_hull_vol:.1f} mm^3)")
    print(f"Voxelized Workspace Volume (5mm voxels): {voxel_vol / 1e6:.4f} Liters ({voxel_vol:.1f} mm^3)")
    
    # 6. Figures Generation
    figures_dir = os.path.join(workspace_root, "Figures", "Workspace")
    os.makedirs(figures_dir, exist_ok=True)
    print(f"\nGenerating publication-quality figures in: {figures_dir}")
    
    # Matplotlib styling for academic publication
    plt.rcParams.update({
        'font.size': 10,
        'axes.labelsize': 11,
        'axes.titlesize': 12,
        'xtick.labelsize': 9,
        'ytick.labelsize': 9,
        'figure.titlesize': 13
    })
    
    # Select a subset of points for cleaner scatter plots (decimate for plotting speed and file size)
    decimate = 10
    x_plot = x[::decimate]
    y_plot = y[::decimate]
    z_plot = z[::decimate]
    
    # Color point cloud by height Z
    color_by = z_plot
    cmap_val = 'viridis'
    
    # Figure 1: Isometric View
    fig1 = plt.figure(figsize=(7, 6))
    ax1 = fig1.add_subplot(111, projection='3d')
    scatter1 = ax1.scatter(x_plot, y_plot, z_plot, c=color_by, s=1, cmap=cmap_val, alpha=0.6)
    ax1.set_xlabel('X (mm)')
    ax1.set_ylabel('Y (mm)')
    ax1.set_zlabel('Z (mm)')
    ax1.set_title('Robotic Arm Reachable Workspace - Isometric View')
    fig1.colorbar(scatter1, ax=ax1, label='Height Z (mm)', pad=0.1)
    ax1.view_init(elev=25, azim=45)
    plt.tight_layout()
    fig1_path = os.path.join(figures_dir, 'isometric_view.png')
    fig1.savefig(fig1_path, dpi=300)
    fig1.savefig(fig1_path.replace('.png', '.svg'))
    fig1.savefig(fig1_path.replace('.png', '.pdf'))
    plt.close(fig1)
    
    # Figure 2: Top View (XY)
    fig2, ax2 = plt.subplots(figsize=(6, 5.5))
    scatter2 = ax2.scatter(x_plot, y_plot, c=color_by, s=1, cmap=cmap_val, alpha=0.5)
    ax2.set_xlabel('X (mm)')
    ax2.set_ylabel('Y (mm)')
    ax2.set_title('Workspace Projection - Top View (XY Plane)')
    ax2.grid(True, linestyle='--', alpha=0.5)
    ax2.set_aspect('equal', 'box')
    fig2.colorbar(scatter2, ax=ax2, label='Height Z (mm)')
    plt.tight_layout()
    fig2_path = os.path.join(figures_dir, 'top_view.png')
    fig2.savefig(fig2_path, dpi=300)
    fig2.savefig(fig2_path.replace('.png', '.svg'))
    fig2.savefig(fig2_path.replace('.png', '.pdf'))
    plt.close(fig2)
    
    # Figure 3: Front View (XZ)
    fig3, ax3 = plt.subplots(figsize=(6, 5.5))
    # In front view, color by base angle (or Y coordinate) to show sweep depth
    scatter3 = ax3.scatter(x_plot, z_plot, c=y_plot, s=1, cmap='coolwarm', alpha=0.5)
    ax3.set_xlabel('X (mm)')
    ax3.set_ylabel('Z (mm)')
    ax3.set_title('Workspace Projection - Front View (XZ Plane)')
    ax3.grid(True, linestyle='--', alpha=0.5)
    ax3.set_aspect('equal', 'box')
    fig3.colorbar(scatter3, ax=ax3, label='Depth Y (mm)')
    plt.tight_layout()
    fig3_path = os.path.join(figures_dir, 'front_view.png')
    fig3.savefig(fig3_path, dpi=300)
    fig3.savefig(fig3_path.replace('.png', '.svg'))
    fig3.savefig(fig3_path.replace('.png', '.pdf'))
    plt.close(fig3)
    
    # Figure 4: Side View (YZ)
    fig4, ax4 = plt.subplots(figsize=(6, 5.5))
    scatter4 = ax4.scatter(y_plot, z_plot, c=x_plot, s=1, cmap='coolwarm', alpha=0.5)
    ax4.set_xlabel('Y (mm)')
    ax4.set_ylabel('Z (mm)')
    ax4.set_title('Workspace Projection - Side View (YZ Plane)')
    ax4.grid(True, linestyle='--', alpha=0.5)
    ax4.set_aspect('equal', 'box')
    fig4.colorbar(scatter4, ax=ax4, label='Offset X (mm)')
    plt.tight_layout()
    fig4_path = os.path.join(figures_dir, 'side_view.png')
    fig4.savefig(fig4_path, dpi=300)
    fig4.savefig(fig4_path.replace('.png', '.svg'))
    fig4.savefig(fig4_path.replace('.png', '.pdf'))
    plt.close(fig4)
    
    print("Workspace figures generated successfully.")

if __name__ == "__main__":
    main()
