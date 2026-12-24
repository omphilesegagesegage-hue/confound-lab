import pandas as pd

df = pd.read_csv("students.csv")
print("--FIRST 5 ROWS--")
print(df.head())
print("\n--- RAW AVERAGE SCORE ---")
print(df.groupby("group")["test_score"].mean())