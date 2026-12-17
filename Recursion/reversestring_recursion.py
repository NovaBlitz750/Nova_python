def f1(a):
    if len(a)==1:
        return a
    else:
        return f1(a[1:])+a[0]

w=input("Enter a word ")
print("Reversed output:",f1(w))