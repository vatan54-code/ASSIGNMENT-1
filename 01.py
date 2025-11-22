#Basic If–Else Problems:

#1. Write a program to check whether a number is positive, negative, or zero.
num = float(input("Enter a number: "))

if num > 0:
    print("The number is Positive.")
elif num < 0:
    print("The number is Negative.")
else:
    print("The number is Zero.")  

#2. Write a program to check whether a number is even or odd.                     
num = int(input("Enter a number: "))

if num % 2 == 0:
    print("The number is Even.")
else:
    print("The number is Odd.")

#3. Write a program to check if a given year is a leap year or not.
year = int(input("Enter a year: "))

if (year % 400 == 0):
    print(year, "is a Leap Year.")
else:
    print(year, "is Not a Leap Year.")

#4. Write a program to find the greatest of two numbers.
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

if num1 > num2:
    print("The greatest number is:", num1)
elif num2 > num1:
    print("The greatest number is:", num2)
else:
    print("Both numbers are equal.")

#5. Write a program to check whether a person is eligible to vote (age >= 18).
age = int(input("Enter your age: "))

if age >= 18:
    print("You are eligible to vote.")
else:
    print("You are not eligible to vote yet.")

#6. Write a program to check whether a given character is a vowel or consonant.
ch = input("Enter a single character: ")

# Ensure it's a single alphabet character
if ch.isalpha() and len(ch) == 1:
    if ch.lower() in ['a', 'e', 'i', 'o', 'u']:
        print(ch, "is a Vowel.")
    else:
        print(ch, "is a Consonant.")
else:
    print("Please enter a valid alphabet character.") 

#7. Write a program to check if a number is divisible by 5.
num = int(input("Enter a number: "))

if num % 5 == 0:
    print(num, "is divisible by 5.")
else:
    print(num, "is not divisible by 5.")

#8. Write a program to determine whether a given number is a single-digit, two-digit, or more than two-digit number.
num = int(input("Enter a number: "))
n = abs(num)

if n < 10:
    print(num, "is a Single-digit number.")
elif n < 100:
    print(num, "is a Two-digit number.")
else:
    print(num, "is more than Two-digit number.")
           
#9. Write a program to check whether a student has passed or failed (passing marks = 40).
marks = int(input("Enter your marks: "))

if marks >= 40:
    print("Congratulations! You have Passed. ")
else:
    print("Sorry, you have Failed. ")

#10. Write a program to find whether the entered number is a multiple of both 3 and 7.    
num = int(input("Enter a number: "))

if num % 3 == 0 and num % 7 == 0:
    print(num, "is a multiple of both 3 and 7.")
else:
    print(num, "is not a multiple of both 3 and 7.")

#Ladder If & Nested If:
#1. Write a program to find the greatest among three numbers.
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
num3 = float(input("Enter third number: "))

if num1 >= num2 and num1 >= num3:
    print("The greatest number is:", num1)
elif num2 >= num1 and num2 >= num3:
    print("The greatest number is:", num2)
else:
    print("The greatest number is:", num3)

 #2. Write a program to classify a person based on age: Child (<13), Teenager (13-19), Adult (20-59), Senior (60+).
age = int(input("Enter your age: "))

if age < 0:
    print("Invalid age! Please enter a positive number.")
elif age < 13:
    print("You are a Child.")
elif age <= 19:
    print("You are a Teenager.")
elif age <= 59:
    print("You are an Adult.")
else:
    print("You are a Senior.")

#3. Write a program to assign grades based on marks:
90-100: A,75-89: B,50-74: C,35-49: D,<35: Fail.

marks = float(input("Enter your marks (0-100): "))

if marks < 0 or marks > 100:
    print("Invalid marks! Please enter marks between 0 and 100.")
elif marks >= 90:
    print("Grade: A")
elif marks >= 75:
    print("Grade: B")
elif marks >= 50:
    print("Grade: C")
elif marks >= 35:
    print("Grade: D")
else:
    print("Fail")

#4. Write a program to check the type of triangle (equilateral, isosceles, or scalene) based on sides.
a = float(input("Enter the first side: "))
b = float(input("Enter the second side: "))
c = float(input("Enter the third side: "))

# First, check if the sides form a valid triangle
if a + b > c and a + c > b and b + c > a:
    if a == b == c:
        print("The triangle is Equilateral.")
    elif a == b or b == c or a == c:
        print("The triangle is Isosceles.")
    else:
        print("The triangle is Scalene.")
else:
    print("The entered sides do not form a valid triangle.")

#5. Write a program to check if a character is uppercase, lowercase, digit, or special symbol.
ch = input("Enter a single character: ")

if len(ch) != 1:
    print("Please enter exactly one character.")
else:
    if ch.isupper():
        print(ch, "is an Uppercase letter.")
    elif ch.islower():
        print(ch, "is a Lowercase letter.")
    elif ch.isdigit():
        print(ch, "is a Digit.")
    else:
        print(ch, "is a Special symbol.")

#6. Write a program to calculate electricity bill based on units:
"""Up to 100 units: ₹5 per unit,
101-200 units: ₹7 per unit,
Above 200 units: ₹10 per unit."""

units = float(input("Enter the number of units consumed: "))

# Initialize bill amount
bill = 0

# Calculate bill based on units
if units <= 100:
    bill = units * 5
elif units <= 200:
    bill = 100 * 5 + (units - 100) * 7
else:
    bill = 100 * 5 + 100 * 7 + (units - 200) * 10

print("Your electricity bill is: ₹", bill)

#7. Write a program to determine the largest of four numbers using nested if.
# Program to find the largest of four numbers using nested if

# Taking input from the user
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
c = float(input("Enter third number: "))
d = float(input("Enter fourth number: "))

# Using nested if to find the largest
if a > b:
    if a > c:
        if a > d:
            largest = a
        else:
            largest = d
    else:
        if c > d:
            largest = c
        else:
            largest = d
else:
    if b > c:
        if b > d:
            largest = b
        else:
            largest = d
    else:
        if c > d:
            largest = c
        else:
            largest = d

print("The largest number is:", largest)

#8. Write a program to check if a given year is a century year and also a leap year.
year = int(input("Enter a year: "))

# Check if it is a century year (divisible by 100)
if year % 100 == 0:
    print(year, "is a Century year.")
    # Check if century year is also a leap year (divisible by 400)
    if year % 400 == 0:
        print(year, "is also a Leap year.")
    else:
        print(year, "is not a Leap year.")
else:
    print(year, "is not a Century year.")
    # Check if non-century year is a leap year (divisible by 4 but not 100)
    if year % 4 == 0:
        print(year, "is a Leap year.")
    else:
        print(year, "is not a Leap year.")

#9. Write a program to classify BMI value: Underweight (<18.5), Normal (18.5-24.9), Overweight (25-29.9),Obese (30+).
weight = float(input("Enter your weight in kg: "))
height = float(input("Enter your height in meters: "))

# Calculate BMI
bmi = weight / (height ** 2)
print("Your BMI is:", round(bmi, 2))

# Classify BMI
if bmi < 18.5:
    print("You are Underweight.")
elif bmi < 25:
    print("You have Normal weight.")
elif bmi < 30:
    print("You are Overweight.")
else:
    print("You are Obese.")

#10. Write a program to display the smallest number among three using nested if.
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
c = float(input("Enter third number: "))

# Using nested if to find the smallest
if a < b:
    if a < c:
        smallest = a
    else:
        smallest = c
else:
    if b < c:
        smallest = b
    else:
        smallest = c

print("The smallest number is:", smallest)

#For Loop Problems:

#1. Write a program using a for loop to print all Armstrong numbers between 100 and 999. (Armstrong number:sum of cubes of digits equals the number itself. Example: 153 => 13+53+33 = 153).
 print("Armstrong numbers between 100 and 999 are:")

for num in range(100, 1000):
    # Extract digits
    hundreds = num // 100
    tens = (num // 10) % 10
    units = num % 10
    
    # Calculate sum of cubes of digits
    sum_of_cubes = hundreds**3 + tens**3 + units**3
    
    # Check if sum of cubes equals the number
    if sum_of_cubes == num:
        print(num)           

#2. Write a program to generate and display the first n prime numbers using a for loop.
# Program to generate the first n prime numbers

# Taking input from the user
n = int(input("Enter the number of prime numbers to generate: "))

count = 0  # Counter for prime numbers
num = 2    # Starting number to check for prime

print(f"The first {n} prime numbers are:")

while count < n:
    # Check if num is prime
    is_prime = True
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            is_prime = False
            break
    if is_prime:
        print(num, end=" ")
        count += 1
    num += 1

#3. Write a program to display all numbers from 1 to 500 that are divisible by 3, but the sum of their digitsshould not exceed 10.
print("Numbers from 1 to 500 divisible by 3 and sum of digits <= 10:")

for num in range(1, 501):
    if num % 3 == 0:
        # Calculate sum of digits
        sum_digits = sum(int(digit) for digit in str(num))
        if sum_digits <= 10:
            print(num, end=" ")

#4. Write a program using a for loop to print a pyramid of stars (*) of height n. Example for n=4:
n = int(input("Enter the height of the pyramid: "))

for i in range(1, n + 1):
    # Print spaces
    for j in range(n - i):
        print(" ", end="")
    # Print stars
    for k in range(2 * i - 1):
        print("*", end="")
    print()  # Move to the next line

#5. Write a program to accept a string and check whether it is a pangram (contains all 26 alphabets at least once)using a for loop.
text = input("Enter a string: ").lower()  # Convert to lowercase

# Initialize a flag
is_pangram = True

# Check for each alphabet
for ch in 'abcdefghijklmnopqrstuvwxyz':
    if ch not in text:
        is_pangram = False
        break

if is_pangram:
    print("The string is a Pangram.")
else:
    print("The string is not a Pangram")

#6. Write a program using a for loop to print all twin primes between 1 and 100. (Twin primes: pairs of prime numbers with a difference of 2, e.g., (3,5), (11,13)).    
def is_prime(num):
    if num < 2:
        return False
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    return True

# Print twin primes between 1 and 100
print("Twin primes between 1 and 100 are:")

for num in range(2, 99):  # Up to 99 to check pair (num, num+2)
    if is_prime(num) and is_prime(num + 2):
        print(f"({num}, {num + 2})")

#7. Write a program that accepts a number from the user and prints whether it is a Harshad number (number divisible by the sum of its digits) using a for loop.  
num = int(input("Enter a number: "))

# Calculate sum of digits
sum_digits = 0
for digit in str(num):
    sum_digits += int(digit)

# Check if number is divisible by sum of digits
if num % sum_digits == 0:
    print(num, "is a Harshad number.")
else:
    print(num, "is not a Harshad number.")  

#8. Write a program to generate Pascal’s Triangle up to n rows using a for loop.
n = int(input("Enter the number of rows: "))

print("Pascal's Triangle:")

for i in range(n):
    # Print spaces for alignment
    print(" " * (n - i - 1), end="")

    # Calculate and print values in the row
    value = 1
    for j in range(i + 1):
        print(value, end=" ")
        # Compute next value in row using formula: nCr = nCr-1 * (i-j)/(j+1)
        value = value * (i - j) // (j + 1)
    print()  # Move to next row     

#9. Write a program using a for loop to display the sum of the series: 12 + 22 + 32 + ... + n2       
n = int(input("Enter the value of n: "))

# Initialize sum
sum_series = 0

# Loop to calculate sum of squares
for i in range(1, n + 1):
    sum_series += i ** 2

print(f"The sum of the series 1^2 + 2^2 + ... + {n}^2 is: {sum_series}")

#10. Write a program that accepts a number from the user and prints whether it is a Strong number (sum of factorials of digits = number itself) using a for loop. Example: 145 => 1! + 4! + 5! = 145.
def factorial(n):
    fact = 1
    for i in range(1, n + 1):
        fact *= i
    return fact

# Taking input from the user
num = int(input("Enter a number: "))

# Initialize sum of factorials
sum_fact = 0

# Calculate sum of factorials of digits
for digit in str(num):
    sum_fact += factorial(int(digit))

# Check if sum equals the original number
if sum_fact == num:
    print(num, "is a Strong number.")
else:
    print(num, "is not a Strong number.")


#While Loop Problems:  

#11. Write a program using a while loop to find the reverse of a number and check if the reversed number is prime. Example: Input = 73 → Reverse = 37 → Prime.
num = int(input("Enter a number: "))
reverse = 0
temp = num
while temp > 0:
    digit = temp % 10
    reverse = reverse * 10 + digit
    temp //= 10

print(f"Original number = {num}")
print(f"Reversed number = {reverse}")


def is_prime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True

if is_prime(reverse):
    print(f"{reverse} is Prime")
else:
    print(f"{reverse} is Not Prime")

#12. Write a program that continues to accept numbers from the user until the sum of digits of all numbers entered becomes greater than 100.
def digit_sum(n):
    s = 0
    while n > 0:
        s += n % 10
        n //= 10
    return s

total = 0

while total <= 100:
    num = int(input("Enter a number: "))
    total += digit_sum(num)
    print(f"Current total sum of digits = {total}")

print("Stopped! The sum of digits exceeded 100.")

#13. Write a program using a while loop to check whether a number is a Duck number (a number containing zero but not starting with zero, e.g., 202, 1203).
num = input("Enter a number: ")

# Check if it starts with zero
if num[0] == '0':
    print(f"{num} is NOT a Duck number (starts with zero).")
else:
    # Check if it contains at least one '0'
    i = 0
    found_zero = False
    while i < len(num):
        if num[i] == '0':
            found_zero = True
            break
        i += 1

    if found_zero:
        print(f"{num} is a Duck number.")
    else:
        print(f"{num} is NOT a Duck number.")

#14. Write a program using a while loop to accept a number and check if it is a Happy number. (A number is happy if repeatedly replacing it with the sum of squares of its digits eventually reaches 1). Example: 19 is a happy number.        
def digit_square_sum(n):
    total = 0
    while n > 0:
        digit = n % 10
        total += digit * digit
        n //= 10
    return total

num = int(input("Enter a number: "))
seen = set()   # To detect cycles

temp = num
while temp != 1 and temp not in seen:
    seen.add(temp)
    temp = digit_square_sum(temp)

if temp == 1:
    print(f"{num} is a Happy number.")
else:
    print(f"{num} is NOT a Happy number.")

#15. Write a program using a while loop to find the largest prime factor of a given number.
 num = int(input("Enter a number: "))

n = num
factor = 2
largest = 1

while n > 1:
    if n % factor == 0:
        largest = factor
        n //= factor
    else:
        factor += 1

print(f"The largest prime factor of {num} is {largest}") 

#16. Write a program to repeatedly accept a string from the user until the string entered is a palindrome.
while True:
    s = input("Enter a string: ")
    
    # Check palindrome
    if s == s[::-1]:
        print(f"'{s}' is a palindrome! Program stopped.")
        break
    else:
        print(f"'{s}' is NOT a palindrome. Try again.") 

#17. Write a program using a while loop to compute the sum of digits of a number until the result becomes a single-digit number (Digital root). Example: 9875 => 9+8+7+5=29 => 2+9=11 => 1+1=2.        
num = int(input("Enter a number: "))

while num >= 10:   
    sum_digits = 0
    temp = num
    while temp > 0:
        sum_digits += temp % 10
        temp //= 10
    num = sum_digits   
print(f"Digital root = {num}")

#18. Write a program using a while loop to generate the Collatz sequence for a given number. (Rule: If n is even => n/2, if odd => 3n+1. Continue until n=1).
n = int(input("Enter a number: "))

print("Collatz sequence:")

while n != 1:
    print(n, end=" ")
    if n % 2 == 0:   
        n = n // 2
    else:            
        n = 3 * n + 1

print(1)  

#19. Write a program using a while loop to accept a number and check whether it is a Kaprekar number.(Kaprekar number: if square of the number can be split into two parts whose sum equals the number. Example: 452=2025 => 20+25=45).
num = int(input("Enter a number: "))
sq = num * num

# Find number of digits in num
digits = 0
temp = num
while temp > 0:
    digits += 1
    temp //= 10

# Split square into two parts
right = sq % (10 ** digits)   # last 'digits' digits
left = sq // (10 ** digits)   # remaining digits

# Check condition
if left + right == num:
    print(f"{num} is a Kaprekar number.")
else:
    print(f"{num} is NOT a Kaprekar number.")

#20. Write a program to simulate an ATM machine using a while loop where a user can:
"""• Check balance
• Deposit money
• Withdraw money (only if balance is sufficient)
• Exit
Continue until the user chooses to exit."""
balance = 0  # initial balance

while True:
    print("\n===== ATM Menu =====")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == '1':
        print(f"Your current balance is: ₹{balance}")
    
    elif choice == '2':
        amount = float(input("Enter amount to deposit: ₹"))
        if amount > 0:
            balance += amount
            print(f"₹{amount} deposited successfully. New balance: ₹{balance}")
        else:
            print("Invalid amount. Try again.")
    
    elif choice == '3':
        amount = float(input("Enter amount to withdraw: ₹"))
        if amount > balance:
            print("Insufficient balance!")
        elif amount <= 0:
            print("Invalid amount. Try again.")
        else:
            balance -= amount
            print(f"₹{amount} withdrawn successfully. Remaining balance: ₹{balance}")
    
    elif choice == '4':
        print("Thank you for using the ATM. Goodbye!")
        break
    
    else:
        print("Invalid choice. Please enter 1-4.")
