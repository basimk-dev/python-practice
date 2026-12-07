code = "E-204-DRIVE"

print(code[0])  # first character
print(code[-5:])  # last 5 characters
print(code[2:5])  # positions 2, 3, 4
print(code[6:])  # position 6 to the end

parts = code.split("-")
print(parts)
print(" | ".join(parts))
