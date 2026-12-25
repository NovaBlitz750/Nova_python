x=[5,43,45,35,43,5,36,576,7,67,7,7,2,5,3245,2,542,635,7,467,4]
x.sort()
tot=sum(x)
leng=len(x)
mean=tot/leng

print("Mean is:",mean)
if leng%2==0:
    print("Median is ",(x[leng//2-1]+x[leng//2])/2)
else:
    print("Median is",(x[leng//2]))
