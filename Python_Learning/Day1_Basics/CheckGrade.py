def get_student_details():
    try:
        marks=int(input("Enter your exam marks :"))
    except ValueError:
        print("Marks must be a number.")
        return
   

    if marks <0 or marks >100:
        print(f"{marks} Entered mark is invalid")
    elif marks>=75:
        print("Grade is A , Keep it Up")    
    elif marks>65 :
        print("Grade is B , need some attention ") 
    elif marks >= 50:
        print("Grade C")
    elif marks<50:
        print("Fail")    


get_student_details()
