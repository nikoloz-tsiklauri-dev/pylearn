minute_coefficient=60
hour_coefficient=3600
seconds=int(input("შეიყვანეთ წამების რაოდენობა"))
res=0 # დროებითი ცვლადი, რომ შემდეგ ვაწარმოოთ მანიპულაციები. აქ შევინახავთ ნაშთებს. seconds ცვლადი კიდევ დაგვჭირდება დასაპრინტად.
hours=int(seconds/hour_coefficient)
res=seconds%hour_coefficient # და ამ მომენტიდან ვაგრძელებთ გამოთვლებს ნაშთზე.
minutes=int(res/minute_coefficient)
res=res%minute_coefficient
# რადგან ამ მომენტში res უდრის დარჩენილ წამებს მას შემდეგ, რაც წუთებზე გავყავით, უსაფრთხოა დავბეჭდოთ პირდაპირ როგორც წამი.
print(f"{seconds} წამი არის {hours} საათი, {minutes} წუთი და {res} წამი.")
