import sqlite3
import pandas as pd

def load_data(db_path="stats.db"):
    conn = sqlite3.connect(db_path)
    query = """
    SELECT
        d.student_id,
        d.[group],
        d.income_tier,
        s.test_score
    FROM demographics AS d
    INNER JOIN scores AS s
        ON d.student_id = s.student_id
    """
    df = pd.read_sql_query(query, conn)
    conn.close()
    return df

def run_reality_check(df, group_col="group", control_col="income_tier", target_col="test_score"):
   
    raw_means = df.groupby(group_col)[target_col].mean()
    raw_gap = abs(raw_means.iloc[0] - raw_means.iloc[1])

    print("--- 1. RAW AVERAGE (Uncontrolled) ---")
    print(raw_means.round(2))
    print(f"Raw Gap: {raw_gap:.2f} points\n")

    controlled_means = df.groupby([control_col, group_col])[target_col].mean().unstack()
    controlled_means["gap"] = (controlled_means.iloc[:, 0] - controlled_means.iloc[:, 1]).abs()

    print(f"--- 2. CONTROLLED BY '{control_col}' ---")
    print(controlled_means.round(2))

   
    avg_controlled_gap = controlled_means["gap"].mean()
    pct_shrank = ((raw_gap - avg_controlled_gap) / raw_gap) * 100

    print("\n--- 3. REALITY CHECK SUMMARY ---")
    print(f"Raw Gap:        {raw_gap:.2f} points")
    print(f"Controlled Gap: {avg_controlled_gap:.2f} points")
    print(f"Gap Shrank By:  {pct_shrank:.1f}%")

if __name__ == "__main__":
    data = load_data()
    run_reality_check(data)