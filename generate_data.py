import pandas as pd
import numpy as np

np.random.seed(42)
n = 500

names_m = ["Aarav","Vivaan","Aditya","Vihaan","Arjun","Sai","Rahul","Rohan","Karthik","Dev",
           "Rajan","Ankit","Suresh","Vijay","Manish","Nikhil","Amit","Deepak","Rajesh","Sandeep"]
names_f = ["Aadhya","Ananya","Saanvi","Priya","Meera","Divya","Pooja","Neha","Kavya","Shreya",
           "Riya","Sunita","Lakshmi","Geeta","Seema","Swati","Ankita","Preeti","Nisha","Asha"]

genders = np.random.choice(["Male","Female"], n, p=[0.52,0.48])
names = [np.random.choice(names_m) if g == "Male" else np.random.choice(names_f) for g in genders]

grades = np.random.choice(["Grade 9","Grade 10","Grade 11","Grade 12"], n)
sections = np.random.choice(["A","B","C","D"], n)
student_ids = [f"STU{str(i+1001).zfill(4)}" for i in range(n)]

# Socioeconomic factor affects performance
ses = np.random.choice(["Low","Medium","High"], n, p=[0.25,0.50,0.25])
ses_boost = {"Low": -5, "Medium": 0, "High": 5}
boost = np.array([ses_boost[s] for s in ses])

# Attendance (60-100%)
attendance = np.clip(np.random.normal(78, 12, n), 55, 100).round(1)

# Study hours per day
study_hours = np.clip(np.random.normal(3.5, 1.2, n) + (attendance - 78) * 0.02, 0.5, 8).round(1)

# Scores for 5 subjects (influenced by attendance + study hours + SES)
def gen_score(base, att, study, boost):
    return np.clip(np.random.normal(base + (att-78)*0.3 + study*2 + boost, 10, n), 35, 100).round(1)

math    = gen_score(62, attendance, study_hours, boost)
science = gen_score(65, attendance, study_hours, boost)
english = gen_score(68, attendance, study_hours, boost)
social  = gen_score(70, attendance, study_hours, boost)
hindi   = gen_score(72, attendance, study_hours, boost)

avg_score = ((math + science + english + social + hindi) / 5).round(2)

def grade_letter(s):
    if s >= 90: return "A+"
    elif s >= 80: return "A"
    elif s >= 70: return "B"
    elif s >= 60: return "C"
    elif s >= 50: return "D"
    else: return "F"

grade_letter_col = [grade_letter(s) for s in avg_score]
pass_fail = ["Pass" if s >= 50 else "Fail" for s in avg_score]

extracurricular = np.random.choice(["Yes","No"], n, p=[0.45,0.55])
parent_education = np.random.choice(["Primary","Secondary","Graduate","Post-Graduate"], n, p=[0.15,0.35,0.35,0.15])
internet_access = np.random.choice(["Yes","No"], n, p=[0.70,0.30])

df = pd.DataFrame({
    "StudentID": student_ids,
    "Name": names,
    "Gender": genders,
    "Grade": grades,
    "Section": sections,
    "Attendance_Pct": attendance,
    "Study_Hours_Per_Day": study_hours,
    "Math_Score": math,
    "Science_Score": science,
    "English_Score": english,
    "Social_Score": social,
    "Hindi_Score": hindi,
    "Average_Score": avg_score,
    "Grade_Letter": grade_letter_col,
    "Pass_Fail": pass_fail,
    "Extracurricular": extracurricular,
    "Parent_Education": parent_education,
    "Internet_Access": internet_access,
    "Socioeconomic_Status": ses,
})

df.to_csv("/home/claude/student_performance_project/data/student_performance.csv", index=False)
print(f"Dataset generated: {df.shape}")
print(df.head(3))
print("\nPass rate:", (df["Pass_Fail"]=="Pass").mean().round(3))
print("Avg score:", df["Average_Score"].mean().round(2))
