'''Write a program that finds the sum of all even numbers between 1 and 100 using a for loop.'''
total_sum = 0
for num in range(1, 101):
    if num % 2 == 0:
        total_sum += num
print("The sum of all even numbers between 1 and 100 is:", total_sum)