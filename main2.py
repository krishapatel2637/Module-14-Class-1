a = int(input("Enter 1st number:"))
b = int(input("Enter 2nd number:"))
print(f"The number before swapping are {a}, {b}")
a = a + b
b = a - b
a = a - b
print(f"The number after swapping are {a}, {b}")