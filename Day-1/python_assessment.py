print("PYTHON BASELINE ASSESSMENT")

name = input("Enter your name: ")

score = 0

# Question 1
a = 10
b = 20
print("\nQ1. What is 10 + 20?")
print("1. 20  2. 30  3. 40")

ans = int(input("Answer: "))
if ans == 2:
    score += 1

# Question 2
print("\nQ2. What is the data type of 10.5?")
print("1. int  2. float  3. str")

ans = int(input("Answer: "))
if ans == 2:
    score += 1

# Question 3
print("\nQ3. Which keyword is used for conditions?")
print("1. if  2. for  3. print")

ans = int(input("Answer: "))
if ans == 1:
    score += 1

# Question 4
print("\nQ4. Which function gets user input?")
print("1. output()  2. input()  3. scan()")

ans = int(input("Answer: "))
if ans == 2:
    score += 1

# Question 5
print("\nQ5. What is 5 ** 2?")
print("1. 10  2. 25  3. 7")

ans = int(input("Answer: "))
if ans == 2:
    score += 1

print("\nYour Score:", score, "/5")
print("Percentage:", (score / 5) * 100)