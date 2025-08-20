
import os
import io
import base64
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from datetime import datetime

email_for_verification = "23ds3000034@ds.study.iitm.ac.in"
data_path = "employees.csv"
html_path = "employee_performance_analysis.html"

rng = np.random.default_rng(42)

if os.path.exists(data_path):
    df = pd.read_csv(data_path)
else:
    n = 100
    departments = ["Operations", "Sales", "HR", "Engineering", "Finance", "Marketing"]
    regions = ["North", "South", "East", "West", "Central"]
    performance_scores = rng.normal(loc=75, scale=10, size=n).clip(0, 100).round(1)
    salaries = rng.normal(loc=70000, scale=12000, size=n).clip(30000, 150000).round(0)
    years_at_company = rng.integers(0, 20, size=n)
    ages = rng.integers(21, 60, size=n)

    df = pd.DataFrame({
        "EmployeeID": range(1, n+1),
        "Department": rng.choice(departments, size=n, p=[0.22, 0.18, 0.12, 0.24, 0.12, 0.12]),
        "Region": rng.choice(regions, size=n),
        "PerformanceScore": performance_scores,
        "Salary": salaries,
        "YearsAtCompany": years_at_company,
        "Age": ages
    })
    df.to_csv(data_path, index=False)

ops_count = int((df["Department"] == "Operations").sum())
print(f"Frequency count for 'Operations' department: {ops_count}")

dept_counts = df["Department"].value_counts().sort_index()
plt.figure(figsize=(8, 5))
plt.bar(dept_counts.index, dept_counts.values)
plt.title("Department Distribution (Histogram)")
plt.xlabel("Department")
plt.ylabel("Count of Employees")
plt.xticks(rotation=30, ha="right")
plt.tight_layout()

buf = io.BytesIO()
plt.savefig(buf, format="png", dpi=150, bbox_inches="tight")
plt.close()
buf.seek(0)
img_base64 = base64.b64encode(buf.read()).decode("utf-8")

generated_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
html = f"""<!DOCTYPE html>
<html lang='en'>
<head><meta charset='utf-8'><title>Employee Performance Analysis</title></head>
<body>
  <h1>Employee Performance Analysis — Department Distribution</h1>
  <p><b>Email (verification):</b> {email_for_verification}</p>
  <p><b>Generated at:</b> {generated_at}</p>
  <p><b>Frequency count for 'Operations' department:</b> {ops_count}</p>
  <img src='data:image/png;base64,{img_base64}' alt='Department Histogram'/>
</body></html>"""

with open(html_path, "w", encoding="utf-8") as f:
    f.write(html)
