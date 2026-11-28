print("Before: a = 9  b = 7")
a=9
b=7
a^=b
b^=a
a^=b
print("After : a = ",a,"\n        b = ",b)
y=int(input("Enter a number "))
y1=int(input("Enter another number "))
n=y
x=y1
n^=x
x^=n
n^=x

print("First number:")
print("Before:",y,"After",n)
print("Second number",y1,"After",x)