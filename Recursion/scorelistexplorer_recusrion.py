l1=[4,2,5,2,5,2,5,7,3,234,2,42,42,42,42,4,24,536,357,647,2346,357,3456,536,35,6,346,4]
a1=input("Finding head and tail in l1 ")
print("l1:",l1)
print("Head in l1:",l1[0])
print("Tail in l1:",l1[1:])
def find_largest_no(a):
    leng=len(a)
    if leng==1:
        return a[0]
    else:
        return max(a[0],find_largest_no(a[1:]))
input("Finding out the largest number in l1 using the find_largest_no function and recursion ")
print("Largest number in l1:",find_largest_no(l1))
input("Sorting l1 using the sorted() function ")
sl1=sorted(l1)
print(sl1)
def sum(a):
    leng=len(a)
    if leng==1:
        return leng
    else:
        return a[0] + sum(a[1:])
input("Adding up all numbers in l1 using the sum() function ")
print("Sum of all numbers in l1",sum(l1))