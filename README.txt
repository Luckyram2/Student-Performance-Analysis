STUDENT PERFORMANCE ANALYSIS — PYTHON, SQL, MYSQL, PANDAS, NUMPY

1. Install and start MySQL Server.
2. Open MySQL Workbench; run schema.sql. It creates the database, tables, and sample data.
3. In a terminal in this folder run: python -m pip install -r requirements.txt
4. Set your MySQL password:
   Windows PowerShell: $env:DB_PASSWORD="your_password"
   macOS/Linux: export DB_PASSWORD="your_password"
5. Run: python student_analysis.py

The script joins student and marks tables, removes duplicate/invalid rows, calculates
totals, averages, percentages, demo grades and pass/fail, and saves two CSV reports.
Grade thresholds in the code are illustrative, not official academic rules.
Do not publish real student data or database passwords.
