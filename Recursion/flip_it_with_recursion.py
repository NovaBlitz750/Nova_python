input("First, we will flip numbers using recursion ")
def flip(n,l=0):
    if n==0:
        return l
    dig=n%10
    l=l*10+dig
    return flip(n//10,l)

no=int(input("Enter a number to flip it using recursion "))
print("Flipped version of",no,"is:",flip(no))
input("Now we will reverse strings using recursion ")
def flipstr(n):
    if len(n)==1:
        return n
    else:
        return flipstr(n[1:])+n[0]
n=input("Enter a string ")
print("Reversed version of:",n,"is:",flipstr(n))