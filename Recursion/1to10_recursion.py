def p1to10(n):
    if (n>10):
        return
    print(n)

    p1to10(n+1)

p1to10(int(input("Enter a random number ")))