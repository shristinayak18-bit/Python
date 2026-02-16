''' Write a Python function that accepts two list with integer elements. Now design function code to
perform union between these two lists and store the result in third list and print .'''
def union_of_lists(list1, list2):
    set1 = set(list1)
    set2 = set(list2)
    union_set = set1.union(set2)
    union_list = list(union_set)
    print("Union of the two lists is:", union_list)
list1=['a','b','c','d']
list2=[4,6,8,10,'a','d',6,8]
union_of_lists(list1,list2)