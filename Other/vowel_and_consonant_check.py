n=input("Enter a string ").strip().lower()
v=0
c=0
for i in n:
    if i=='a' or i=='e' or i=='i' or i=='o' or i=='u':
        v+=1
    else:
        c+=1
print(f"""The string {n} has:""")
print("Vowels:",v)
print("Consonants",c)