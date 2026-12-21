# bmi

# თითოეული ველისათვის წონა და სიმაღლე, უნდა დავრწმუნდეთ, რომ მომხმარებელს არ შემოუყვანია სხვა ტიპი ვიდრე ინტეჯერი. ასევე უნდა გადავამოწმოთ, რომ არ იყოს შემოყვანილი უარყოფითი რიცხვი ან 0, რადგან 0ზე გაყოფა დაუშვებელია და ფაქტიურად არარსებული ქეისია.
try:
    height=float(input("enter your height in meters. "))
except ValueError:
    print("please enter a correct value. acceptable value examples: 1.4, 1.25 and etc.")
    quit() # სხვა შემთხვევაში გაუშვებს სხვა ველების შესაყვანად, რაც არ გვინდა. აქ კაი იქნებოდა while ლუპი რომ დაბრუნებულიყო თავში და შეეყვანა მონაცემები თავიდან.
if height==0:
    print("height can not equal to 0")
    quit()
elif height<0:
    print("height can not be a negative number")
    quit()
elif height>=3:
    print("we also welcome giants! please enter a real height. ")
    quit()
else:
    height_squared=height**2
# იგივე პროცედურა მასაზე.
try:
    weight=int(input("enter your mass in kg. "))
except ValueError:
    print("please enter a number. expected value examples: 100, 150, 200")
    quit()
if weight==0:
    print("a weight can not be 0")
    quit()
elif weight<0:
    print("weight can not be a negative number.")
    quit()
else:
    bmi=weight/height_squared
print(f"the bmi is {bmi}. That means ", end="")
if bmi<19:
    print("user is underweight.")
elif bmi>=19 and bmi <=25:
    print("the user is normalweight")
else:
    print("the user is overweight.")
