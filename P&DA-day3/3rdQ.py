num = int(input("Enter how many numbers: "))

my_list = []

for i in range(num):
    a = int(input("Enter number: "))
    my_list.append(a)

even = []
odd = []

for i in my_list:
    if i % 2 == 0:
        even.append(i)
    else:
        odd.append(i)

print("Original List:", my_list)
print("Even List:", even)
print("Odd List:", odd)