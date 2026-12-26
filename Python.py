def add(a,b):
    return a+b
def subtract(a,b):
    return a-b
def mutiply(a,b):
    return a*b
def divide(a,b):
    return a/b
try:
    print("Hello this is a calculator")
    b=input("Choose your option (add/subtract/mutiply/divide)")
    if b=="add":
        num1=int(input("Enter your number1:"))
        num2=int(input("Enter your number2:"))
        a=add(num1,num2)
        print("Sum is:",a)
    elif b=="subtract":
        num1=int(input("Enter your number1:"))
        num2=int(input("Enter your number2:"))
        a=subtract(num1,num2)
        print("Subtraction is:",a)
    elif b=="multiply":
        num1=int(input("Enter your number1:"))
        num2=int(input("Enter your number2:"))
        a=multiply(num1,num2)
        print("Multiplication is:",a)
    elif b=="divide":
        num1=int(input("Enter your number1:"))
        num2=int(input("Enter your number2:"))
        a=divide(num1,num2)
        print("Division is:",a)
    else:
        print("Invalid input")
except ZeroDivisionError as ex:
    print(ex)
    
except ValueError as ex:
    print(ex)


