"""Task 1: Telemetry Type Caster & Memory Inspector.

Practice variable assignment, memory reference checking with id(),
dynamic type inspection with type(), and explicit type casting.
"""

# Point 1: Define the raw sensor variables
raw_panel_id = "SOLAR_09"
raw_voltage = "240.75"
raw_packet_count = "1024"
is_online = True

# Point 2: Create a reference alias and compare memory addresses
# Create `panel_alias` pointing to `raw_panel_id`, and store whether
# `id(raw_panel_id) == id(panel_alias)` in `same_memory_address`.
# panel_alias = ...
# same_memory_address = ...

# Point 3: Cast numeric strings to float and int
# Convert `raw_voltage` to a float named `voltage_float`.
# Convert `raw_packet_count` to an integer named `packet_count_int`.
# voltage_float = ...
# packet_count_int = ...

# Point 4: Cast the integer back to a string
# Convert `packet_count_int` back to a string named `packet_count_str`.
# packet_count_str = ...

# Point 5: Print the results and their dynamic types in the exact format below:
# Panel: SOLAR_09 | Alias: SOLAR_09 | Same Memory ID: True
# Voltage: 240.75 | Type: <class 'float'>
# Packets: 1024 | Type: <class 'int'>
# Packets String: 1024 | Type: <class 'str'>
# Online: True | Type: <class 'bool'>
