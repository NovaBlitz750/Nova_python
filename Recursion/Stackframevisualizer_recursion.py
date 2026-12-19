def linear(n):
    print("Call:", n)
    if n == 0:
        return
    linear(n - 1)
    print("Return:", n)


def tail(n):
    print("Call:", n)
    if n == 0:
        return
    return tail(n - 1)


def head(n):
    if n == 0:
        return
    head(n - 1)
    print("Return:", n)


def increase_decrease(n):
    if n == 0:
        return
    print("Down:", n)
    increase_decrease(n - 1)
    print("Up:", n)


def tree(n):
    print("Call:", n)
    if n <= 1:
        return
    tree(n - 1)
    tree(n - 2)
    print("Return:", n)


while True:
    print("\nStack Frame Visualizer")
    print("1. Linear Recursion")
    print("2. Tail Recursion")
    print("3. Head Recursion")
    print("4. Increasing-Decreasing Recursion")
    print("5. Tree Recursion")
    print("6. Exit")

    choice = input("Choose: ")

    if choice == "6":
        break

    if choice in ["1", "2", "3", "4", "5"]:
        n = int(input("Enter a number (1-5): "))

        if choice == "1":
            linear(n)
        elif choice == "2":
            tail(n)
        elif choice == "3":
            head(n)
        elif choice == "4":
            increase_decrease(n)
        elif choice == "5":
            tree(n)
    else:
        print("Invalid choice")