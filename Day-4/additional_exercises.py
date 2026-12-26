# 1. Sum of first N natural numbers
n = int(input("Enter N: "))
total = 0

for i in range(1, n + 1):
    total += i

print("Sum:", total)


# 2. Reverse a number
n = int(input("Enter number: "))
rev = 0

while n > 0:
    digit = n % 10
    rev = rev * 10 + digit
    n //= 10

print("Reverse:", rev)


# 3. Fibonacci series
n = int(input("Enter terms: "))
a, b = 0, 1

for i in range(n):
    print(a, end=" ")
    a, b = b, a + b

print()


# 4. Count digits
n = int(input("Enter number: "))
count = len(str(abs(n)))

print("Digits:", count)


# 5. Sum of even numbers
n = int(input("Enter limit: "))
total = 0

for i in range(2, n + 1, 2):
    total += i

print("Even sum:", total)