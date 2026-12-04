"""
Task 1: Telemetry Type Caster & Memory Inspector.

Practice variable assignment, memory reference checking with id(),
dynamic type inspection with type(), and explicit type casting.
"""

# Point 1: Define the raw sensor variables
raw_panel_id = "SOLAR_09"
raw_voltage = "240.75"
raw_packet_count = "1024"
is_online = True


# Point 2: Create a reference alias and compare memory addresses
panel_alias = raw_panel_id
same_memory_address = id(raw_panel_id) == id(panel_alias)

# Point 3: Cast numeric strings to float and int
voltage_float = float(raw_voltage)
packet_count_int = int(raw_packet_count)


# Point 4: Cast the integer back to a string
packet_count_str = str(packet_count_int)


# Point 5: Print the results and their dynamic types
print(f"Panel: {raw_panel_id} | Alias: {panel_alias} | Same Memory ID: {same_memory_address}")
print(f"Voltage: {voltage_float} | Type: {type(voltage_float)}")
print(f"Packets: {packet_count_int} | Type: {type(packet_count_int)}")
print(f"Packets String: {packet_count_str} | Type: {type(packet_count_str)}")
print(f"Online: {is_online} | Type: {type(is_online)}")
