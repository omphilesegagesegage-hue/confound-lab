import sqlite3
import pandas as pd

demographics = pd.read_csv("demographics.csv")
scores = pd.read_csv("scores")

conn = sqlite3.connect("stats.db")

demographics.to_sql("demographics", conn, if_exists="replace", index=False)
scores.to_sql("scores", conn, if_exists="replace", index=False)

query = """
SELECT
      d.students_id
      d.[group],
      d.income_tier,
      s.test_score
    FROM demographics AS d
    INNER JOIN scores AS s
          ON d.student_id = s.students_id
        
"""

merged_df = pd.read_sql_query(query, conn)
conn.close()

print("--- JOIN TABLE FROM SQL ---")
print(merged_df)
