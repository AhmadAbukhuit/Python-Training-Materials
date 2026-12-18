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
# - `is_overheating`: check if `sensor_temp` is greater than or equal to `max_threshold`
# - `is_above_min`: check if `sensor_temp` is strictly greater than `min_threshold`
# - `is_temp_safe`: check if `sensor_temp <= max_threshold` AND `sensor_temp != 0`
# - `same_log_values`: check if `primary_logs` equals `backup_logs` (==)
# is_overheating = ...
# is_above_min = ...
# is_temp_safe = ...
# same_log_values = ...

# Point 3: Logical operators (and, or, not)
# - `full_access`: True only if BOTH `is_admin` and `is_active` are True
# - `partial_access`: True if EITHER `is_admin` or `is_active` is True
# - `account_disabled`: Reverse `is_active` using `not`
# full_access = ...
# partial_access = ...
# account_disabled = ...

# Point 4: Identity operators (is, is not)
# - `is_same_object_alias`: check if `primary_logs is alias_logs`
# - `is_different_object_backup`: check if `primary_logs is not backup_logs`
# is_same_object_alias = ...
# is_different_object_backup = ...

# Point 5: Membership operators (in, not in)
# - `is_user_allowed`: check if `current_user` is `in` `allowed_users`
# - `is_guest_blocked`: check if `guest_user` is `not in` `allowed_users`
# is_user_allowed = ...
# is_guest_blocked = ...

# Point 6: Print the security report in the exact format below:
# Overheating: False | Above Min: True | Temp Safe: True
# Full Access: False | Partial Access: True | Account Disabled: True
# Same Log Values (==): True | Alias Same Object (is): True | Backup Different Object (is not): True
# Current User Allowed (in): True | Guest Blocked (not in): True
