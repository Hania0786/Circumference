def circumference(radius):
    pi = 3.14
    return 2 * pi * radius

r = input("Enter the radius of the circle: ")
print("The circumference of the circle with radius", r, "is:", circumference(float(r)))