#syntax error
#print("Hello"

#name error
try:
    print(x)
except NameError:
    print("NameError: Variable is not defined")

#type error
try:
    result = "ABC" + 10
except TypeError:
    print("TypeError: Cannot add string and integer")

#value error
try:
    num = int("Python")
except ValueError:
    print("ValueError: Invalid value for conversion")

#zero division error
try:
    result = 10 / 0
except ZeroDivisionError:
    print("ZeroDivisionError: Cannot divide by zero")

#index error
try:
    numbers = [10, 20, 30]
    print(numbers[4])
except IndexError:
    print("IndexError: List index is out of range")

#file not found
try:
    file = open("student.txt", "r")
except FileNotFoundError:
    print("FileNotFoundError: File does not exist")


try:
    a = 10
    b = 0
    result = a / b
    print("Result:", result)

except ZeroDivisionError:
    print("Cannot divide by zero")

finally:
    print("Program execution completed")