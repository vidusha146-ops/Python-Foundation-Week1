n = int(input("Enter number: "))

fact = 1

if n < 0:
    print("Factorial is not defined")
else:
    while n > 0:
        fact *= n
        n -= 1

    print("Factorial:", fact)