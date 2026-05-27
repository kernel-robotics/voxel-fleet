drone_packet = {"id": "Drone_Epsilon", "x": "CRITICAL_ERROR", "y": None, "z": 82.1}
grid_size = 50.0

raw_x = drone_packet.get("x")
raw_y = drone_packet.get("y")
raw_z = drone_packet.get("z")

# ────────── YOUR QUARANTINE LOGIC HERE ──────────
# 1. Check if raw_x is None, OR raw_y is None, OR raw_z is None.
# 2. If true, set the voxel_key directly to (-1, -1, -1)
# 3. Otherwise (else), run the regular floor division math for cell_x, cell_y, cell_z
try:
    # Your exact logical gate sits safely inside the try block:
    if raw_x is None or raw_y is None or raw_z is None:
        voxel_key = (-1, -1, -1)
    else:
        # If a string like "CRITICAL_ERROR" gets here, this math triggers an error,
        # but instead of crashing the server, it instantly jumps to the except block!
        cell_x = int(raw_x // grid_size)
        cell_y = int(raw_y // grid_size)
        cell_z = int(raw_z // grid_size)
        voxel_key = (cell_x, cell_y, cell_z)   

except (TypeError, ValueError):
    # This is your ultimate fallback cushion
    voxel_key = (-1, -1, -1)

# ──────────────────────────────────────────────────

print(f"Final Assigned Voxel Key: {voxel_key}")



# ────────────────────────────────────────────────
