no=input("Enter a string ").strip().lower()
temp=""
for i in no:
    temp=i+temp
if no==temp:
    print(no,"is a palindrome")
else:
    print(no,"isnt a palindrome")