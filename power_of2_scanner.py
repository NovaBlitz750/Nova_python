no=int(input("Enter a number "))
if no%2==0 and (no&(no-1))==0:
    print(no,"is a power of 2")
else:
    print(no,"isnt a power of 2")
if no%2==0 and (no&(no-1))==0 and no&3==1:
    print(no,"is a power of 4")
else:
    print(no,"isnt a power of 4")
if no%2==0 and (no&(no-1))==0 and no&7==1:
    print(no,"is a power of 8")
else:
    print(no,"isn't a power of 8")
if no%2!=0 and (no&(no-1))!=0 and no&7!=1 and no&3!=1:
    print(no,"isn't a power of 2,4 or 8")
