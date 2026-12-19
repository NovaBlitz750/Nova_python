def step(a):
    if a<0:
        return 0
    if a==0:
        return 1
    return step(a-1)+ step(a-2)
x=int(input("Enter the number of stairs u have to climb "))
print("For climbing",x,"stairs, there are",step(x),"possible combinations of 2 and 1 steps at a time")
def cal(n,l=0,x=0):
    if l==n and x==n:
        return  1
    total=0
    if l>x:
        total+=cal(n,l,x+1)
    if l<n:
        total+=cal(n,l+1,x)
    return total

n=int(input("Enter a number "))
print("Brackets combinations:",cal(n))