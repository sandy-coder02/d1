# Program to find trigonometric values

import math

angle = float(input("Enter angle in degrees: "))

# Convert degrees to radians
radian = math.radians(angle)

sin_value = math.sin(radian)
cos_value = math.cos(radian)
tan_value = math.tan(radian)

print("Sin value:", sin_value)
print("Cos value:", cos_value)
print("Tan value:", tan_value)