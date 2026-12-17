a = {
    "Name":"Shlok", 
    "Age" :20,
    "Course":"Science",
    "City":"Mumbai",
    "Marks":80
}
print(a)
print("Age:", a["Age"])

a["Gender:"] ="Male"
print("After adding:", a)
a["Age"] = 21
print("after Updating:", a)
a.pop("City")
print("After removing", a)
print("Displaying keys:", a.keys())