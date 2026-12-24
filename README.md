# Confound-Lab

A Python and SQLite tool that joins separate datasets and exposes **confounding variables**—showing how raw statistical gaps shrink or vanish when you control for underlying factors.

![Before vs. After: Raw Average vs. Controlled by Income](results.png)

## Why This Exists
Raw correlations are easily fooled. When comparing two groups, a large gap often disappears once you compare people inside the same economic bracket (**stratification**). This project automates that reality check and visualizes the result.

## Example Result (Included Sample Data)
- **Raw Gap (ignoring income):** `Group_A` (80.2) vs. `Group_B` (65.6) → **14.60-point gap**
- **Controlled Gap (same income tier):** **~0.12-point gap**
- **Gap Shrank By:** **99.1%**

## Project Structure
| File | Purpose |
| :--- | :--- |
| `demographics.csv` / `scores.csv` | Separate sample datasets to simulate real-world tables |
| `build_db.py` | Loads CSVs into SQLite (`stats.db`) and runs a SQL `INNER JOIN` |
| `analyze.py` | Calculates raw vs. controlled averages and % gap reduction |
| `visualize.py` | Generates the side-by-side chart (`results.png`) |
| `main.py` | Interactive terminal menu to run any step or the full pipeline |

## How to Run Locally
1. Install dependencies:
   ```bash
   pip install pandas matplotlib
