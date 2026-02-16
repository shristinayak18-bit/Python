'''Write a Python program that asks the user for their age and prints:
• "You are a child" if the age is less than 13,
• "You are a teenager" if the age is between 13 and 19,
• "You are an adult" if the age is 20 or older.'''
age=int(input("ENTER YOUR AGE: "))
if age<13:
    print("You are a child")
elif (age>=13) and (age<=19):
    print("You are a teenager")
else:
    print("You are an adult")