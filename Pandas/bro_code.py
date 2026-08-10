import pandas as pd
# print(pd.__version__)

# Series = A Pandas 1-Dimensional labeled array that can hold any data type
#          Think of it like a single column in a spreadsheet (1-Dimensional)

data = [100, 102, 104]
series = pd.Series(data)
# print(series)     #   dtype: int64

data = [100.1, 102.2, 104.3]
series = pd.Series(data)
# print(series)     #   dtype: float64

data = ["A", "B", "C"]
series = pd.Series(data)
# print(series)     #   dtype: str

data = [True, False, True]
series = pd.Series(data)
# print(series)     #   dtype: bool



data = [100, 102, 104]
series = pd.Series(data, index=["a", "b", "c"])
# print(series)     #   label   a, b, c

data = [100, 102, 104]
series = pd.Series(data, index=["a", "b", "c"])
# print(series.loc["b"])  # location by labels
# print(series.loc["d"])  # KeyError : 'd'

series.loc["c"] = 200
# print(series.loc["c"])
# print(series)

# print(series.iloc[0])   #   locate by integer location
# print(series.iloc[2])



data = [100, 102, 104, 200, 202]
# series = pd.Series(data, index=["a", "b", "c"]) # ValueError: Length of values (5) does not match length of index (3)
series = pd.Series(data, index=["a", "b", "c", "d", "e"])
# print(series)

# print(series[series < 200])


calories = {"Day 1": 1750, "Day 2": 2100, "Day 3": 1700}
series = pd.Series(calories)
# print(series)
# print(series.loc["Day 2"])

series.loc["Day 3"] += 500
# print(series.loc["Day 3"])
# print(series)

# print(series[series >= 2000])




# DataFrame = A tabular data structure with rows AND columns. (2 Dimensional)
#             Similar to an Excel spreadsheet

data = {
    "Name": ["Spongebob", "Patrick", "Squidward"],
    "Age": [30, 35, 50]
}

df = pd.DataFrame(data)
# print(df)

df = pd.DataFrame(data, index=["Employee 1", "Employee 2", "Employee 3"])
# print(df)

# print(df.loc["Employee 2"])
# print(df.iloc[0])


#   Add a new column

df["Job"] = ["Cook", "N/A", "Cashier"]
# print(df)


#   Add a new row

# new_row = pd.DataFrame(
#     [{"Name": "Sandy", "Age": 28, "Job": "Engineer"}]
# )   #   by default index is 0

new_row = pd.DataFrame(
    [{"Name": "Sandy", "Age": 28, "Job": "Engineer"}],
    index=["Employee 4"]
)
df = pd.concat([df, new_row])
# print(df)


#   Add a new rows
new_rows = pd.DataFrame(
    [
    {"Name": "Peter", "Age": 35, "Job": "N/A"},
    {"Name": "Eugene", "Age": 60, "Job": "Manager"}],
    index=["Employee 5", "Employee 6"]
)

df = pd.concat([df, new_rows])
# print(df)

