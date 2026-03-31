# The downloaded program "convert.py" doesn't work as intended. Below is my solution. 

# My solution 

# Conversion list
# List of possible conversions to do with this programme. 

print("Temperature converter")
conversion_list = ["1. Celsius to Fahrenheit", "2. Fahrenheit to Celsius", "3. Celsius to Kelvin", "4. Kelvin to Celsius", "5. Fahrenheit to Kelvin", "6. Kelvin to Fahrenheit"]
print(conversion_list[0])
print(conversion_list[1])
print(conversion_list[2])
print(conversion_list[3])
print(conversion_list[4])
print(conversion_list[5])

# Choice of conversion 
# The user choose between options in the list, which redirects to one of the formulas down below. 

conversion_choice = int(input("Which conversion do you want to do? Answer with a number: "))

# Formulas temperature converter
# Six different formulas for conversion of temperature. 

# 1. Celsius to Fahrenheit
if conversion_choice == 1:
    t_celsius = float(input("Enter a temperature in Celsius: "))
    def celsius_to_fahrenheit(t_celsius):
        t_fahrenheit = ((9/5)*t_celsius + 32)
        return t_fahrenheit
    print("That corresponds to ", celsius_to_fahrenheit(t_celsius), "Fahrenheit")

# 2. Fahrenheit to Celsius
if conversion_choice == 2:
    t_fahrenheit = float(input("Enter a temperature in Fahrenheit: "))
    def fahrenheit_to_celsius(t_fahrenheit):
        t_celsius = ((t_fahrenheit - 32)*5)/9
        return t_celsius
    print("That corresponds to ", fahrenheit_to_celsius(t_fahrenheit), "Celsius")

# 3. Celsius to Kelvin
if conversion_choice == 3:
    t_celsius = float(input("Enter a temperature in Celsius: "))
    def celsius_to_kelvin(t_celsius):
        t_kelvin = t_celsius + 273.15
        return t_kelvin
    print("That corresponds to ", celsius_to_kelvin(t_celsius), "Kelvin")

# 4. Kelvin to Celsius
if conversion_choice == 4:
    t_kelvin = float(input("Enter a temperature in Kelvin: "))
    def kelvin_to_celsius(t_kelvin):
        t_celsius = t_kelvin - 273.15
        return t_celsius
    print("That corresponds to ", kelvin_to_celsius(t_kelvin), "Celsius")

# 5. Fahrenheit to Kelvin
if conversion_choice == 5:
    t_fahrenheit = float(input("Enter a temperature in Fahrenheit: "))
    def fahrenheit_to_kelvin(t_fahrenheit):
        t_kelvin = (t_fahrenheit - 32)*5/9 + 273.15
        return t_kelvin
    print("That corresponds to ", fahrenheit_to_kelvin(t_fahrenheit), "Kelvin")

# 6. Kelvin to Fahrenheit
if conversion_choice == 6:
    t_kelvin = float(input("Enter a temperature in Kelvin: "))
    def kelvin_to_fahrenheit(t_kelvin):
        t_fahrenheit = (t_kelvin - 273.15)*1.8 + 32
        return t_fahrenheit
    print("That corresponds to ", kelvin_to_fahrenheit(t_kelvin), "Fahrenheit")


