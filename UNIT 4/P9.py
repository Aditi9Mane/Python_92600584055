with open("students.txt", "w") as file:
    file.write("Aditi, roll no. 55, 80% attendance\n")
    file.write("Surbhi, roll no. 09, 81% attendance\n")
    file.write("Shiwangi, roll no. 05, 78% attendance\n")
    

print("Student records written successfully.")

with open("students.txt", "r") as file:
    print("\nStudent Records:")
    print(file.read())

with open("students.txt", "a") as file:
    file.write("Vishwa, roll no. 01, 78% attendance\n")

print("New student record added.")