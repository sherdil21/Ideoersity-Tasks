class Temperature:
    def __init__(self, celsius):
        self.celsius = celsius
    
    def to_fahrenheit(self):
        return (self.celsius * 9/5) + 32
    
    def to_kelvin(self):
        return self.celsius + 273.15


celsius_input = float(input("Enter temperature in Celsius: "))


temp = Temperature(celsius_input)


print(f"\nTemperature: {temp.celsius}°C")
print(f"Fahrenheit: {temp.to_fahrenheit():.2f}°F")
print(f"Kelvin: {temp.to_kelvin():.2f}K")