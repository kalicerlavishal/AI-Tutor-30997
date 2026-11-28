
# Program to create a dictionary using user input

n = int(input("Enter number of entries: "))

student = {}

for i in range(n):
    key = input("Enter key: ")
    value = input("Enter value: ")

    student[key] = value

print("\nStudent Dictionary:")
print(student)
