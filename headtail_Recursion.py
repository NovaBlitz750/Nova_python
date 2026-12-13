x=[345,34,1,4,2,75,234,64,3245,5636,53,6,634,6,3465,36]
print("Head = ",x[0])
print("Tail = ",x[1:])

no=int(input("Enter a random number of ur choice "))
d=[]
for i in range(1,no+1):
    d.append(int(input("Enter a number for ur list ")))

print("Ur list:",d)
print("Head in ur list ",d[0])
print("Tail in ur list ",d[1:])
