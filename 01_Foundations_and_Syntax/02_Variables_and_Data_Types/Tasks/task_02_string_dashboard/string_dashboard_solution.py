"""Task 2: Sensor Log Slicer & Dashboard Formatter.

Practice string indexing, slicing [start:stop:step], string methods
(.strip, .upper, .title, .replace, .split, .join), repetition (*),
and text alignment (.center, .ljust, .rjust).
"""

# Point 1: Start with the raw telemetry packet string
raw_packet = "   inv_2026_zone_b::solar_inverter_01::online   "

# Point 2: Clean leading and trailing whitespace using .strip()
clean_packet = raw_packet.strip()

# Point 3: Extract substrings using slicing [start:stop:step]
install_year = clean_packet[4:8]
zone_code = clean_packet[14].upper()
reversed_year = install_year[::-1]

# Point 4: Replace and split the cleaned packet
spaced_packet = clean_packet.replace("_", " ")
packet_parts = spaced_packet.split("::")

# Point 5: Format individual fields and join
component_name = packet_parts[1].title()
status_label = packet_parts[2].upper()
summary_line = " | ".join(packet_parts)

# Point 6: Print the aligned 36-character wide terminal dashboard
print("TELEMETRY DASHBOARD".center(36, "="))
print("Component".ljust(20) + "Status".rjust(16))
print("-" * 36)
print(component_name.ljust(20) + status_label.rjust(16))
print(f"Zone: {zone_code} | Year: {install_year} | Rev: {reversed_year}")
print(f"Summary: {summary_line}")
print("=" * 36)
