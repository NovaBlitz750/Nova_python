def p10to1(n):
    if (n<10):
        return
    print(n)
    p10to1(n-1)
    
p10to1(int(input("Enter a number larger than 10")))