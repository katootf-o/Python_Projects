print("Welcome to the age Checker!")

name = input("Please enter your name: ")
age = int(input("Please enter youer age: "))

if age >=18:
    print(f"Hello {name}, you are an adult.")
else:
    print(f"Hello {name}, you are a minor.")