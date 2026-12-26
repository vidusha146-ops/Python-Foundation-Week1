# 1. Addition of two numbers
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
print("Sum:", a + b)

# 2. Area of circle
r = float(input("Enter radius: "))
print("Area:", 3.14 * r * r)

# 3. Celsius to Fahrenheit
c = float(input("Enter Celsius: "))
print("Fahrenheit:", (c * 9/5) + 32)

# 4. Swap two numbers
a = 10
b = 20
a, b = b, a
print("Swapped:", a, b)

# 5. Average of five subjects
marks = []
for i in range(5):
    marks.append(float(input("Enter mark: ")))
print("Average:", sum(marks) / 5)

# 6. Simple Interest
p = float(input("Principal: "))
r = float(input("Rate: "))
t = float(input("Time: "))
print("SI:", (p * r * t) / 100)

# 7. Data type identification
x = 10
print(type(x))

# 8. String concatenation
first = input("First name: ")
last = input("Last name: ")
print(first + " " + last)

# 9. Square and cube
n = int(input("Enter number: "))
print("Square:", n ** 2)
print("Cube:", n ** 3)

# 10. Student details
name = input("Name: ")
age = int(input("Age: "))
cgpa = float(input("CGPA: "))

print(name, age, cgpa)