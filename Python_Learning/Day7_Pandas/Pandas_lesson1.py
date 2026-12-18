import pandas as pd

subjects = pd.Series(["Python", "Java", "SQL", "Machine Learning"])
print(subjects)


data = {
    "Name": ["Alex", "John", "Sarah", "David"],
    "Age": [22, 21, 23, 20],
    "Marks": [75, 60, 90, 45]
}

df = pd.DataFrame(data)
print(df)

