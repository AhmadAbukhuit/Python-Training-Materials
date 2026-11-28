"""Task 2: Sensor Log Slicer & Dashboard Formatter.

Practice string indexing, slicing [start:stop:step], string methods
(.strip, .upper, .title, .replace, .split, .join), repetition (*),
and text alignment (.center, .ljust, .rjust).
"""

# Point 1: Start with the raw telemetry packet string
raw_packet = "   inv_2026_zone_b::solar_inverter_01::online   "

# Point 2: Clean leading and trailing whitespace using .strip()
# clean_packet = ...

# Point 3: Extract substrings using slicing [start:stop:step]
# - Slice out the installation year "2026" (indices 4 to 8) -> `install_year`
# - Extract the zone character at index 14 ("b") and convert to uppercase -> `zone_code`
# - Reverse `install_year` using slicing step [::-1] ("6202") -> `reversed_year`
# install_year = ...
# zone_code = ...
# reversed_year = ...

# Point 4: Replace and split the cleaned packet
# - Replace all underscores "_" in `clean_packet` with spaces " " -> `spaced_packet`
# - Split `spaced_packet` by the delimiter "::" into a list -> `packet_parts`
# spaced_packet = ...
# packet_parts = ...

# Point 5: Format individual fields and join
# - Convert `packet_parts[1]` to Title Case ("Solar Inverter 01") -> `component_name`
# - Convert `packet_parts[2]` to Uppercase ("ONLINE") -> `status_label`
# - Join `packet_parts` using " | " as the separator -> `summary_line`
# component_name = ...
# status_label = ...
# summary_line = ...

# Point 6: Print the aligned 36-character wide terminal dashboard:
# - Line 1: "TELEMETRY DASHBOARD" centered in width 36 with "=" fillchar
# - Line 2: "Component" left-justified (20) + "Status" right-justified (16)
# - Line 3: 36 hyphens ("-" * 36)
# - Line 4: `component_name` left-justified (20) + `status_label` right-justified (16)
# - Line 5: f"Zone: {zone_code} | Year: {install_year} | Rev: {reversed_year}"
# - Line 6: f"Summary: {summary_line}"
# - Line 7: 36 equals signs ("=" * 36)
