"""Task 2: Console Formatter & Legacy String Styles.

Practice print() parameters (sep, end) and Python's three string formatting
styles: f-strings, .format() with indices, and legacy % formatting.
"""

# Point 1: System report variables
day = 13
month = 12
year = 2026
server_name = "AWS-US-East"
server_status = "Online"
file_name = "backup.csv"
file_size_mb = 14.5

# Point 2: Format a date using print(..., sep="-")
# Expected output:
# 13-12-2026

# Point 3: Print a single-line status using print(..., end="... ")
# First print "Connecting to server" with end="... ", then print "Done!"
# Expected output:
# Connecting to server... Done!

# Point 4: Format server status using an f-string (Modern Standard)
# Expected output:
# [F-String] Server AWS-US-East is Online.

# Point 5: Format server verification using indexed .format() (Legacy 3.x)
# Reuse {0} twice for `server_name` and {1} for `server_status`.
# Expected output:
# [.format] Target: AWS-US-East. Verifying AWS-US-East -> Online.

# Point 6: Format file download info using % formatting (Legacy 2.x)
# Use %s for `file_name` and %.2f for `file_size_mb`.
# Expected output:
# [Percent] File backup.csv downloaded (14.50 MB).
