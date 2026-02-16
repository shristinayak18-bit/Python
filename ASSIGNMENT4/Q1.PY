'''To understand and apply DataFrame operations in Python using NumPy and Pandas by
analyzing a synthetic dataset on Student Mobile Usage Patterns.
Section A: Dataset Creation (Fundamentals)
Q1. Synthetic Dataset Generation
Using NumPy, generate a synthetic dataset of 200 students that captures mobile usage
behavior. Use numpy methods such random.randint, random.choice. Create a Pandas
DataFrame with 15 meaningful parameters:
Parameters (Features)
No. Parameter Name Description
1 Student_ID Unique student ID
2 Age Age (18–25 years)
3 Gender Male/Female
4 Course B.Tech Branch
5 Year 1st–4th Year
6 Daily_Usage_Hours Total hours spent on mobile per day
7 Social_Media_Hours Hours on social media
8 Study_App_Hours Hours on educational apps
9 Gaming_Hours Hours spent gaming
10 Video_Streaming_Hours Hours on YouTube/OTT
11 Sleep_Hours Average sleep hours
12 Screen_Time_Before_Bed Yes/No
13 Data_Usage_GB Daily mobile data usage
14 Preferred_App Most used app category
15 Academic_Performance GPA (0–10 scale)

(a) List and justify the 15 parameters you selected.
(b) Write Python code to generate the dataset.
(c) Display the first 5 records of the dataset.'''
import random
import pandas as pd
import numpy as np
data={
    "Student_ID":np.arange(1,201),
    "Age":np.random.randint(18,26,size=200),
    "Gender":np.random.choice(["male","female"],size=200),
    "Course":np.random.choice(["CSE","ECE","ME","CE"],size=200),
    "Year":np.random.randint(1,5,size=200),
    "Daily_Usage_Hours":np.random.randint(1,13,size=200),
    "Social_Media_Hours":np.random.randint(0,6,size=200),
    "Study_App_Hours":np.random.randint(0,4,size=200),
    "Gaming_Hours":np.random.randint(0,5,size=200),
    "Video_Streaming_Hours":np.random.randint(0,5,size=200),
    "Sleep_Hours":np.random.randint(4,10,size=200),
    "Screen_Time_Before_Bed":np.random.choice(["yes","no"],size=200),
    "Data_Usage_GB":np.random.uniform(0.5,5.0,size=200).round(2),
    "Preferred_App":np.random.choice(["social media","study apps","gaming","video streaming"],size=200),
    "Academic_Performance":np.random.uniform(0,10,size=200).round(2)
}
df=pd.DataFrame(data)
print(df.head())
# df.to_csv('Student.csv',index=False)

"""Q2. Displaying Data
Write a Python function show_edges(df, n) that displays the first n and last n rows of a Data Frame.
(a) Implement the function.
(b) Call the function with n = 7 and show the output.
(c) Explain why viewing head and tail is useful in real-world datasets."""
def show_edges(df,n):
    print("First",n,"records:")
    print(df.head(n))
    print("Last",n,"records:")
    print(df.tail(n))
show_edges(df,7)

'''Q3. Data Selection Techniques
Demonstrate the following operations using your dataset:
(a) Select a single column and multiple columns
(b) Extract rows from index 20 to 30
(c) Use .loc[] to select specific rows and columns by labels
(d) Use .iloc[] to select data using integer positions
➢ Briefly explain the difference between loc and iloc.'''
# (a) Select a single column and multiple columns
single_column = df["Age"]
multiple_columns = df[["Age", "Gender", "Course"]]
print("Single Column (Age):")
print(single_column.head())
print("Multiple Columns (Age and Gender):")
print(multiple_columns.head())
# (b) Extract rows from index 20 to 30
rows_20_to_30 = df[20:31]
print("Rows from index 20 to 30:")
print(rows_20_to_30)
# (c) Use .loc[] to select specific rows and columns by labels
loc_selection = df.loc[10:20, ["Student_ID", "Age", "Gender"]]
print("Using .loc[] to select specific rows and columns:")
print(loc_selection)
# (d) Use .iloc[] to select data using integer positions
iloc_selection = df.iloc[10:21, [0, 1, 2]]
print("Using .iloc[] to select data using integer positions:")
print(iloc_selection)

'''Q4.Value Counts [Hint: value_counts()]
(a) Find how many students belong to each Gender
(b) Identify the most preferred mobile app category
(c) Interpret what these counts tell you about usage trends'''
# (a) Find how many students belong to each Gender
gender_counts = df["Gender"].value_counts()
print("Number of students by Gender:")
print(gender_counts)
# (b) Identify the most preferred mobile app category
preferred_app_counts = df["Preferred_App"].value_counts()
print("Most preferred mobile app category:")
print(preferred_app_counts) 

'''Q5. Cross Tabulation [ hint: crosstab()]
(a) Create a cross-tabulation between Gender and Preferred_App
(b) Create a cross-tabulation between Year and Screen_Time_Before_Bed
(c) Write 2 insights from each table'''
# (a) Create a cross-tabulation between Gender and Preferred_App
gender_preferred_app_crosstab = pd.crosstab(df["Gender"], df["Preferred_App"])
print("Cross-tabulation between Gender and Preferred_App:")
print(gender_preferred_app_crosstab)
# (b) Create a cross-tabulation between Year and Screen_Time_Before_Bed
year_screen_time_crosstab = pd.crosstab(df["Year"], df["Screen_Time_Before_Bed"])
print("Cross-tabulation between Year and Screen_Time_Before_Bed:")
print(year_screen_time_crosstab)

'''Q6. Sorting the Dataset [ hint: sort_values() ]
(a) Sort students by Daily Mobile Usage Hours in descending order [ pass False to
ascending parameter]
(b) Sort by Academic Performance and Sleep Hours together
(c) Identify the top 5 students with highest mobile usage'''
# (a) Sort students by Daily Mobile Usage Hours in descending order
sorted_by_usage = df.sort_values(by="Daily_Usage_Hours", ascending=False)
print("Students sorted by Daily Mobile Usage Hours (descending):")
print(sorted_by_usage.head())
# (b) Sort by Academic Performance and Sleep Hours together
sorted_by_performance_sleep = df.sort_values(by=["Academic_Performance", "Sleep_Hours"], ascending=[False, True])
print("Students sorted by Academic Performance and Sleep Hours:")
print(sorted_by_performance_sleep.head())
# (c) Identify the top 5 students with highest mobile usage 
top_5_students = df.nlargest(5, "Daily_Usage_Hours")
print("Top 5 students with highest mobile usage:")
print(top_5_students)

'''Q7. Creating New Columns
(a) Create a column Total_Entertainment_Hours
(b) Create a categorical column Usage_Category (High / Moderate / Low based on
usage hours)
(c) Explain how new columns help in data analysis'''
# (a) Create a column Total_Entertainment_Hours
df["Total_Entertainment_Hours"] = df["Social_Media_Hours"] + df["Gaming_Hours"] + df["Video_Streaming_Hours"]
print("Dataset with Total_Entertainment_Hours column:")
print(df.head())
# (b) Create a categorical column Usage_Category based on usage hours
def categorize_usage(hours):
    if hours >= 8:
        return "High"
    elif hours >= 4:
        return "Moderate"
    else:
        return "Low"
df["Usage_Category"] = df["Daily_Usage_Hours"].apply(categorize_usage)
print("Dataset with Usage_Category column:")
print(df.head())

"""Removing Data [ hint: drop(), inplace parameter ]
(a) Drop one column that you think is less useful and justify why
(b) Remove students who sleep less than 5 hours
(c) Show the shape of dataset before and after removal"""
df.drop("Preferred_App", axis=1, inplace=True)
print("Dataset after dropping 'Preferred_App' column:")
print(df.head())
# (b) Remove students who sleep less than 5 hours
before_removal_shape = df.shape
df = df[df["Sleep_Hours"] >= 5]
after_removal_shape = df.shape
print("Dataset after removing students who sleep less than 5 hours:")
print(df.head())
# (c) Show the shape of dataset before and after removal
print("Shape of dataset before removal:", before_removal_shape)
print("Shape of dataset after removal:", after_removal_shape)

'''Column Renaming
(a) Rename at least two columns to more meaningful names
(b) Display the updated column list
(c) Why is renaming important in large datasets?'''
# renaming 2 columns to more meaningful names
new_data_set=df.rename(columns={"Daily_Usage_Hours": "Total_Daily_Usage_Hours",
                                "Academic_Performance": "GPA"}, inplace=True) 
# Display the updated column list
print("Updated column list:")
d2=df.info()
print(d2)

"""Applying Filters
Write Pandas code to:
(a) Find students who use mobiles more than 8 hours/day
(b) Find female students with GPA above 8
(c) Find students who use screens before bed and sleep less than 6 hours
(d) Explain how filtering helps in decision-making."""
# (a) Find students who use mobiles more than 8 hours/day
mobile_usage_filter = df[df["Total_Daily_Usage_Hours"] > 8]
print("Students who use mobiles more than 8 hours/day:")
print(mobile_usage_filter)
# (b) Find female students with GPA above 8
female_gpa_filter = df[(df["Gender"] == "female") & (df["GPA"] > 8)]
print("Female students with GPA above 8:")
print(female_gpa_filter)
# (c) Find students who use screens before bed and sleep less than 6 hours
screen_time_sleep_filter = df[(df["Screen_Time_Before_Bed"] == "yes") & (df["Sleep_Hours"] < 6)]
print("Students who use screens before bed and sleep less than 6 hours:")
print(screen_time_sleep_filter)

"""Section I: Grouping and Aggregation
Q11. GroupBy Operations
(a) Compute the average GPA for each Course
(b) Find the average mobile usage by Gender
(c) Calculate mean Sleep Hours for each Year of study."""
# (a) Compute the average GPA for each Course
average_gpa_by_course = df.groupby("Course")["GPA"].mean()
print("Average GPA for each Course:")
print(average_gpa_by_course)
# (b) Find the average mobile usage
average_mobile_usage_by_gender = df.groupby("Gender")["Total_Daily_Usage_Hours"].mean()
print("Average mobile usage by Gender:")
print(average_mobile_usage_by_gender)
# (c) Calculate mean Sleep Hours for each Year of study
mean_sleep_hours_by_year = df.groupby("Year")["Sleep_Hours"].mean()
print("Mean Sleep Hours for each Year of study:")
print(mean_sleep_hours_by_year)

"""Multiple Aggregations
Perform grouped aggregation to compute mean, max, and min of:
    Mobile Usage Hours
    GPA"""
mean_mobile_usage_gpa = df.groupby("Course").agg({"Total_Daily_Usage_Hours": ["mean", "max", "min"], "GPA": ["mean", "max", "min"]})
print("Grouped aggregation for Mobile Usage Hours and GPA:")
print(mean_mobile_usage_gpa)