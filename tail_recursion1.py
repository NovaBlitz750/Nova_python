def tail(n,acc=0):
    if n==0:
        return acc
    return tail(n-1,acc+n)


input("Tail Recursion: The recursvie call is the last recursive call within a function ")
no=(int(input("Enter a number ")))
print("tail(",no,") = ",tail(no))
