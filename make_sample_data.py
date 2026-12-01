"""Run once to create data/sample.csv (a fake campus placement dataset with deliberate problems)."""
import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
n = 300
branch = rng.choice(["CSE", "IT", "ECE", "AIML", "Mechanical"], n)
cgpa = np.clip(rng.normal(7.4, 1.0, n), 4, 10).round(2)
projects = rng.integers(0, 6, n)
internships = rng.integers(0, 4, n)
score = (cgpa * 8 + projects * 3 + internships * 4 + rng.normal(0, 5, n)).round(1)
salary = (3 + cgpa * 0.6 + projects * 0.4 + rng.exponential(1.2, n)).round(2)
dates = pd.date_range("2024-01-01", periods=n, freq="D").strftime("%Y-%m-%d")
df = pd.DataFrame({"student_id": [f"S{i:04d}" for i in range(n)], "branch": branch,
                   "cgpa": cgpa, "projects": projects, "internships": internships,
                   "aptitude_score": score, "package_lpa": salary, "test_date": dates})
# add problems on purpose so the Issues section has something to find
df.loc[rng.choice(n, 25, replace=False), "cgpa"] = np.nan
df.loc[rng.choice(n, 60, replace=False), "package_lpa"] = np.nan
df.loc[[5, 77], "aptitude_score"] = [400, -50]          # outliers
df.loc[[10, 11], "branch"] = [" cse", "Cse"]            # inconsistent text
df = pd.concat([df, df.iloc[:5]], ignore_index=True)    # duplicates
df.to_csv("data/sample.csv", index=False)
print("Created data/sample.csv", df.shape)
