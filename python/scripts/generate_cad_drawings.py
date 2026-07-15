import os
import sys
import matplotlib.pyplot as plt
import matplotlib.patches as patches

# Resolve paths
script_dir = os.path.dirname(os.path.abspath(__file__))
python_dir = os.path.dirname(script_dir)
workspace_root = os.path.dirname(python_dir)
cad_dir = os.path.join(workspace_root, "CAD")
os.makedirs(cad_dir, exist_ok=True)

def save_cad_sheet(fig, filename):
    png_path = os.path.join(cad_dir, f"{filename}.png")
    svg_path = os.path.join(cad_dir, f"{filename}.svg")
    pdf_path = os.path.join(cad_dir, f"{filename}.pdf")
    fig.savefig(png_path, dpi=300)
    fig.savefig(svg_path)
    fig.savefig(pdf_path)
    plt.close(fig)
    print(f"Generated CAD Drawing: {filename} (PNG, SVG, PDF)")

def generate_base_riser_drawing():
    fig, ax = plt.subplots(figsize=(7, 5.5))
    ax.set_aspect('equal')
    
    # Draw base riser
    # Main block: 100mm height, 40mm width
    ax.add_patch(patches.Rectangle((30, 10), 40, 100, edgecolor='black', facecolor='lightgray', lw=2))
    # Bottom mounting flange: 80mm width, 10mm height
    ax.add_patch(patches.Rectangle((10, 10), 80, 10, edgecolor='black', facecolor='gray', lw=2))
    
    # Mounting holes
    ax.scatter(18, 15, color='white', edgecolor='black', s=60, zorder=5)
    ax.scatter(82, 15, color='white', edgecolor='black', s=60, zorder=5)
    
    # Dimension arrows & labels
    # Height dimension
    ax.annotate('', xy=(8, 110), xytext=(8, 10), arrowprops=dict(arrowstyle="<->", color='black'))
    ax.text(2, 60, '100 mm\n(d1)', ha='center', fontsize=9)
    # Width dimension
    ax.annotate('', xy=(30, 115), xytext=(70, 115), arrowprops=dict(arrowstyle="<->", color='black'))
    ax.text(50, 118, '40 mm', ha='center', fontsize=9)
    # Flange width
    ax.annotate('', xy=(10, 3), xytext=(90, 3), arrowprops=dict(arrowstyle="<->", color='black'))
    ax.text(50, -3, '80 mm', ha='center', fontsize=9)
    
    # Coordinate system overlay
    ax.scatter(50, 110, color='red', s=80, zorder=10) # Shoulder joint pivot
    ax.annotate('', xy=(50, 125), xytext=(50, 110), arrowprops=dict(arrowstyle="->", color='blue', lw=1.5))
    ax.annotate('', xy=(65, 110), xytext=(50, 110), arrowprops=dict(arrowstyle="->", color='red', lw=1.5))
    ax.text(52, 126, 'Z0', color='blue', fontweight='bold', fontsize=10)
    ax.text(66, 108, 'X0', color='red', fontweight='bold', fontsize=10)
    
    ax.set_xlim(-10, 110)
    ax.set_ylim(-15, 140)
    ax.set_title('Base Riser Column (Dimensioned Drawing)\nMaterial: 3D Printed PLA | Units: mm', fontsize=11, fontweight='bold')
    ax.axis('off')
    plt.tight_layout()
    save_cad_sheet(fig, "Drawing1_Base_Riser")

def generate_upper_arm_drawing():
    fig, ax = plt.subplots(figsize=(8, 5.0))
    ax.set_aspect('equal')
    
    # Link: 120mm center-to-center. Total length ~150mm. Width 25mm.
    # Center-to-center line
    ax.plot([15, 135], [25, 25], 'r--', alpha=0.6)
    
    # Draw bracket shape
    ax.add_patch(patches.Rectangle((5, 12.5), 140, 25, edgecolor='black', facecolor='lightgray', lw=2))
    
    # Pivot holes
    ax.scatter(15, 25, color='white', edgecolor='black', s=100, zorder=5)
    ax.scatter(135, 25, color='white', edgecolor='black', s=100, zorder=5)
    
    # Servo motor outline: 40mm x 20mm
    ax.add_patch(patches.Rectangle((45, 15), 40, 20, edgecolor='blue', facecolor='#e6f2ff', ls='--', lw=1.5))
    ax.text(65, 25, 'Shoulder Servo\n(Mounting Slot)', ha='center', va='center', color='blue', fontsize=8)
    
    # Dimensioning
    # Center-to-center distance
    ax.annotate('', xy=(15, 45), xytext=(135, 45), arrowprops=dict(arrowstyle="<->", color='black'))
    ax.text(75, 48, '120.0 mm Center-to-Center (a2)', ha='center', fontsize=9, fontweight='bold')
    # Link thickness
    ax.annotate('', xy=(145, 12.5), xytext=(145, 37.5), arrowprops=dict(arrowstyle="<->", color='black'))
    ax.text(152, 25, '25 mm', va='center', fontsize=9)
    
    # Coordinates frame overlay (Shoulder)
    ax.scatter(15, 25, color='red', s=60, zorder=10)
    ax.annotate('', xy=(15, 40), xytext=(15, 25), arrowprops=dict(arrowstyle="->", color='blue', lw=1.5))
    ax.annotate('', xy=(30, 25), xytext=(15, 25), arrowprops=dict(arrowstyle="->", color='red', lw=1.5))
    ax.text(17, 39, 'Z1', color='blue', fontsize=9)
    ax.text(31, 23, 'X1', color='red', fontsize=9)
    
    ax.set_xlim(-10, 170)
    ax.set_ylim(-5, 60)
    ax.set_title('Upper Arm Link (Dimensioned Drawing)\nMaterial: 3D Printed PLA | Units: mm', fontsize=11, fontweight='bold')
    ax.axis('off')
    plt.tight_layout()
    save_cad_sheet(fig, "Drawing2_Upper_Arm")

def generate_forearm_drawing():
    fig, ax = plt.subplots(figsize=(8, 5.0))
    ax.set_aspect('equal')
    
    # Link: 120mm center-to-center. Total length ~150mm.
    ax.plot([15, 135], [25, 25], 'r--', alpha=0.6)
    
    # Draw bracket shape
    ax.add_patch(patches.Rectangle((5, 12.5), 140, 25, edgecolor='black', facecolor='lightgray', lw=2))
    
    # Pivot holes
    ax.scatter(15, 25, color='white', edgecolor='black', s=100, zorder=5)
    ax.scatter(135, 25, color='white', edgecolor='black', s=100, zorder=5)
    
    # Dimensioning
    ax.annotate('', xy=(15, 45), xytext=(135, 45), arrowprops=dict(arrowstyle="<->", color='black'))
    ax.text(75, 48, '120.0 mm Center-to-Center (a3)', ha='center', fontsize=9, fontweight='bold')
    # Link thickness
    ax.annotate('', xy=(145, 12.5), xytext=(145, 37.5), arrowprops=dict(arrowstyle="<->", color='black'))
    ax.text(152, 25, '25 mm', va='center', fontsize=9)
    
    # Coordinates frame overlay (Elbow)
    ax.scatter(15, 25, color='red', s=60, zorder=10)
    ax.annotate('', xy=(15, 40), xytext=(15, 25), arrowprops=dict(arrowstyle="->", color='blue', lw=1.5))
    ax.annotate('', xy=(30, 25), xytext=(15, 25), arrowprops=dict(arrowstyle="->", color='red', lw=1.5))
    ax.text(17, 39, 'Z2', color='blue', fontsize=9)
    ax.text(31, 23, 'X2', color='red', fontsize=9)
    
    ax.set_xlim(-10, 170)
    ax.set_ylim(-5, 60)
    ax.set_title('Forearm Link (Dimensioned Drawing)\nMaterial: 3D Printed PLA | Units: mm', fontsize=11, fontweight='bold')
    ax.axis('off')
    plt.tight_layout()
    save_cad_sheet(fig, "Drawing3_Forearm")

def generate_gripper_drawing():
    fig, ax = plt.subplots(figsize=(7, 6.0))
    ax.set_aspect('equal')
    
    # Draw gripper: 50mm length, 40mm width (when open)
    # Gripper base block
    ax.add_patch(patches.Rectangle((10, 20), 20, 40, edgecolor='black', facecolor='lightgray', lw=2))
    # Gripper fingers (claws)
    # Finger 1
    ax.plot([30, 50, 60], [25, 25, 32], 'k-', lw=3)
    # Finger 2
    ax.plot([30, 50, 60], [55, 55, 48], 'k-', lw=3)
    
    # Servo outline inside gripper
    ax.add_patch(patches.Rectangle((12, 25), 16, 30, edgecolor='blue', facecolor='#e6f2ff', ls='--', lw=1.2))
    ax.text(20, 40, 'Gripper\nServo', ha='center', va='center', color='blue', fontsize=8)
    
    # Dimensioning
    # Length
    ax.annotate('', xy=(10, 5), xytext=(60, 5), arrowprops=dict(arrowstyle="<->", color='black'))
    ax.text(35, -2, '50.0 mm (a4: Gripper Length)', ha='center', fontsize=9, fontweight='bold')
    # Width
    ax.annotate('', xy=(65, 20), xytext=(65, 60), arrowprops=dict(arrowstyle="<->", color='black'))
    ax.text(72, 40, '40 mm\n(Span)', va='center', fontsize=9)
    
    # Coordinate system overlay (Wrist)
    ax.scatter(10, 40, color='red', s=60, zorder=10)
    ax.annotate('', xy=(10, 55), xytext=(10, 40), arrowprops=dict(arrowstyle="->", color='blue', lw=1.5))
    ax.annotate('', xy=(25, 40), xytext=(10, 40), arrowprops=dict(arrowstyle="->", color='red', lw=1.5))
    ax.text(12, 54, 'Z3', color='blue', fontsize=9)
    ax.text(26, 38, 'X3', color='red', fontsize=9)
    
    ax.set_xlim(-5, 90)
    ax.set_ylim(-10, 75)
    ax.set_title('End-Effector Gripper Assembly (Dimensioned Drawing)\nMaterial: Acrylic/PLA | Units: mm', fontsize=11, fontweight='bold')
    ax.axis('off')
    plt.tight_layout()
    save_cad_sheet(fig, "Drawing4_Gripper")

def main():
    print("=== CAD Specifications Drawings Generation Started ===")
    generate_base_riser_drawing()
    generate_upper_arm_drawing()
    generate_forearm_drawing()
    generate_gripper_drawing()
    print("=== CAD Drawings Generation Successfully Completed ===")

if __name__ == "__main__":
    main()
