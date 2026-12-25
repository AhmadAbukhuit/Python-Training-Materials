# Task 1.3: Logic Gate Simulator

print("=== Logic Gate Simulator ===")
print("Gates: AND, OR, NOT, XOR")

gate = input("Which gate do you want to try? ").strip().upper()

# Check the gate name first, before asking for any inputs
if gate not in ["AND", "OR", "NOT", "XOR"]:
    print("Error: this gate is not available.")

else:
    # Comparing with "1" gives True or False directly
    a = input("Input A (1 or 0): ").strip() == "1"

    if gate == "NOT":
        # NOT works on one input only
        output = not a
    else:
        # The other gates need a second input
        b = input("Input B (1 or 0): ").strip() == "1"

        if gate == "AND":
            output = a and b
        elif gate == "OR":
            output = a or b
        else:
            # XOR: True when only one of the inputs is True
            output = (a and not b) or (not a and b)

    print("\n=== Result ===")
    print(f"{gate} output: {output} ({int(output)})")