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
print(day, month, year, sep="-")

# Point 3: Print a single-line status using print(..., end="... ")
print("Connecting to server", end="... ")
print("Done!")

# Point 4: Format server status using an f-string (Modern Standard)
print(f"[F-String] Server {server_name} is {server_status}.")

# Point 5: Format server verification using indexed .format() (Legacy 3.x)
print("[.format] Target: {0}. Verifying {0} -> {1}.".format(server_name, server_status))  # noqa: UP032

# Point 6: Format file download info using % formatting (Legacy 2.x)
print("[Percent] File %s downloaded (%.2f MB)." % (file_name, file_size_mb))  # noqa: UP031
