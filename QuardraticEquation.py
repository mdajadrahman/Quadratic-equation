import math
a = int(input("Enter the value of a : "))
b = int(input("Enter the value of b : "))
c = int(input("Enter the value of c : "))
d = (b * b) - (4 * a * c)
if d > 0:
    root1 = (-b + math.sqrt(d)) / (2 * a)
    root2 = (-b - math.sqrt(d)) / (2 * a)
    print("Roots are real and different")
    print("Root1 is : ", root1)
    print("Root2 is : ", root2)
elif d == 0:
    root = -b/(2 * a)
    print("Roots are real and same")
    print("Root is : ", root)
else:
    realpart = -b/(2 * a)
    imaginarypart = math.sqrt(-d)/(2 * a)
    print("Imaginary roots")
    print("Root1 = ",realpart," + ",imaginarypart,"i")
    print("Root2 = ",realpart," - ",imaginarypart,"i")
