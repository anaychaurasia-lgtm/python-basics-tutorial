# Day 1 - Temperature Converter
# Converts a temperature from Celsius to Fahrenheit.

# Ask the user for a temperature in Celsius. input() always returns text.
celsius_text = input("Enter temperature in Celsius: ")

# Convert the text into a decimal number (float) so we can do math with it.
celsius = float(celsius_text)

# Apply the conversion formula: Fahrenheit = (Celsius * 9 / 5) + 32.
# Parentheses make sure the multiplication and division happen before adding 32.
fahrenheit = (celsius * 9 / 5) + 32

# Print the result using an f-string.
# ":.1f" tells Python to format the number to 1 decimal place.
print(f"{celsius}°C is equal to {fahrenheit:.1f}°F")
