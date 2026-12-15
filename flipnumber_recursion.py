def reverse(no,rev=0):
    if no==0:
        return rev
    dig=no%10
    rev=rev*10+dig
    return reverse(no//10,rev)

n=int(input("Enter a number to see flip it "))
print("The flipped version of ",n,"is",reverse(n))