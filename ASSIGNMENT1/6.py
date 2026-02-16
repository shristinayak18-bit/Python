'''Write a function is_anagram(str1, str2) that checks whether two strings are anagrams of each
other. The function should ignore spaces and be case-insensitive.
Example:
• is_anagram("listen", "silent") should return True.
• is_anagram("hello", "world") should return False.'''
def is_anagram(str1, str2):
    str1 = str1.replace(" ", "").lower()
    str2 = str2.replace(" ", "").lower()
    return sorted(str1) == sorted(str2)

print(is_anagram("listen", "silent"))  
print(is_anagram("hello", "world"))    