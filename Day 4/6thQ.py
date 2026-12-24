list1 = []

for i in range(5):
    a = int(input("Enter number: "))
    list1.append(a)

def changeme():
    list1[4] = 87

changeme()

print(list1)