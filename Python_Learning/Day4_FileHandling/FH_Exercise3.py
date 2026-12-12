# Append information

with open("my_details.txt", "a") as file:  
    file.write("Current Learning: Advanced Python\n")
    file.write("Goal: Generative AI Engineer\n")

print("New information appended. File now contains:\n")

with open("my_details.txt", "r") as file:
    print(file.read())