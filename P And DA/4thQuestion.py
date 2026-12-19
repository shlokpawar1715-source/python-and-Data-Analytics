a= []

n = int(input("How many numbers do you want to enter? "))

for i in range(n):
    num = int(input("Enter an integer: "))
    a.append(num)

even_list = []
odd_list = []

for num in a:
    if num % 2 == 0:
        even_list.append(num)
    else:
        odd_list.append(num)

print("Original List:", a)
print("Even Numbers:", even_list)
print("Odd Numbers:", odd_list)
