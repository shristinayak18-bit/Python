'''Write a program that checks if a character entered by the user is a vowel or a consonant. If the
input is neither a vowel nor a consonant (e.g., a number or special character), print "Invalid input."'''

char = input("Enter a character: ").lower()
if len(char) != 1 or not char.isalpha():
    print("Invalid input.")
elif char in 'aeiou':
    print(f"{char} is a vowel.")
else:
    print(f"{char} is a consonant.")