n=int(input("Enter a random number of ur choice "))
def f1(a):
    if a<=0:
        return False
    if a==1:
        return True
    if a%4==0:
        return f1(a/4)
    return False

if f1(n):
    print(n,"is a power of 4")
else:
        print(n,"isnt a power of 4")