n=int(input("enter number of terms:"))
sum_series=0
term=0
for i in range(1,n+1):
    term=term*10+2
    sum_series+=term
print("sum of series:",sum_series)
