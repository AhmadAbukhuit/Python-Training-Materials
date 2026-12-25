# Point 1: Raw telemetry packet
raw_packet = "   inv_2026_zone_b::solar_inverter_01::online   "

# Remove leading and trailing spaces
clean_packet = raw_packet.strip()

# Extract installation year using slicing
install_year = clean_packet[4:8]

# Get zone code and convert it to uppercase
zone_code = clean_packet[14].upper()

# Reverse the installation year
reversed_year = install_year[::-1]

# Replace underscores with spaces
spaced_packet = clean_packet.replace("_", " ")

# Split packet into separate parts
packet_parts = spaced_packet.split("::")

# Format component name in Title Case
component_name = packet_parts[1].title()

# Convert status to uppercase
status_label = packet_parts[2].upper()

# Join packet parts with a separator
summary_line = " | ".join(packet_parts)

# Print dashboard header centered within 36 characters
print("TELEMETRY DASHBOARD".center(36, "="))

# Print column titles
print("Component".ljust(20) + "Status".rjust(16))

# Print separator line
print("-" * 36)

# Print component and status values
print(component_name.ljust(20) + status_label.rjust(16))

# Print zone, year, and reversed year information
print(f"Zone: {zone_code} | Year: {install_year} | Rev: {reversed_year}")

# Print packet summary
print(f"Summary: {summary_line}")

# Print footer line
print("=" * 36)