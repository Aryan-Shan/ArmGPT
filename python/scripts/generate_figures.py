import os
import sys
import matplotlib.pyplot as plt
import matplotlib.patches as patches

# Resolve paths
script_dir = os.path.dirname(os.path.abspath(__file__))
python_dir = os.path.dirname(script_dir)
workspace_root = os.path.dirname(python_dir)
figures_dir = os.path.join(workspace_root, "Figures")
os.makedirs(figures_dir, exist_ok=True)

def save_plot(fig, filename):
    png_path = os.path.join(figures_dir, f"{filename}.png")
    svg_path = os.path.join(figures_dir, f"{filename}.svg")
    pdf_path = os.path.join(figures_dir, f"{filename}.pdf")
    fig.savefig(png_path, dpi=300)
    fig.savefig(svg_path)
    fig.savefig(pdf_path)
    plt.close(fig)
    print(f"Generated Figure: {filename} (PNG, SVG, PDF)")

def save_mermaid(filename, source):
    mmd_path = os.path.join(figures_dir, f"{filename}.mmd")
    with open(mmd_path, "w") as f:
        f.write(source)
    print(f"Generated Mermaid source: {filename}.mmd")

def generate_figure1():
    # Figure 1: Overall Robot Schematic
    fig, ax = plt.subplots(figsize=(6, 5))
    ax.plot([0, 10], [1, 1], 'k-', lw=3, label='Mounting Table') # Ground
    ax.plot([5, 5], [1, 3], 'gray', lw=8) # Base Column
    ax.plot([5, 8], [3, 6], 'blue', lw=6) # Upper Arm
    ax.plot([8, 10], [6, 4], 'green', lw=5) # Forearm
    ax.plot([10, 10.5], [4, 3.5], 'orange', lw=4) # Gripper
    
    # Joints
    ax.scatter(5, 3, color='red', s=150, zorder=5, label='Joints') # Shoulder
    ax.scatter(8, 6, color='red', s=150, zorder=5) # Elbow
    ax.scatter(10, 4, color='black', s=80, zorder=5) # Wrist/Gripper base
    
    # Annotations
    ax.text(5.2, 2.0, '$d_1 = 100$ mm', fontsize=10)
    ax.text(6.0, 4.8, '$a_2 = 120$ mm', fontsize=10, color='blue')
    ax.text(9.2, 5.2, '$a_3 = 120$ mm', fontsize=10, color='green')
    ax.text(10.4, 3.8, '$a_4 = 50$ mm', fontsize=10, color='orange')
    
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 8)
    ax.set_title('Figure 1: Overall Robot Schematic')
    ax.axis('off')
    plt.tight_layout()
    save_plot(fig, "Figure1_Overall_Robot")

def generate_figure2():
    # Figure 2: Mechanical Joint-Link Architecture
    fig, ax = plt.subplots(figsize=(6, 5))
    ax.plot([1, 9], [1, 1], 'k-', lw=2) # Ground
    # Draw cylinder for base yaw
    ax.add_patch(patches.Rectangle((4.5, 1), 1, 1.5, edgecolor='black', facecolor='lightgray', hatch='//'))
    # Draw links as rectangles
    ax.add_patch(patches.FancyBboxPatch((4.7, 2.5), 0.6, 2.0, boxstyle="round,pad=0.1", edgecolor='blue', facecolor='lightblue'))
    ax.add_patch(patches.FancyBboxPatch((5.5, 4.7), 2.5, 0.4, boxstyle="round,pad=0.1", edgecolor='green', facecolor='lightgreen'))
    
    # Joints as pivots
    ax.scatter(5, 2.5, color='red', s=100, zorder=5) # Shoulder
    ax.scatter(5.5, 4.9, color='red', s=100, zorder=5) # Elbow
    
    ax.text(5.2, 1.7, 'Base Yaw ($J_1$)', fontsize=10)
    ax.text(5.3, 2.7, 'Shoulder Pitch ($J_2$)', fontsize=10)
    ax.text(5.8, 5.2, 'Elbow Pitch ($J_3$)', fontsize=10)
    
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 6)
    ax.set_title('Figure 2: Mechanical Architecture')
    ax.axis('off')
    plt.tight_layout()
    save_plot(fig, "Figure2_Mechanical_Architecture")

def generate_figure3():
    # Figure 3: Joint Numbering
    fig, ax = plt.subplots(figsize=(6, 5))
    # Line sketch
    ax.plot([5, 5], [1, 2.5], 'k-', lw=2)
    ax.plot([5, 7], [2.5, 4.5], 'k-', lw=2)
    ax.plot([7, 9], [4.5, 3.5], 'k-', lw=2)
    
    ax.scatter(5, 1, color='blue', s=120, zorder=5)
    ax.scatter(5, 2.5, color='blue', s=120, zorder=5)
    ax.scatter(7, 4.5, color='blue', s=120, zorder=5)
    ax.scatter(9, 3.5, color='orange', s=100, zorder=5)
    
    ax.text(5.3, 1.0, 'Joint 1 (Base Yaw)', fontsize=10, fontweight='bold')
    ax.text(5.3, 2.5, 'Joint 2 (Shoulder Pitch)', fontsize=10, fontweight='bold')
    ax.text(7.3, 4.5, 'Joint 3 (Elbow Pitch)', fontsize=10, fontweight='bold')
    ax.text(9.3, 3.5, 'End-Effector (Gripper)', fontsize=10, fontweight='bold')
    
    ax.set_xlim(2, 11)
    ax.set_ylim(0, 6)
    ax.set_title('Figure 3: Joint Numbering and Terminology')
    ax.axis('off')
    plt.tight_layout()
    save_plot(fig, "Figure3_Joint_Numbering")

def generate_figure4():
    # Figure 4: Coordinate Frames
    fig, ax = plt.subplots(figsize=(6, 5))
    # Draw simple frame origins
    origins = [(5, 1), (5, 3), (8, 5), (10, 4)]
    labels = ['Frame 0 (Base)', 'Frame 1 (Shoulder)', 'Frame 2 (Elbow)', 'Frame EE (Gripper)']
    
    ax.plot([5, 5, 8, 10], [1, 3, 5, 4], 'gray', alpha=0.5, lw=3)
    
    # Draw axes
    for idx, (x, y) in enumerate(origins):
        ax.scatter(x, y, color='black', s=80, zorder=5)
        # Z axis (blue, vertical/axis of rotation)
        ax.annotate('', xy=(x, y+0.8), xytext=(x, y), arrowprops=dict(arrowstyle="->", color='blue', lw=2))
        # X axis (red, normal)
        ax.annotate('', xy=(x+0.8, y), xytext=(x, y), arrowprops=dict(arrowstyle="->", color='red', lw=2))
        
        ax.text(x-0.2, y-0.4, labels[idx], fontsize=9)
        ax.text(x+0.9, y-0.15, f'$X_{idx}$', color='red', fontsize=10)
        ax.text(x-0.4, y+0.8, f'$Z_{idx}$', color='blue', fontsize=10)
        
    ax.set_xlim(3, 12)
    ax.set_ylim(0, 7)
    ax.set_title('Figure 4: Coordinate Frames (DH Convention)')
    ax.axis('off')
    plt.tight_layout()
    save_plot(fig, "Figure4_Coordinate_Frames")

def generate_figure5():
    # Figure 5: Denavit-Hartenberg Parameter Mapping
    fig, ax = plt.subplots(figsize=(6, 5))
    # Two offset axes
    ax.annotate('', xy=(2, 4.5), xytext=(2, 0.5), arrowprops=dict(arrowstyle="->", color='blue', lw=2))
    ax.annotate('', xy=(8, 4.5), xytext=(8, 1.5), arrowprops=dict(arrowstyle="->", color='blue', lw=2))
    
    # Common normal
    ax.plot([2, 8], [2.5, 2.5], 'r--', lw=2)
    ax.annotate('', xy=(8, 2.5), xytext=(2, 2.5), arrowprops=dict(arrowstyle="->", color='red', lw=2))
    
    ax.text(1.5, 4.2, '$Z_{i-1}$', color='blue', fontsize=12)
    ax.text(8.2, 4.2, '$Z_i$', color='blue', fontsize=12)
    ax.text(4.8, 2.7, '$X_i$ (Common Normal)', color='red', fontsize=10)
    
    # Label parameters
    ax.text(2.2, 1.5, '$d_i$ (Link Offset)', fontsize=9)
    ax.text(5.0, 2.1, '$a_i$ (Link Length)', fontsize=9)
    ax.text(8.2, 2.0, '$\\alpha_i$ (Link Twist)', fontsize=9)
    ax.text(1.2, 0.8, '$\\theta_i$ (Joint Angle)', fontsize=9)
    
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 5)
    ax.set_title('Figure 5: DH Parameter Assignment Definition')
    ax.axis('off')
    plt.tight_layout()
    save_plot(fig, "Figure5_DH_Parameter_Assignment")

def generate_figure6():
    # Figure 6: Kinematic Chain
    fig, ax = plt.subplots(figsize=(8, 2.5))
    boxes = [
        "Frame 0\n(Base)",
        "A1_0\n(Base Yaw)",
        "Frame 1\n(Shoulder)",
        "A2_1\n(Shoulder Pitch)",
        "Frame 2\n(Elbow)",
        "A3_2\n(Elbow Pitch)",
        "Frame 3\n(Wrist)",
        "Aee_3\n(EE Translation)",
        "Frame EE\n(Tip)"
    ]
    
    x = 1.0
    for idx, text in enumerate(boxes):
        is_frame = "Frame" in text
        facecolor = 'lightblue' if is_frame else 'lightgreen'
        ax.add_patch(patches.Rectangle((x, 0.5), 1.5, 1.2, edgecolor='black', facecolor=facecolor))
        ax.text(x + 0.75, 1.1, text, ha='center', va='center', fontsize=8, fontweight='bold')
        
        if idx < len(boxes) - 1:
            ax.annotate('', xy=(x+2.0, 1.1), xytext=(x+1.5, 1.1), arrowprops=dict(arrowstyle="->", color='black', lw=1.5))
        x += 2.2
        
    ax.set_xlim(0, x - 0.5)
    ax.set_ylim(0, 2.2)
    ax.axis('off')
    plt.tight_layout()
    save_plot(fig, "Figure6_Kinematic_Chain")
    
    # Save Mermaid version
    mmd_src = """graph LR
    F0[Frame 0: Base] -->|A1_0: Base Yaw| F1[Frame 1: Shoulder]
    F1 -->|A2_1: Shoulder Pitch| F2[Frame 2: Elbow]
    F2 -->|A3_2: Elbow Pitch| F3[Frame 3: Wrist]
    F3 -->|Aee_3: Translation| FEE[Frame EE: Gripper Tip]
    
    classDef frame fill:#d9edf7,stroke:#31708f,stroke-width:2px;
    classDef transform fill:#dff0d8,stroke:#3c763d,stroke-width:2px;
    class F0,F1,F2,F3,FEE frame;
    """
    save_mermaid("Figure6_Kinematic_Chain", mmd_src)

def generate_figure7():
    # Figure 7: System Architecture
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.add_patch(patches.Rectangle((0.5, 0.5), 2.0, 3.0, edgecolor='blue', facecolor='#e6f2ff', lw=2))
    ax.text(1.5, 3.2, 'HOST PC\n(Python Execution)', ha='center', fontsize=10, fontweight='bold')
    ax.text(1.5, 2.0, '- UI Key Monitor\n- FK Modeler\n- Trajectory Planner\n- Serial Driver', ha='center', fontsize=8)
    
    ax.add_patch(patches.Rectangle((4.5, 0.5), 2.0, 3.0, edgecolor='green', facecolor='#e6ffe6', lw=2))
    ax.text(5.5, 3.2, 'MICROCONTROLLER\n(Arduino Firmware)', ha='center', fontsize=10, fontweight='bold')
    ax.text(5.5, 2.0, '- Serial Buffer (\n)\n- Packet Parser\n- Joint Constraint\n- PWM Gen (Servo.h)', ha='center', fontsize=8)
    
    # Power and Actuators
    ax.add_patch(patches.Rectangle((7.5, 2.2), 1.5, 1.2, edgecolor='orange', facecolor='#fff5e6', lw=1.5))
    ax.text(8.25, 2.8, 'Hobby Servos\n(SG90/MG996R)', ha='center', fontsize=8, fontweight='bold')
    
    ax.add_patch(patches.Rectangle((7.5, 0.5), 1.5, 1.2, edgecolor='red', facecolor='#ffe6e6', lw=1.5))
    ax.text(8.25, 1.1, 'External Power\n(5V/6V DC)', ha='center', fontsize=8, fontweight='bold')
    
    # Connections
    ax.annotate('USB-UART Serial\n(115200 Baud)', xy=(4.5, 2.0), xytext=(2.5, 2.0), arrowprops=dict(arrowstyle="<->", color='black', lw=1.5), ha='center', fontsize=8)
    ax.annotate('PWM\nSignals', xy=(7.5, 2.8), xytext=(6.5, 2.8), arrowprops=dict(arrowstyle="->", color='black', lw=1.5), ha='center', fontsize=8)
    ax.annotate('5V/6V\nPower', xy=(8.25, 2.2), xytext=(8.25, 1.7), arrowprops=dict(arrowstyle="->", color='red', lw=1.5), ha='center', fontsize=8)
    ax.annotate('GND', xy=(6.5, 1.1), xytext=(7.5, 1.1), arrowprops=dict(arrowstyle="->", color='black', lw=1.5), ha='center', fontsize=8)
    
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 4)
    ax.axis('off')
    plt.tight_layout()
    save_plot(fig, "Figure7_System_Architecture")
    
    mmd_src = """graph TD
    subgraph Host PC
        UI[Keyboard UI] --> FK[FK Calculator]
        FK --> TP[Trajectory Planner]
        TP --> SC[Serial Controller]
    end
    subgraph Arduino Microcontroller
        SR[Serial Receiver] --> SP[sscanf Parser]
        SP --> CL[Constrain Limit]
        CL --> PWM[PWM Servo Driver]
    end
    SC <-->|USB-UART 115200 Baud| SR
    PWM -->|50Hz Signal| Servos[4x RC Servos]
    Power[5V/6V External Supply] -.->|Direct Power| Servos
    Power -.->|Common Ground| Arduino
    """
    save_mermaid("Figure7_System_Architecture", mmd_src)

def generate_figure8():
    # Figure 8: Control Pipeline
    fig, ax = plt.subplots(figsize=(8, 4))
    boxes = [
        "Keyboard UI\nKeypress Polling",
        "Target Pose\nJoint Updates",
        "Clamping\nLocal limits",
        "Serial write\nASCII String",
        "Arduino Read\nreadStringUntil",
        "sscanf\nInteger extraction",
        "constrain()\nArduino Limits",
        "Servo.write()\nHardware PWM"
    ]
    
    x = 0.5
    y = 2.5
    for idx, text in enumerate(boxes):
        is_host = idx < 4
        facecolor = '#e6f2ff' if is_host else '#e6ffe6'
        edgecolor = 'blue' if is_host else 'green'
        
        ax.add_patch(patches.Rectangle((x, y), 1.5, 1.0, edgecolor=edgecolor, facecolor=facecolor))
        ax.text(x + 0.75, y + 0.5, text, ha='center', va='center', fontsize=8, fontweight='bold')
        
        if idx == 3:
            # Drop down to next row
            ax.annotate('Serial Tx\n(COM)', xy=(x+0.75, 1.5), xytext=(x+0.75, 2.5), arrowprops=dict(arrowstyle="->", color='orange', lw=2), ha='center', va='center', fontsize=8)
            y = 0.5
            # We keep same x
        elif idx == 7:
            pass # end
        else:
            if y == 2.5:
                ax.annotate('', xy=(x+2.0, y+0.5), xytext=(x+1.5, y+0.5), arrowprops=dict(arrowstyle="->", color='black', lw=1.5))
                x += 2.0
            else:
                # bottom row goes right-to-left or we reposition
                # Let's write them left to right but on row 2
                ax.annotate('', xy=(x, y+0.5), xytext=(x-0.5, y+0.5), arrowprops=dict(arrowstyle="<-", color='black', lw=1.5))
                x -= 2.0
                
    ax.text(0.5, 3.7, 'High-Level Execution (Host PC)', color='blue', fontsize=10, fontweight='bold')
    ax.text(0.5, 1.7, 'Low-Level Execution (Arduino)', color='green', fontsize=10, fontweight='bold')
    
    ax.set_xlim(0, 9)
    ax.set_ylim(0, 4)
    ax.axis('off')
    plt.tight_layout()
    save_plot(fig, "Figure8_Control_Pipeline")
    
    mmd_src = """sequenceDiagram
    autonumber
    actor Operator
    participant Host as Python Host
    participant MCU as Arduino MCU
    participant Actuator as RC Servos
    
    Operator->>Host: Press Arrow/W/S/A/D keys
    Host->>Host: Increment angle & clamp to config limits
    Host->>Host: Check if package matches last_packet
    Note over Host: Suppresses redundant packages
    Host->>MCU: Transmit "base,arm1,arm2,gripper\\n" via UART
    MCU->>MCU: Buffer check & readStringUntil('\\n')
    MCU->>MCU: Parse CSV using sscanf()
    MCU->>MCU: Secondary constrain() limit checks
    MCU->>Actuator: Servo.write(angle) -> Hardware PWM
    Note over Actuator: Link reaches coordinate
    """
    save_mermaid("Figure8_Control_Pipeline", mmd_src)

def generate_figure9():
    # Figure 9: Software Architecture
    fig, ax = plt.subplots(figsize=(6, 4))
    # Python files
    ax.add_patch(patches.Rectangle((0.5, 2.0), 2.2, 1.5, edgecolor='blue', facecolor='#e6f2ff', lw=1.5))
    ax.text(1.6, 3.2, 'python/main.py', ha='center', fontsize=9, fontweight='bold')
    ax.text(1.6, 2.4, '- Event Loop (50Hz)\n- Keyboard monitor\n- Mode selector', ha='center', fontsize=7)
    
    ax.add_patch(patches.Rectangle((3.2, 2.2), 2.2, 1.3, edgecolor='blue', facecolor='#e6f2ff', lw=1.5))
    ax.text(4.3, 3.2, 'python/kinematics/', ha='center', fontsize=9, fontweight='bold')
    ax.text(4.3, 2.5, 'fk.py (DH solver)\ntrajectory.py (spline)', ha='center', fontsize=7)
    
    ax.add_patch(patches.Rectangle((3.2, 0.5), 2.2, 1.2, edgecolor='blue', facecolor='#e6f2ff', lw=1.5))
    ax.text(4.3, 1.4, 'python/config.py', ha='center', fontsize=9, fontweight='bold')
    ax.text(4.3, 0.8, 'Link lengths & angles', ha='center', fontsize=7)
    
    ax.add_patch(patches.Rectangle((0.5, 0.5), 2.2, 1.2, edgecolor='blue', facecolor='#e6f2ff', lw=1.5))
    ax.text(1.6, 1.4, 'serial_controller.py', ha='center', fontsize=9, fontweight='bold')
    ax.text(1.6, 0.8, 'RobotSerial helper', ha='center', fontsize=7)
    
    # Connect modules
    ax.annotate('', xy=(3.2, 2.8), xytext=(2.7, 2.8), arrowprops=dict(arrowstyle="->", color='black'))
    ax.annotate('', xy=(1.6, 1.7), xytext=(1.6, 2.0), arrowprops=dict(arrowstyle="<-", color='black'))
    ax.annotate('', xy=(3.2, 1.1), xytext=(2.7, 1.1), arrowprops=dict(arrowstyle="<-", color='black'))
    ax.annotate('', xy=(4.3, 1.7), xytext=(4.3, 2.2), arrowprops=dict(arrowstyle="->", color='black'))
    
    ax.set_xlim(0, 6)
    ax.set_ylim(0, 4)
    ax.axis('off')
    plt.tight_layout()
    save_plot(fig, "Figure9_Software_Architecture")
    
    mmd_src = """graph TD
    main[python/main.py: Loop & Keypresses] -->|Imports| config[python/config.py: Constants]
    main -->|Commands| serial[python/serial_controller.py: RobotSerial]
    main -->|Evaluates| kinematics[python/kinematics/__init__.py]
    subgraph python/kinematics/ package
        kinematics --> fk[fk.py: Forward Kinematics DH]
        kinematics --> traj[trajectory.py: Cubic Splines]
    end
    fk -->|Imports| config
    traj -->|Imports| config
    """
    save_mermaid("Figure9_Software_Architecture", mmd_src)

def generate_figure10():
    # Figure 10: Serial Communication Frame
    fig, ax = plt.subplots(figsize=(8, 3))
    # Frame blocks
    # base,arm1,arm2,gripper\n
    fields = [
        "Base angle\n(e.g., '120')",
        ",",
        "Arm 1 angle\n(e.g., '60')",
        ",",
        "Arm 2 angle\n(e.g., '90')",
        ",",
        "Gripper angle\n(e.g., '120')",
        "\\n"
    ]
    
    x = 0.5
    for idx, text in enumerate(fields):
        is_val = idx % 2 == 0 and idx < 7
        is_comma = text == ","
        facecolor = '#e6f2ff' if is_val else ('#ffffe6' if is_comma else '#ffe6e6')
        width = 1.6 if is_val else 0.4
        
        ax.add_patch(patches.Rectangle((x, 1.0), width, 1.0, edgecolor='black', facecolor=facecolor))
        ax.text(x + width/2.0, 1.5, text, ha='center', va='center', fontsize=8, fontweight='bold')
        x += width + 0.1
        
    ax.text(0.5, 2.3, 'ASCII Comma-Separated Values (CSV) Serial Data Frame Format', fontsize=10, fontweight='bold')
    ax.set_xlim(0, x + 0.5)
    ax.set_ylim(0, 3)
    ax.axis('off')
    plt.tight_layout()
    save_plot(fig, "Figure10_Serial_Communication")
    
    mmd_src = """graph LR
    P[Serial Packet] --> F1[Base Value]
    P --> C1[,]
    P --> F2[Arm 1 Value]
    P --> C2[,]
    P --> F3[Arm 2 Value]
    P --> C3[,]
    P --> F4[Gripper Value]
    P --> T[\\n Terminator]
    """
    save_mermaid("Figure10_Serial_Communication", mmd_src)

def generate_figure13():
    # Figure 13: Experimental Workflow
    fig, ax = plt.subplots(figsize=(8, 4))
    
    # 4 experiment paths
    exps = [
        "1. Joint Repeatability\nPose A <-> B (20 cycles)\nLog deviations in CSV",
        "2. EE Repeatability\nGrid Paper Marking (20 cycles)\nLog X/Y coordinates in CSV",
        "3. Comm Latency\nUART diagnostics (100 runs)\nAuto-logs write time",
        "4. Motion Accuracy\nCommand steps (15/30 deg)\nLog physical offsets in CSV",
        "5. Payload Capacity\nLoad hanging (0-250g)\nLog stability status in CSV"
    ]
    
    y = 3.0
    for text in exps:
        ax.add_patch(patches.Rectangle((0.5, y), 2.8, 0.7, edgecolor='orange', facecolor='#fff5e6'))
        ax.text(1.9, y + 0.35, text, ha='center', va='center', fontsize=7, fontweight='bold')
        
        # Arrows to processing block
        ax.annotate('', xy=(3.8, 2.0), xytext=(3.3, y + 0.35), arrowprops=dict(arrowstyle="->", color='black', lw=1.2))
        y -= 0.75
        
    # Processing Block
    ax.add_patch(patches.Rectangle((3.8, 1.2), 1.8, 1.6, edgecolor='blue', facecolor='#e6f2ff'))
    ax.text(4.7, 2.0, "DATA PROCESSOR\nprocess_experiments.py\n\nReads CSV data\nComputes Mean & σ\nISO 9283 Precision", ha='center', va='center', fontsize=7, fontweight='bold')
    
    # Deliverables
    ax.add_patch(patches.Rectangle((6.2, 2.1), 1.8, 0.9, edgecolor='green', facecolor='#e6ffe6'))
    ax.text(7.1, 2.55, "Figures/Experiments/\n- ee_scatter_plot.png\n- joint_dev_hist.png", ha='center', va='center', fontsize=7)
    
    ax.add_patch(patches.Rectangle((6.2, 0.8), 1.8, 0.9, edgecolor='green', facecolor='#e6ffe6'))
    ax.text(7.1, 1.25, "Documentation/\nexperimental_validation.md\n(Completed Tables)", ha='center', va='center', fontsize=7)
    
    ax.annotate('', xy=(6.2, 2.55), xytext=(5.6, 2.1), arrowprops=dict(arrowstyle="->", color='black', lw=1.5))
    ax.annotate('', xy=(6.2, 1.25), xytext=(5.6, 1.9), arrowprops=dict(arrowstyle="->", color='black', lw=1.5))
    
    ax.text(0.5, 3.8, 'Experimental Diagnostics Pipeline Workflow', fontsize=11, fontweight='bold')
    ax.set_xlim(0, 8.5)
    ax.set_ylim(0, 4)
    ax.axis('off')
    plt.tight_layout()
    save_plot(fig, "Figure13_Experimental_Workflow")
    
    mmd_src = """graph TD
    subgraph Data Acquisition
        E1[1. Joint Repeatability: 20 cycles] -->|Log measured angles| CSV1[joint_repeatability.csv]
        E2[2. EE Repeatability: 20 marks] -->|Log marked coordinates| CSV2[ee_repeatability.csv]
        E3[3. Comm Latency: run_latency_test] -->|Auto-logs delay| Latency[Latency stats printed]
        E4[4. Motion Accuracy: steps] -->|Log actual angles| CSV3[motion_accuracy.csv]
        E5[5. Payload Stability: weight test] -->|Log stability status| CSV4[payload_test.csv]
    end
    subgraph Statistical Evaluation
        CSV1 --> PE[process_experiments.py]
        CSV2 --> PE
        CSV3 --> PE
        CSV4 --> PE
    end
    PE -->|Calculates repeatability & stddev| Plots[Figures/Experiments/ plots]
    PE -->|Fills validation metrics| Rep[Documentation/experimental_validation.md]
    """
    save_mermaid("Figure13_Experimental_Workflow", mmd_src)

def main():
    print("=== Programmatic Figure Generation Started ===")
    generate_figure1()
    generate_figure2()
    generate_figure3()
    generate_figure4()
    generate_figure5()
    generate_figure6()
    generate_figure7()
    generate_figure8()
    generate_figure9()
    generate_figure10()
    generate_figure13()
    print("=== Figure Generation Successfully Completed ===")

if __name__ == "__main__":
    main()
