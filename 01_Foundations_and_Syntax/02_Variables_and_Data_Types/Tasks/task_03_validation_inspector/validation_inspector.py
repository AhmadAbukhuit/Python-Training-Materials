# Point 1: Candidate strings to inspect
country_code = "JORDAN"
serial_number = "INV2026B"
port_number = "8080"
negative_temp = "-15"
blank_line = "   \t\n"
variable_candidate = "sensor_temp_1"
page_header = "Solar Plant Overview"
non_ascii_word = "café"

# Check if country code contains only letters
is_country_alpha = country_code.isalpha()

# Check if country code is uppercase
is_country_upper = country_code.isupper()

# Check if serial number contains only letters and numbers
is_serial_alnum = serial_number.isalnum()

# Check if port number contains only decimal digits
is_port_decimal = port_number.isdecimal()

# Check if negative temperature is decimal
# Returns False because of the "-" sign
is_neg_decimal = negative_temp.isdecimal()

# Check if string contains only whitespace characters
is_blank_space = blank_line.isspace()

# Check if variable name is a valid Python identifier
is_valid_id = variable_candidate.isidentifier()

# Check if identifier is lowercase
is_id_lower = variable_candidate.islower()

# Check if each word starts with a capital letter
is_header_title = page_header.istitle()

# Check if all characters are ASCII
# Returns False because "é" is not an ASCII character
is_word_ascii = non_ascii_word.isascii()

# Print validation report
print(f"Country '{country_code}' -> Alpha: {is_country_alpha} | Upper: {is_country_upper}")

print(f"Serial '{serial_number}' -> Alphanumeric: {is_serial_alnum}")

print(
    f"Port '{port_number}' -> Decimal: {is_port_decimal} | "
    f"Negative '{negative_temp}' -> Decimal: {is_neg_decimal}"
)

print(f"Blank Line -> Space Only: {is_blank_space}")

print(
    f"Identifier '{variable_candidate}' -> Valid ID: {is_valid_id} | "
    f"Lower: {is_id_lower}"
)

print(f"Header '{page_header}' -> Title Case: {is_header_title}")

print(f"Word '{non_ascii_word}' -> ASCII: {is_word_ascii}")