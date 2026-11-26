import os
import pandas as pd
import mysql.connector

config = {
    "host": os.getenv("DB_HOST", "localhost"),
    "user": os.getenv("DB_USER", "root"),
    "password": os.getenv("DB_PASSWORD", "YOUR_MYSQL_PASSWORD"),
    "database": "student_performance",
}

query = """
SELECT s.student_id, s.student_name, s.class_name,
       m.subject, m.marks_obtained, m.max_marks
FROM students s
JOIN marks m ON s.student_id = m.student_id
ORDER BY s.student_id, m.subject;
"""

def main():
    conn = mysql.connector.connect(**config)
    try:
        df = pd.read_sql(query, conn)
    finally:
        conn.close()

    df = df.drop_duplicates()
    for col in ["marks_obtained", "max_marks"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    df = df.dropna(subset=["student_name", "subject", "marks_obtained", "max_marks"])
    df = df[(df.max_marks > 0) & (df.marks_obtained >= 0) &
            (df.marks_obtained <= df.max_marks)]

    summary = df.groupby(["student_id", "student_name"], as_index=False).agg(
        total_marks=("marks_obtained", "sum"),
        total_possible=("max_marks", "sum"),
        average_marks=("marks_obtained", "mean"))
    summary["percentage"] = summary.total_marks / summary.total_possible * 100
    # These grade bands are demo assumptions; change to match a real institution.
    summary["grade"] = summary.percentage.apply(
        lambda x: "A" if x >= 85 else "B" if x >= 70 else "C" if x >= 50 else "F")
    summary["result"] = summary.percentage.apply(lambda x: "Pass" if x >= 40 else "Fail")
    summary = summary.sort_values("percentage", ascending=False)

    subject_summary = df.groupby("subject", as_index=False).agg(
        average_marks=("marks_obtained", "mean")).sort_values("average_marks", ascending=False)

    print("\\nSTUDENT SUMMARY\\n", summary.round(2).to_string(index=False))
    print("\\nSUBJECT AVERAGES\\n", subject_summary.round(2).to_string(index=False))
    summary.to_csv("student_summary.csv", index=False)
    subject_summary.to_csv("subject_summary.csv", index=False)

if __name__ == "__main__":
    main()
