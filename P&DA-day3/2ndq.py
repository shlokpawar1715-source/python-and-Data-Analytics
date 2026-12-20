amount = int(input("Enter amount: "))

if amount < 1000:
    discount = amount * 0.05
elif amount < 2000:
    discount = amount * 0.10
elif amount < 4500:
    discount = amount * 0.15
else:
    discount = amount * 0.20

print("Discount =", discount)
print("Final Amount =", amount - discount)