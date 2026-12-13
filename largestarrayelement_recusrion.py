def f1(a):
    leng=len(a)
    if leng==1:
        return a[0]
    else:
        return max(a[0],f1(a[1:]))

a=[4,2,5,2,5,2,5,7,3,234,2,42,42,42,42,4,24,536,357,647,2346,357,3456,536,35,6,346,4]

print("List is:",a)
print("Largest number in the list is:",f1(a))