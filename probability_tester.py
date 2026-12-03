import random
res=0
def main():
    global no1, no2, no3
    no1=int(input("Enter the numerator in the probability "))
    no2=int(input("Enter the denominator in the probability "))
    no3=int(input("Enter the number of simulations "))
    print(f"Simulating for {no1} out of {no2}, {no3} times...")
    cal()
    print(f"Successful simulations: {res}")
def cal():
    global res
    if no1==1:
        for i in range(no3):
            sim=random.randint(1,no2)
            if sim==1:
                res+=1
            else:
                pass
    elif no1>1:
        for i in range(no3):
            sim=random.randint(1,no2)
            if sim<=no1:
                res+=1
            else:
                pass
    else:
        print("Please enter numerator and denominator as positive numbers ")
while True:
    print("PRØBΛBILITY TESTER")
    porc=input("Would u like to run simulations for the pirate token or custom simulations? 1: Pirate token 2:Custom ")
    if porc=="1":
        no1=1
        no2=137500
        no3=int(input("Enter the number of simulations "))
        print(f"Simulating for {no1} out of {no2}, {no3} times...")
        cal()
    
        print(f"Successful simulations: {res}")
    else: 
        main()
