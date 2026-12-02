def display_age():
    try:
        age = int(input("Enter Your Age: "))

        if age < 0:
            raise ValueError("Age cannot be negative.")

        print(f"Your Age is: {age}")

    except ValueError as e:
        print(e)

    finally:
        print("Program Ended.")

display_age()