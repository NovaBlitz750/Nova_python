input("XOR operator shows us the difference between bits ")
print("5^3 = ",5^3,"Binary = ",bin(5^3)[2:],"Difference:",bin(5^3).count('1'))
print("7^4 = ",7^4,"Binary = ",bin(7^4)[2:],"Difference:",bin(7^4).count('1'))
n=int(input("Enter a random number "))
m=int(input("Enter another number "))
guess=int(input(f"Enter ur guess for the difference between {n} and {m} "))
dif=bin(n^m).count('1')
print(n,"^",m," = ",n^m,"Binary = ",bin(n^m)[2:],"Difference: ",dif)
if guess==dif:
    print("You got the difference right!")
else:
    print("You got the difference wrong")