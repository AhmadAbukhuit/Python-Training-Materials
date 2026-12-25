"""Task 2: Console Formatter & Legacy String Styles."""

# Point 1
day = 13
month = 12
year = 2026
server_name = "AWS-US-East"
server_status = "Online"
file_name = "backup.csv"
file_size_mb = 14.5

# Point 2: sep
print(day, month, year, sep="-")

# Point 3: end
print("Connecting to server", end="... ")
print("Done!")

# Point 4: f-string
print(f"[F-String] Server {server_name} is {server_status}.")

# Point 5: .format() with indices
print("[.format] Target: {0}. Verifying {0} -> {1}.".format(server_name, server_status))

# Point 6: % formatting
print("[Percent] File %s downloaded (%.2f MB)." % (file_name, file_size_mb))