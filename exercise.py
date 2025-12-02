# PYTHON TRAINING – OPERATORS & CONDITIONALS

print("TASK 1 - LOGIC OPERATORS")
is_raining = True
is_sunny = False
is_warm = True

print(is_raining and is_warm)
print(is_sunny or is_warm)
print(not is_raining)
print("-" * 40)

print("TASK 2 - LOGIC PRACTICE")
is_member = True
has_coupon = False
discount_applies = is_member or has_coupon
print(discount_applies)
print("-" * 40)

print("TASK 3 - BINARY OPERATORS")
print(5 & 3)
print(5 | 3)
print(5 ^ 3)
print(5 << 1)
print(5 >> 1)
print("-" * 40)

print("TASK 4 - BINARY CONVERSIONS")
number = 13
binary_repr = bin(number)
back_to_int = int(binary_repr, 2)
print(binary_repr)
print(back_to_int)
print("-" * 40)

print("TASK 5 - LAMBDA OPERATORS")
square = lambda x: x * x
sum_two = lambda x, y: x + y
is_even = lambda x: x % 2 == 0

print(square(5))
print(sum_two(3, 7))
print(is_even(4))
print(is_even(5))
print("-" * 40)

print("TASK 6 - LAMBDA SORTING")
people = [("Alice", 25), ("Bob", 19), ("Eve", 30)]
sorted_people = sorted(people, key=lambda p: p[1])
print(sorted_people)
print("-" * 40)

print("TASK 7 - OPERATOR PRECEDENCE")
step1 = 2 ** 2
step2 = 3 * step1
step3 = step2 / 2
result = 5 + step3
print(step1)
print(step2)
print(step3)
print(result)
print("-" * 40)

print("TASK 8 - OPERATORS 1")
a = 10
b = 3
print(a + b)
print(a - b)
print(a * b)
print(a / b)
print(a // b)
print(a % b)
print(a ** b)
print("-" * 40)

print("TASK 9 - OPERATORS 2 (BMI)")
weight = 70
height = 1.75
bmi = weight / (height ** 2)
print(bmi)
print("-" * 40)

print("TASK 10 - OPERATORS 3")
number = 5
number = number + 10
number = number * 3
number = number - 5
print(number)
print("-" * 40)

print("TASK 11 - OPERATORS 4 (SWAP)")
x = 5
y = 7
x = x + y
y = x - y
x = x - y
print(x, y)
print("-" * 40)

print("TASK 12 - OPERATORS 5")
x = 15
y = 4
print(x // y)
print(x % y)
print((x + y) * (x - y))
print("-" * 40)

print("TASK 13 - OPERATORS 6 (AVERAGE)")
n1 = 10
n2 = 20
n3 = 30
average = (n1 + n2 + n3) / 3
print(average)
print("-" * 40)

print("TASK 14 - OPERATORS 7 (CHECKOUT)")
price_a = 4.99
price_b = 7.49
tax = 0.12
subtotal = price_a + price_b
total = subtotal * (1 + tax)
print(subtotal)
print(total)
print("-" * 40)

print("TASK 15 - OPERATORS 8 (COMPOUND INTEREST)")
P = 1000
r = 0.05
t = 3
A = P * (1 + r) ** t
print(A)
print("-" * 40)

print("TASK 16 - CASTING")
s1 = "123"
s2 = "45.9"
n3 = 100

c1 = int(s1)
c2 = float(s2)
c3 = str(n3)

print(c1, type(c1))
print(c2, type(c2))
print(c3, type(c3))
print("-" * 40)

print("TASK 17 - CASTING PRACTICE")
age_str = input("Enter your age: ")
age_int = int(age_str)
age_plus_5 = age_int + 5
print(age_plus_5)
print("-" * 40)

print("TASK 18 - ROUNDING")
value = 4.456
print(round(value))
print(round(value, 1))
print(round(value, 2))
print("-" * 40)

print("TASK 19 - ROUNDING PRACTICE")
values = [4.67, 5.12, 3.49]
rounded_values = [round(v, 1) for v in values]
print(rounded_values)
print("-" * 40)

print("TASK 20 - CONDITIONAL STATEMENTS BASIC")
score = 78
if score >= 60:
    print("Pass")
else:
    print("Fail")
print("-" * 40)

print("TASK 21 - CONDITIONAL CHAINS")
temperature = 18
if temperature < 0:
    print("Freezing")
elif 0 <= temperature <= 15:
    print("Cold")
elif 16 <= temperature <= 25:
    print("Warm")
else:
    print("Hot")
print("-" * 40)

print("TASK 22 - CONDITIONAL & OPERATORS (CLUB ENTRY)")
age = 20
has_id = True
if age >= 18 and has_id:
    print("Entry allowed")
else:
    print("Entry denied")
print("-" * 40)

print("TASK 23 - NESTED CONDITIONALS (LOAN ELIGIBILITY)")
income = 32000
credit_score = 710

if income >= 30000:
    if credit_score >= 700:
        print("Loan approved")
    else:
        print("Credit score too low")
else:
    print("Income too low")
print("-" * 40)

print("TASK 24 - MINI PROJECT - CONDITIONALS (LOGIN)")
correct_username = "admin"
correct_password = "1234"

input_username = input("Enter user name: ")
input_password = input("Enter password: ")
if input_username == correct_username and input_password == correct_password:
    print("Login successful")
else:
    print("Login failed")
print("-" * 40)

print("TASK 25 - COMBINED OPERATORS")
num1 = int(input("Enter a number: "))
num2 = 3

print(num1 + num2)
print(num1 - num2)
print(num1 * num2)
print(num1 / num2)
print(num1 // num2)
print(num1 % num2)
print(num1 ** num2)

print("num1 is even:", num1 % 2 == 0)
print("num2 is even:", num2 % 2 == 0)
print("-" * 40)

print("TASK 26 - BINARY + LAMBDA")
numbers = [3, 5, 12, 7]
double = lambda x: x * 2
doubled_numbers = [double(n) for n in numbers]
print(doubled_numbers)
for n in numbers:
    print(n, "->", bin(n))
print("-" * 40)

print("TASK 27 - STRING + LOGIC + CASTING")
birth_year_str = input("Enter your birth year: ")
birth_year = int(birth_year_str)
current_year = 2025
age = current_year - birth_year

if age < 18:
    print("Minor")
else:
    print("Adult")
print("-" * 40)

print("TASK 28 - OPERATOR PRECEDENCE")
expr_result = (10 + 3 * 5) ** 2 / (4 % 3 + 1)
print(expr_result)
print("-" * 40)

print("TASK 29 - CONDITIONAL CALCULATOR")
number1 = int(input("Enter a number: "))
number2 = 5
operator = input("Enter an operator ex + - * /: ")

if operator == "+":
    print(number1 + number2)
elif operator == "-":
    print(number1 - number2)
elif operator == "*":
    print(number1 * number2)
elif operator == "/":
    if number2 != 0:
        print(number1 / number2)
    else:
        print("Cannot divide by zero")
else:
    print("Unknown operator")
print("-" * 40)

print("TASK 30 - MINI PROGRAM")
user_name = "Jawad"
income = float(input("Enter your income: "))
expenses = float(input("Enter your expenses: "))
savings = income - expenses

bmi_func = lambda w, h: w / (h ** 2)
user_weight = float(input("Enter your weight: "))
user_height = float(input("Enter your height in meter: "))
user_bmi = bmi_func(user_weight, user_height)
user_bmi_rounded = round(user_bmi, 2)

if savings > 0:
    savings_status = "You are saving money."
else:
    savings_status = "You are in deficit."

print(f"Hello {user_name}!")
print(f"Your yearly savings: {savings}")
print(f"Your BMI (rounded): {user_bmi_rounded}")
print(savings_status)
print("-" * 40)
