# calculator app

try:
    first_number=int(input("enter a first number "))
except ValueError:
    print("incorrect input. enter a number")
    quit()
try:
    second_number=int(input("enter a second number. "))
except ValueError:
    print("incorrect input enter a number.")
    quit()
operator_value=input("enter an operator to perform on numbers. expected values: + - * /")
if operator_value=="+":
    print(first_number+second_number)
elif operator_value=="-":
    print(first_number-second_number)
elif open=="*":
    print(first_number*second_number)
elif operator_value=="/":
    print(first_number/second_number)
else:
    print("incorrect operator entered. acceptable values are + - * /")
    quit()
