list1=[]
n=int(input("ENTER THE NUMBER OF ELEMENTS IN LIST:"))
for i in range (n):

    str_input=input("Enter string:")
    list1.append(str_input)
set1=set(list1)
print(set1)
def count_item(lst, item):
    count = 0
    for element in lst:
        if element == item:
            count += 1
    return count

for item in set1:
    count = count_item(list1, item)
    print(f"String: '{item}', Count: {count}")