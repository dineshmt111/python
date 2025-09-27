salary=int(input())
age=int(input())
if(salary>=20000 or age<=25):
    loan=int(input("Enter your laon amount"))
    if(loan<=50000):
        print("loan is aproved")
    else:
        print("laon is not aproved") 
    print("you are eligible")
else:
    print("you are eligible")
