"""Task 3: The String Validation Inspector.

Practice Python's built-in string validation methods (.isalpha, .isupper,
.isalnum, .isdecimal, .isspace, .isidentifier, .islower, .istitle, .isascii).
"""

# Point 1: Candidate strings to inspect
country_code = "JORDAN"
serial_number = "INV2026B"
port_number = "8080"
negative_temp = "-15"
blank_line = "   \t\n"
variable_candidate = "sensor_temp_1"
page_header = "Solar Plant Overview"
non_ascii_word = "café"

# Point 2: Alphabetic, Uppercase, and Alphanumeric checks
# - Check if `country_code` is alphabetic (.isalpha()) -> `is_country_alpha`
# - Check if `country_code` is uppercase (.isupper()) -> `is_country_upper`
# - Check if `serial_number` is alphanumeric (.isalnum()) -> `is_serial_alnum`
# is_country_alpha = ...
# is_country_upper = ...
# is_serial_alnum = ...

# Point 3: Numeric checks & the negative sign gotcha
# - Check if `port_number` is decimal (.isdecimal()) -> `is_port_decimal`
# - Check if `negative_temp` is decimal (.isdecimal()) -> `is_neg_decimal`
# is_port_decimal = ...
# is_neg_decimal = ...

# Point 4: Whitespace, Identifier, Casing, Title, and ASCII checks
# - Check if `blank_line` is whitespace only (.isspace()) -> `is_blank_space`
# - Check if `variable_candidate` is a valid identifier (.isidentifier()) -> `is_valid_id`
# - Check if `variable_candidate` is lowercase (.islower()) -> `is_id_lower`
# - Check if `page_header` is Title Case (.istitle()) -> `is_header_title`
# - Check if `non_ascii_word` is ASCII (.isascii()) -> `is_word_ascii`
# is_blank_space = ...
# is_valid_id = ...
# is_id_lower = ...
# is_header_title = ...
# is_word_ascii = ...

# Point 5: Print the validation report in the exact format below:
# Country 'JORDAN' -> Alpha: True | Upper: True
# Serial 'INV2026B' -> Alphanumeric: True
# Port '8080' -> Decimal: True | Negative '-15' -> Decimal: False
# Blank Line -> Space Only: True
# Identifier 'sensor_temp_1' -> Valid ID: True | Lower: True
# Header 'Solar Plant Overview' -> Title Case: True
# Word 'café' -> ASCII: False
