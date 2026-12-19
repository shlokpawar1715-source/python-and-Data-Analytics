import math

print("===== SCIENTIFIC CALCULATOR =====")
print("1. Addition (+)")
print("2. Subtraction (-)")
print("3. Multiplication (*)")
print("4. Division (/)")
print("5. Square (x²)")
print("6. Square Root (√)")
print("7. Power (x^y)")
print("8. Sin")
print("9. Cos")
print("10. Tan")
print("11. Log")
print("12. Exit")

while True:
    choice = input("\nEnter your choice: ")

    if choice == '12':
        print("Calculator closed!")
        break

    elif choice in ['1', '2', '3', '4', '7']:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))

        if choice == '1':
            print("Result:", a + b)
        elif choice == '2':
            print("Result:", a - b)
        elif choice == '3':
            print("Result:", a * b)
        elif choice == '4':
            if b != 0:
                print("Result:", a / b)
            else:
                print("Cannot divide by zero!")
        elif choice == '7':
            print("Result:", a ** b)

    elif choice in ['5', '6', '8', '9', '10', '11']:
        a = float(input("Enter a number: "))

        if choice == '5':
            print("Result:", a ** 2)
        elif choice == '6':
            print("Result:", math.sqrt(a))
        elif choice == '8':
            print("Result:", math.sin(math.radians(a)))
        elif choice == '9':
            print("Result:", math.cos(math.radians(a)))
        elif choice == '10':
            print("Result:", math.tan(math.radians(a)))
        elif choice == '11':
            print("Result:", math.log10(a))

    else:
        print("Invalid choice! Try again.")
