# Exercise 1 - Positional and Keyword Arguments
def display_product_info(name, price, quantity):
    print("Name:", name)
    print("Price:", price)
    print("Quantity:", quantity)


display_product_info("Laptop", 1500, 5)

 
# Keyword arguments: matched by name (order doesn't matter)
display_product_info(name="Smartphone", price=1200, quantity=2)

# Exercise 3 - Return Addition

def add_numbers(a, b):
    return a + b


result = add_numbers(10, 20)   # store the returned value
print(result)                  # display the variable