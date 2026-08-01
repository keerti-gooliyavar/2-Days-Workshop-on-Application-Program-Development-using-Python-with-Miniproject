from ArithPack import ArithModule
from RelatePack import RelateModule
from FuncPack import FuncModule

while True:
    print("\n----- MENU -----")
    print("1. Arithmetic Operations")
    print("2. Relational Operations")
    print("3. Functional Operations")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))

        print("Sum =", ArithModule.sum(a, b))
        print("Difference =", ArithModule.sub(a, b))
        print("Product =", ArithModule.mul(a, b))
        print("Division =", ArithModule.div(a, b))
        print("Modulo =", ArithModule.mod(a, b))

    elif choice == 2:
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))

        print("Greater:", RelateModule.CheckGreater(a, b))
        print("Smaller:", RelateModule.CheckSmaller(a, b))
        print("Equal:", RelateModule.CheckEqual(a, b))

    elif choice == 3:
        n = int(input("Enter a number: "))

        print("Factorial =", FuncModule.Factorial(n))
        print("Sum upto N =", FuncModule.SumUptoN(n))
        print(FuncModule.EvenOrOddCheck(n))

    elif choice == 4:
        print("Program Ended")
        break

    else:
        print("Invalid Choice")