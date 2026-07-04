def oddorEven():
    try:
        number=int(input("Enter number : "))
    except ValueError:
        print("must be a number")
        return
    
    if number % 2==0:
        print("Even Number")
    else:
        print("odd number")


oddorEven()