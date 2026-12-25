def mini(x,leng):
    temp=x[0]
    for i in range(1,leng):
        temp=min(temp,x[i])
    print("The minimum value in x is:",temp)
def maxx(x,leng):
    temp=x[0]
    for i in range(1,leng):
        temp=max(temp,x[i])
    print("The maximum value in x is:",temp)
x=[5,43,45,35,43,5,36,576,7,67,7,7,2,5,3245,2,542,635,7,467,4]
print("x:",x)
mini(x,len(x))
maxx(x,len(x))