while True:
    no1=int(input("Enter any number "))
    no2=int(input(f"Enter another number "))
    result=no1**no2
    print("ARITHMETIC EQUATION")
    print(no1," ** ",no2," = ",result,"")
    print("BINARY EQUATION")
    print(bin(no1)[2:]," ** ",bin(no2)[2:]," = ",bin(result)[2:])