def f1(a):
    leng=len(a)
    if leng==1:
        return a[0]
    else:
        return a[0] + f1(a[1:])

a=[3,6,1,3,5,8]
print("List is:",a)
print("Sum of all numbers in the list is ",f1(a))