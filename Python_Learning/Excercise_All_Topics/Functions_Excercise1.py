def greet_user(name):
    print(f"welcome to python, {name}!")

# add numbers
def add_numbers(a,b):
    result = a+b
    print(result)    

#check odd or even
def check_odd_even(num):
    if num % 2 == 0:
        print(f"number {num} is even")
    else:
        print(f"number {num} is odd") 

# Exercise 4 - Student Average Function

def calculate_average(marks):
    total = sum(marks)
    average = total / len(marks)
    print("Total:", total)
    print("Average:", average)

def display_employee(name, salary, department):
    print("Employee Information")
    print("Name:", name)
    print("Salary:", salary)
    print("Department:", department)






greet_user("Nirushikan")
add_numbers(10, 15)
check_odd_even(10)
check_odd_even(11)
calculate_average([75, 80, 90, 65, 85])
display_employee("John", 150000, "IT")