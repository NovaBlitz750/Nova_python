def down(n):
    if n<1:
        return
    print(n)
    down(n-1)
def up(n,limit):
    if n>limit:
        return
    print(n)
    up(n+1,limit)
no=int(input("Enter a number "))
uord=input(f"Count up or down from {no} (u/d) ").strip().lower()
if uord=="d":
    down(no)
elif uord=='u':
    limit=int(input(f"Count up from {no} till what number? "))
    up(no,limit)