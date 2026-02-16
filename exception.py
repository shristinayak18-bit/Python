try:
    a=int(input("Enter the value of a:"))
    b=5/a
    print("the value of b:", b)
except ValueError as e1:
    print(e1)
    print("value is not integer type")
except ZeroDivisionError as e2:
    print(e2)
except Exception as e:
    print(e)
