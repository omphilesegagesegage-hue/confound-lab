import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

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

def create_chart(df, output_file="results.png"):
    # 1. Calculate the numbers (same logic as Phase 3)
    raw_means = df.groupby("group")["test_score"].mean()
    controlled_means = df.groupby(["income_tier", "group"])["test_score"].mean().unstack()

    # 2. Create a figure with 1 row and 2 side-by-side panels
    fig, axes = plt.subplots(1, 2, figsize=(10, 4.5), sharey=True)

    # --- LEFT PANEL: Raw Average (Before) ---
    raw_means.plot(kind="bar", ax=axes[0], color=["#4C72B0", "#DD8452"], edgecolor="black")
    axes[0].set_title("Before: Raw Average\n(Gap = 14.60 pts)", fontsize=12, fontweight="bold")
    axes[0].set_xlabel("Group")
    axes[0].set_ylabel("Average Test Score")
    axes[0].set_ylim(0, 100)
    axes[0].tick_params(axis="x", rotation=0)

    # Add exact numbers on top of each bar
    for bar in axes[0].patches:
        height = bar.get_height()
        axes[0].text(bar.get_x() + bar.get_width() / 2, height + 1.5,
                     f"{height:.1f}", ha="center", va="bottom", fontweight="bold")

    # --- RIGHT PANEL: Controlled by Income (After) ---
    controlled_means.plot(kind="bar", ax=axes[1], color=["#4C72B0", "#DD8452"], edgecolor="black")
    axes[1].set_title("After: Controlled by Income\n(Gap ≈ 0.12 pts | Shrank 99.1%)", fontsize=12, fontweight="bold")
    axes[1].set_xlabel("Income Tier")
    axes[1].tick_params(axis="x", rotation=0)
    axes[1].legend(title="Group")

    # Add exact numbers on top of each bar
    for bar in axes[1].patches:
        height = bar.get_height()
        axes[1].text(bar.get_x() + bar.get_width() / 2, height + 1.5,
                     f"{height:.1f}", ha="center", va="bottom", fontweight="bold")

    # 3. Clean up spacing, save as PNG, and show it
    plt.tight_layout()
    plt.savefig(output_file, dpi=150)
    print(f"Saved chart to {output_file}")
    plt.show()

if __name__ == "__main__":
    data = load_data()
    create_chart(data)