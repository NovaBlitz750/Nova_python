x=[5,43,45,35,43,5,36,576,7,67,7,7,2,5,3245,2,542,635,7,467,4]
def maxx(x,leng):
    temp=x[0]
    for i in range(1,len(x)):
        temp=max(temp,x[i])
    print("Maximum value in x:",temp)
    x.remove(temp)
def maxx2(x,leng):
    temp=x[0]
    for i in range(1,len(x)):
        temp=max(temp,x[i])
    print("2nd largest value in x:",temp)
    x.remove(temp)
print("x:",x)
maxx(x,len(x))
maxx2(x,len(x))