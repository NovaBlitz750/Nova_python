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