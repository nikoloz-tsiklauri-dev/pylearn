# different numbers.

try:
    number1=int(input("enter a first number"))
except ValueError:
    print("you should enter a number.")
    quit()
try:
    number2=int(input("enter a second number"))
except ValueError:
    print("you should enter a number.")
    quit()
try:
    number3=int(input("enter a third number"))
except ValueError:
    print("you should enter a number.")
    quit()
if number1==number2 or number1==number3 or number2==number3:
    print("please check inputs. all numbers should be different")
    quit()

largest=number1
if number2>largest:
    largest=number2
if number3>largest:
    largest=number3
print(largest)
