'''Write a Python program that:
• Takes a list of strings as input (some strings may repeat).
• Creates a set from the list to remove duplicates.
• Then, for each unique string, counts its occurrences in the original list and displays the count.'''
list1=[]
n=int(input("ENTER THE NUMBER OF ELEMENTS IN LIST:"))
for i in range (n):

    str_input=input("Enter string:")
    list1.append(str_input)
set1=set(list1)
print(set1)
for item in set1:
    count = list1.count(item)
    print(f"String: {item}, Count: {count}")  
  