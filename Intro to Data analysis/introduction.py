import pandas as pd
import numpy as np

employees = {
    "name": ["Joshua", "Max", "Aarav", "Daniel", "Dante", "Cian", "Calder", "Kotak", "Rashmi", "Arnov"], 
    "id": [823, 234, 990, 128, 432, 869, 486, 226, 661, 315],
    "department": ["IT", "Commerce", "Finance", "Finance", "Manufacturing", "IT", "HR", "Data Science", "Commerce", "Manufacturing"]
}

employees_df = pd.DataFrame(employees)
# print(employees_df)
# print(employees_df["name"])
# print(employees_df[["name", "id"]])
# print(employees_df.head())
# print(employees_df.shape)
# print(type(employees_df["name"]))
# print(employees_df["department"].shape)
# print(employees_df.info())
# print(employees_df.describe())

# Loading CSV files as dataframes
titanic_df = pd.read_csv("Datasets/titanic.csv")
# print(titanic_df.head())
# print(titanic_df.shape)
# print(titanic_df.info())
# print(titanic_df[["Survived", "Pclass"]].head())
# print(titanic_df["Age"]> 25)
# print(titanic_df[titanic_df["Age"]< 25])
# classes = titanic_df[titanic_df["Pclass"]> 1]
# print(classes[["Pclass", "Name"]].head(10))
classes = titanic_df[(titanic_df["Pclass"] == 1) & (titanic_df["Age"] < 18)]
print(classes[["Pclass", "Name"]].head(10))