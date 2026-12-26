price = 50
summed=0
while True:
    print(f"გადასახდელია {price}. გადახდილია {summed}")
    try:
        banknote=int(input("შეიყვანეთ კუპიურა. დასაშვები მნიშვნელობებია 5 10 ან 20. "))

    except ValueError:
        print("შეიყვანეთ სწორი მნიშვნელობა.")
        continue
    if banknote==5 or banknote==10 or banknote == 20:
                summed+=banknote
    else:

        print("ჩაწერეთ 5 10 ან 20")
        continue
    if summed>=price:
        break
    else:
        continue

result=price-summed
if result<0:
    print(f"დასაბრუნებელია {result*-1}")
else:
    print("არაფერია დასაბრუნებელი.")
