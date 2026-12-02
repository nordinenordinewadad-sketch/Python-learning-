"""Exercise 1: collect and display a simple student profile."""

name = input("Your name: ")
age = int(input("Your age: "))
city = input("Your city: ")
height_m = float(input("Your height in meters: "))

print("\n--- Student Profile ---")
print(f"Name: {name}")
print(f"Age: {age}")
print(f"City: {city}")
print(f"Height: {height_m:.2f} m")
