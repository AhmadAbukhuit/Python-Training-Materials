"""Task 2: Security Access & Identity Checker.

Practice Python comparison (==, !=, >, <, >=, <=), logical (and, or, not),
identity (is, is not), and membership (in, not in) operators.
"""

# Point 1: Initial facility state and logs
sensor_temp = 95.5
max_threshold = 100.0
min_threshold = 20.0
is_admin = True
is_active = False
allowed_users = ["alice", "bob", "charlie"]
current_user = "alice"
guest_user = "eve"
primary_logs = [101, 102, 103]
backup_logs = [101, 102, 103]
alias_logs = primary_logs

# Point 2: Comparison operators (>=, >, <=, !=, ==)
is_overheating = sensor_temp >= max_threshold
is_above_min = sensor_temp > min_threshold
is_temp_safe = (sensor_temp <= max_threshold) and (sensor_temp != 0)
same_log_values = primary_logs == backup_logs

# Point 3: Logical operators (and, or, not)
full_access = is_admin and is_active
partial_access = is_admin or is_active
account_disabled = not is_active

# Point 4: Identity operators (is, is not)
is_same_object_alias = primary_logs is alias_logs
is_different_object_backup = primary_logs is not backup_logs

# Point 5: Membership operators (in, not in)
is_user_allowed = current_user in allowed_users
is_guest_blocked = guest_user not in allowed_users

# Point 6: Print the security report
print(f"Overheating: {is_overheating} | Above Min: {is_above_min} | Temp Safe: {is_temp_safe}")
print(f"Full Access: {full_access} | Partial Access: {partial_access} | Account Disabled: {account_disabled}")
print(
    f"Same Log Values (==): {same_log_values} | "
    f"Alias Same Object (is): {is_same_object_alias} | "
    f"Backup Different Object (is not): {is_different_object_backup}"
)
print(f"Current User Allowed (in): {is_user_allowed} | Guest Blocked (not in): {is_guest_blocked}")
