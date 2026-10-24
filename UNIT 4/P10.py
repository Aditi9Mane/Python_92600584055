with open("students.txt", "r") as file:
    print("Initial position:", file.tell())

    print("Reading first 5 characters:", file.read(5))
    print("Position after reading:", file.tell())

    file.seek(20)
    print("Position after seek(20):", file.tell())

    print("Reading entire file:", file.read())
    print("Final position:", file.tell())