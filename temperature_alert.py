# Temperature Status Program
temp = float(input("Enter temperature in °C: "))

if temp < 20:
    print("Temperature:", temp, "°C")
    print("Status: Cold")
elif 20 <= temp <= 30:
    print("Temperature:", temp, "°C")
    print("Status: Normal")
else:
    print("Temperature:", temp, "°C")
    print("Status: Hot")
