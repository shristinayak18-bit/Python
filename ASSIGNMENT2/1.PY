''' Write a Python program that takes two lists as input and:
• Converts them into sets.
• Computes and displays the union, intersection, and difference of these sets.
• Checks if one set is a subset or superset of the other.
• Finds the symmetric difference of the two sets.
• Output the results in a sorted manner'''
def set_operations(list1, list2):
    set1 = set(list1)
    set2 = set(list2)
    union_set = set1.union(set2)
    intersection_set = set1.intersection(set2)
    difference_set1 = set1.difference(set2)
    difference_set2 = set2.difference(set1)

    is_subset = set1.issubset(set2)
    is_superset = set1.issuperset(set2)

    
    symmetric_difference_set = set1.symmetric_difference(set2)
    print("Set 1:", set1)
    print("Set 2:", sorted(set2))
    print("Union:", sorted(union_set))
    print("Intersection:", sorted(intersection_set))
    print("Difference (Set 1 - Set 2):", sorted(difference_set1))
    print("Difference (Set 2 - Set 1):", sorted(difference_set2))
    print("Is Set 1 a subset of Set 2?:", is_subset)
    print("Is Set 1 a superset of Set 2?:", is_superset)
    print("Symmetric Difference:", sorted(symmetric_difference_set))
    print(set1)
list1=[1,2,3,4,5]
list2=[6,7,8,9,26,39]
set_operations(list1,list2)
