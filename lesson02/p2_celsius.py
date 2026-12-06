# p2_celsius.py: convert a Celsius temperature to Fahrenheit
celsius_text = input("Celsius: ")
celsius = float(celsius_text)

fahrenheit = celsius * 9 / 5 + 32

print(f"Fahrenheit: {fahrenheit:.1f}")
