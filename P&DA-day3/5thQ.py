n = int(input("Enter a number: "))

if n % 3 == 0 and n % 2 == 0:
    print("Divisible by 3 and 2")
elif n % 3 == 0:
    print("Divisible by 3")
else:
    print("Not divisible by 3 and 2")