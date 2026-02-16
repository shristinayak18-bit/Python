'''Write a function merge_and_sort(list1, list2) that merges two lists and returns the sorted list
in ascending order'''
def merge_and_sort(list1, list2):
    merged_list = list1 + list2
    return sorted(merged_list)
list1 = [5, 2, 9]
list2 = [1, 6, 3]
sorted_list = merge_and_sort(list1, list2)
print("Merged and sorted list:", sorted_list)  