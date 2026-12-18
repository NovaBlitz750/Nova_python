all={}
n=input("Enter  a string for frequency check ").strip().lower()
for i in n:
    if i in all:
        all[i]+=1
    else:
        all[i]=1
print(all)