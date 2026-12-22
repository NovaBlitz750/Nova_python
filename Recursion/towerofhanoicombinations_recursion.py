def hanoi(n):
    if n==0:
        return 0
    return 2* hanoi(n-1)+1

print(" hanoi(1) = ",hanoi(1))
print(" hanoi(2) = ",hanoi(2))

n=int(input("Enter number of disks "))
guess=input(f"What is the hanoi for {n} disks ")
print("Hanoi was:",hanoi(n),"\nYour guess:",guess)