# test_all_hardware.py

def process_universal_fleet(hardware_stream, custom_grid_size=50.0):
    """
    Accepts raw mixed streams, normalizes conflicting naming conventions, 
    and groups robots into their respective spatial voxel buckets.
    
    Features built-in try-except protection to gracefully handle missing fields,
    corrupted coordinates, or telemetry sensor floods without crashing.
    """
    spatial_matrix = {}

    for raw_packet in hardware_stream:
        try:
            # 1. Extract name identification across various naming patterns safely
            robot_id = raw_packet.get("robot_id") or raw_packet.get("id") or raw_packet.get("device_name") or "Unknown_Asset"
            
            # 2. Normalize incoming mixed coordinate keys safely
            x = raw_packet.get("pos_x") if "pos_x" in raw_packet else raw_packet.get("x") if "x" in raw_packet else raw_packet.get("encoder_x")
            y = raw_packet.get("pos_y") if "pos_y" in raw_packet else raw_packet.get("y") if "y" in raw_packet else raw_packet.get("encoder_y")
            
            # Default 2D ground assets to 0.0 if z-axis is completely absent
            z = raw_packet.get("pos_z") if "pos_z" in raw_packet else raw_packet.get("z") if "z" in raw_packet else 0.0
            
            # 3. Calculate spatial voxel key with full fault tolerance
            if x is None or y is None or z is None:
                voxel_key = (-1, -1, -1)
            else:
                # Floor division determines the exact grid block cell
                cell_x = int(x // custom_grid_size)
                cell_y = int(y // custom_grid_size)
                cell_z = int(z // custom_grid_size)
                voxel_key = (cell_x, cell_y, cell_z)   
        except (TypeError, ValueError, AttributeError):
            # Intercepts string injections (like 'SENSOR_FLOOD_FAIL') or mapping anomalies
            robot_id = "Corrupted_Payload_Asset"
            voxel_key = (-1, -1, -1)
        
        # 4. Append normalized entity to the global tracking coordinate grid
        if voxel_key not in spatial_matrix:
            spatial_matrix[voxel_key] = []
        spatial_matrix[voxel_key].append(robot_id)
        
    return spatial_matrix


# =====================================================================
# SIMULATION DATA PAYLOAD STREAM (From Heterogeneous Hardware Specs)
# =====================================================================
mixed_hardware_stream = [
    # 1. Walking Quadruped (Spot Style) - Using 'pos_x' formatting
    {"robot_id": "Quadruped_Spot", "pos_x": 12.4, "pos_y": 15.0, "pos_z": 0.4},
    
    # 2. Automated Industrial Crane - Using classic 'x, y, z' formatting
    {"id": "Gantry_Crane_1", "x": 195.0, "y": 45.1, "z": 22.8},
    
    # 3. Tracked Tank Rover - 2D ground unit with wheel encoders (No Z parameter)
    {"device_name": "Tracked_Tank_Beta", "encoder_x": 48.9, "encoder_y": 5.2},
    
    # 4. Underwater Submersible ROV - Sending corrupted telemetry data 
    {"robot_id": "Sub_Explorer", "pos_x": "SENSOR_FLOOD_FAIL", "pos_y": None, "pos_z": -12.5}
]


# =====================================================================
# ENGINE EXECUTION PIPELINE
# =====================================================================
print("🌐 PROCESSING ALL ROBOT TYPES SIMULTANEOUSLY VIA FLAT ADAPTER RUNTIME...\n")

# Run aggregation with standard 50-meter voxel scaling
global_matrix = process_universal_fleet(mixed_hardware_stream, custom_grid_size=50.0)

print("🔒 --- GLOBAL SPATIAL REGISTRY STATUS ---")
for voxel, robots in global_matrix.items():
    if voxel == (-1, -1, -1):
        print(f"  ⚠️  QUARANTINE BIN {voxel} -> Isolated Broken Hardware: {robots}")
    else:
        print(f"  ✅ Active Voxel Box {voxel} -> Tracking Mixed Fleet: {robots}")


# =====================================================================
# CRASH-PROOF SELF-DIAGNOSTIC INTEGRITY TESTS
# =====================================================================
print("\n🧪 RUNNING SELF-DIAGNOSTIC INTEGRITY CHECKS...")

try:
    # Test 1: Verify the quarantine buffer completely caught Sub_Explorer
    quarantine_bin = global_matrix.get((-1, -1, -1), [])
    if "Sub_Explorer" not in quarantine_bin:
        raise ValueError("Corrupted hardware bypassed quarantine filters!")
    print("  ✔ Isolation Shield: Passed. Malformed fields safely routed to (-1, -1, -1).")

    # Test 2: Verify that standard 2D rovers are properly transformed and mapped
    expected_rover_voxel = (0, 0, 0)
    active_voxel_bin = global_matrix.get(expected_rover_voxel, [])
    if "Tracked_Tank_Beta" not in active_voxel_bin:
        raise ValueError(f"Rover was not indexed to {expected_rover_voxel}!")
    print("  ✔ 2D-to-3D Adaptation: Passed. Tracked_Tank_Beta parsed successfully.")

    print("\n🚀 SUCCESS: All Hardware Profile Matrix Tests Passed cleanly with zero compilation errors.")

except Exception as diagnostic_error:
    # This prevents the script from crashing if an integrity check fails
    print(f"\n❌ DIAGNOSTIC CRITICAL FAILURE: {diagnostic_error}")
    print("⚠️ Platform stopped safely via verification buffer gates.")