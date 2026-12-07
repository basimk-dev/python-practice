raw = "  pump-03, FAULT: overheat  "
clean = raw.strip()

print(clean)
print(clean.upper())
print(clean.replace("overheat", "high temperature"))
print(clean.startswith("pump"))

# Strings never change: strip() returned a new string
print(len(raw))  # 28
print(len(clean))  # 24
