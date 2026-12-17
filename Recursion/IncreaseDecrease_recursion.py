def count(n):
    if n<=0:
        return
    print(n)
    count(n-1)
    print(n)
no=int(input("Enter a number "))
count(no)