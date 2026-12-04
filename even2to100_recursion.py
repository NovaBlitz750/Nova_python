def p2to100(n):
    if n>100:
        return
    
    print(n)
    p2to100(n+2)
p2to100(int(input("Enter an even number under 100 ")))