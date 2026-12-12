print("--- Read ---")

with open("my_details.txt", "r") as file:
    content = file.read()
    print(content)

print("--- Read Line ---")

with open("my_details.txt", "r") as file:
    first_line = file.readline()
    second_line = file.readline()
    print("Line 1:", first_line.strip())
    print("Line 2:", second_line.strip())


# 3. readlines() - every line as a list
print("--- readlines() ---")
with open("my_details.txt", "r") as file:
    lines = file.readlines()
    print(lines)
    print("Number of lines:", len(lines))