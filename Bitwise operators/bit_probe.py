input("Bit probe:(n>>j) & 1 checks if bit j is a set bit or j is on ")
print("Binary of 12:", bin(12)[2:],"Bin 2:",(12>>2),"Bin 1:",(12>>1))
x=int(input("Enter a number "))
print("Binary: ",bin(x)[2:])

no=int(input("Enter ur guess (0/1) "))
print("Number = ",x,"Answer = ",(x>>2)&1," Ur guess = ",no)
if (x>>2)&1==1:
    print(x,"is a set bit ")
else:
    print(x,"isnt a set bit ")