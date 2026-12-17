def count(n,no):
    if n>no:
        return
    print(n)
    count(n+1,no)

n1=int(input("Enter any random number "))
n=int(input("Enter another random number "))
count(n1,n)