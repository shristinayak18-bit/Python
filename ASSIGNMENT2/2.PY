'''Write a Python program that:
• Takes a list of integers (with possible duplicates) as input.
• Converts the list into a set to remove duplicates and prints the resulting set.
• Convert the set back into a sorted list and display the sorted list.'''
list= []
n=int(input("ENTER THE NUMBER OF ELEMENTS IN THE LIST:"))
for i in range (n):
    list_input=int(input("ENTER THE ELEMENTS:"))
    list.append(list_input)
set1=set(list)
print("SET:",set1)
print("SORTED LIST: ",sorted(set1))