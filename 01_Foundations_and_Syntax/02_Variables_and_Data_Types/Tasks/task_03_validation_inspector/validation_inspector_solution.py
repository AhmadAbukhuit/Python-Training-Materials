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
is_country_alpha = country_code.isalpha()
is_country_upper = country_code.isupper()
is_serial_alnum = serial_number.isalnum()

# Point 3: Numeric checks & the negative sign gotcha
is_port_decimal = port_number.isdecimal()
is_neg_decimal = negative_temp.isdecimal()

# Point 4: Whitespace, Identifier, Casing, Title, and ASCII checks
is_blank_space = blank_line.isspace()
is_valid_id = variable_candidate.isidentifier()
is_id_lower = variable_candidate.islower()
is_header_title = page_header.istitle()
is_word_ascii = non_ascii_word.isascii()

# Point 5: Print the validation report
print(f"Country '{country_code}' -> Alpha: {is_country_alpha} | Upper: {is_country_upper}")
print(f"Serial '{serial_number}' -> Alphanumeric: {is_serial_alnum}")
print(f"Port '{port_number}' -> Decimal: {is_port_decimal} | Negative '{negative_temp}' -> Decimal: {is_neg_decimal}")
print(f"Blank Line -> Space Only: {is_blank_space}")
print(f"Identifier '{variable_candidate}' -> Valid ID: {is_valid_id} | Lower: {is_id_lower}")
print(f"Header '{page_header}' -> Title Case: {is_header_title}")
print(f"Word '{non_ascii_word}' -> ASCII: {is_word_ascii}")
