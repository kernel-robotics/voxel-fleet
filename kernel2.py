import math

def calculate_distance(m1, m2):
    """
    FIRST PRINCIPLES GEOMETRY:
    Computes the absolute Euclidean distance between two machines in 3D space.
    """
    return math.sqrt((m2["x"] - m1["x"])**2 + (m2["y"] - m1["y"])**2 + (m2["z"] - m1["z"])**2)

def compute_clearance(m):
    """
    KINETIC FOOTPRINT KERNEL:
    Calculates individual dynamic safety footprints based on velocity and lag.
    """
    ke = 0.5 * m["mass"] * (m["speed"] ** 2)
    kinetic_buffer = m["base_radius"] + (ke / 500)
    uncertainty_buffer = (m["speed"] * m["latency_ms"]) / 1000
    return kinetic_buffer + uncertainty_buffer

# ====================================================
# SPRINT 2 ACTIVE REAL-TIME FLEET REGISTRY
# ====================================================
active_fleet = [
    {"id": "Drone_Alpha", "x": 10.0, "y": 12.0, "z": 100.0, "base_radius": 1.0, "mass": 3.0, "speed": 40.0, "latency_ms": 150},
    {"id": "Forklift_Bravo", "x": 12.0, "y": 13.5, "z": 100.0, "base_radius": 2.5, "mass": 900.0, "speed": 4.0, "latency_ms": 20},
    {"id": "Rover_Charlie", "x": 50.0, "y": 60.0, "z": 0.0, "base_radius": 1.5, "mass": 45.0, "speed": 12.0, "latency_ms": 30},
    {"id": "Heavy_Crane_Delta", "x": 11.5, "y": 14.0, "z": 95.0, "base_radius": 5.0, "mass": 4000.0, "speed": 1.0, "latency_ms": 10}
]

print("⚡ INITIALIZING REAL-TIME INDUSTRIAL ROUTING LOOP...")
conflict_count = 0

# -----------------------------------------------------------------
# CODE CHALLENGE: THE INDEX-SLICED NESTED MATRIX LOOP
# We must pair every machine up without checking an asset against itself
# or double-checking the same pair twice (e.g., A vs B and B vs A).
# -----------------------------------------------------------------

for i in range(len(active_fleet)):
    # The inner loop 'j' always starts at 'i + 1' to ensure clean pairing
    for j in range(i + 1, len(active_fleet)):
        machine_a = active_fleet[i]
        machine_b = active_fleet[j]
        
        # Step 1: Compute literal 3D distance between the two machines
        gap = calculate_distance(machine_a, machine_b)
        
        # Step 2: Combine their dynamic physical clearance footprints
        required_clearance = compute_clearance(machine_a) + compute_clearance(machine_b)
        
        # -------------------------------------------------------------
        # ELON MUSK SPRINT CHALLENGE: WRITE YOUR MITIGATION LOGIC BELOW
        # 1. Check if the physical gap is LESS THAN (<) the required_clearance.
        # 2. If they overlap, increment the conflict_count variable by 1.
        # 3. Print an alert detailing the conflict and the current distance.
        # 4. AUTOMATED CRASH AVOIDANCE: Identify which machine is moving 
        #    faster, and instantly throttle its speed by half (*= 0.5) to restore safety.
        # -------------------------------------------------------------
        
        # YOUR CODE HERE:
        if gap < required_clearance :
            conflict_count +=1
            print(f"\n  Conflict Detected : The gap between machine is more than the required clearance. Distance - {gap}")
            if machine_a["speed"] > machine_b["speed"]:
                machine_a["speed"] *= 0.5
                print(f"   ↳ AUTO-PREVENTION: Throttling {machine_a['id']} to {machine_a['speed']} m/s")
            else:
                machine_b["speed"] *= 0.5
                print(f"   ↳ AUTO-PREVENTION: Throttling {machine_b['id']} to {machine_b['speed']} m/s")
            
        

print(f"\n⚡ MATRIX SCAN COMPLETED. Total Active Hazards Mitigated: {conflict_count}")