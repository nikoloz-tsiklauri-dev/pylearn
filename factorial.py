while True:
    try:
        number=int(input("enter number "))
    except ValueError:
        print("number was not entered.")
        continue
    break # თუ სწორია მონაცემები რომ თავიდან არ დატრიალდეს.

res=number
for i in range(1,number):
    res=res*i

print(f"the factorial is {res}")