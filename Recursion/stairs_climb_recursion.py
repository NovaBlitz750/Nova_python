def step(st):
    if st<0:
        return 0
    if st==0:
        return 1
    return step(st-1)+ step(st-2)

x=int(input("Enter the number of stairs u have to climb "))
print("For",x,"steps, there are",step(x),"combinations")