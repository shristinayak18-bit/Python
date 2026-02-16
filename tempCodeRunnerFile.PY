"""Q2. Displaying Data
# Write a Python function show_edges(df, n) that displays the first n and last n rows of a Data Frame.
# (a) Implement the function.
# (b) Call the function with n = 7 and show the output.
# (c) Explain why viewing head and tail is useful in real-world datasets."""
# def show_edges(df,n):
#     print("First",n,"records:")
#     print(df.head(n))
#     print("\nLast",n,"records:")
#     print(df.tail(n))
# show_edges(df,7)
# '''Q3. Data Selection Techniques
# Demonstrate the following operations using your dataset:
# (a) Select a single column and multiple columns
# (b) Extract rows from index 20 to 30
# (c) Use .loc[] to select specific rows and columns by labels
# (d) Use .iloc[] to select data using integer positions
# ➢ Briefly explain the difference between loc and iloc.'''
# # (a) Select a single column and multiple columns
# single_column = df["Age"]
# multiple_columns = df[["Age", "Gender", "Course"]]
# print("Single Column (Age):")
# print(single_column.head())
# print("\nMultiple Columns (Age and Gender):")
# print(multiple_columns.head())
# # (b) Extract rows from index 20 to 30
# rows_20_to_30 = df[20:31]
# print("\nRows from index 20 to 30:")
# print(rows_20_to_30)
# # (c) Use .loc[] to select specific rows and columns by labels
# loc_selection = df.loc[10:20, ["Student_ID", "Age", "Gender"]]
# print("\nUsing .loc[] to select specific rows and columns:")
# print(loc_selection)
# # (d) Use .iloc[] to select data using integer positions
# iloc_selection = df.iloc[10:21, [0, 1, 2]]
# print("\nUsing .iloc[] to select data using integer positions:")
# print(iloc_selection)