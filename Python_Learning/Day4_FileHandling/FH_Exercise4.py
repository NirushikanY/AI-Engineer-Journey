#File error handling

try:
    with open("unknown.txt", "r") as file:
        content = file.read()
        print(content)
except FileNotFoundError:
    print("Error: The file 'unknown.txt' does not exist. "
          "Please check the file name and location.")

print("Program finished without crashing.")