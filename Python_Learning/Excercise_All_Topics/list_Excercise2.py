# Exercise 2 - Filter even numbers

numbers = [11, 20, 33, 40, 55, 60, 71, 80]

even_numbers = [n for n in numbers if n % 2 == 0]

print("Numbers:", numbers)
print("Even numbers:", even_numbers)

# Exercise 3 - Uppercase names

names = ["nirushikan", "john", "alex", "sarah"]

upper_names = [name.upper() for name in names]

print("Names:", names)
print("Uppercase:", upper_names)


# Exercise 4 - Student marks

marks = [75, 35, 90, 25, 60, 45, 30]

passed_marks = [m for m in marks if m >= 40]
failed_marks = [m for m in marks if m < 40]

print("Marks:", marks)
print("Passed marks:", passed_marks)
print("Failed marks:", failed_marks)


# Exercise 5 - Even or odd labels

numbers = [10, 15, 20, 25, 30]

labels = ["Even" if n % 2 == 0 else "Odd" for n in numbers]

print("Numbers:", numbers)
print("Labels:", labels)