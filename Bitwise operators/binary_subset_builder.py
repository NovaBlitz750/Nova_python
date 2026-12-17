cn1=input("Activity no 1, generating a power set and masking elements ")
no=int(input("Enter a number "))
guess=int(input("How many subsets do "+ str(no) +" elements have "))
print("Element subsets:",2**no,"Your guess: ",guess)
print("Mask by 5: ",bin(2**no)[2:])
cn2=input("Actvity number 2, checking individual bits using bit probe ")
x=int(input("Enter any random number "))
print("Binary of ",x,"is ",bin(x)[2:])
no1=int(input("Enter ur guess (0/1) "))
print("Number = ",x,"Answer = ",(x>>2)&1," Ur guess = ",no1)
if (x>>2)&1==1:
    print(x,"is a set bit ")
else:
    print(x,"isnt a set bit ")
cn3=input("Activity no 3, finding difference between set bits ")
n=int(input("Enter a random number "))
m=int(input("Enter another randome number "))
guess=int(input(f"Enter ur guess for the difference between {n} and {m} "))
dif=bin(n^m).count('1')
print(n,"^",m," = ",n^m,"Binary = ",bin(n^m)[2:],"Difference: ",dif)
if guess==dif:
    print("You got the difference right!")
else:
    print("You got the difference wrong")