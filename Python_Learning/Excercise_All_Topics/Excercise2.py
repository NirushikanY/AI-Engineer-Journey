numbers = [10, 20, 30, 40, 50]

print("numbers:", numbers)
print("First Number:", numbers[0])
print("Last Number:", numbers[-1])

total= sum(numbers)
average= total/len(numbers)

print("Total:", total)
print("Average:", average)

# Add another number
numbers.append(60)
print("After append:", numbers)