# 🎓 Student Performance Analysis
## Education Domain – Data Analytics Portfolio (Project 2 of 5)

[![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://python.org)
[![pandas](https://img.shields.io/badge/pandas-2.0+-green.svg)](https://pandas.pydata.org)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

---

## 📋 Project Overview

A comprehensive analysis of student academic performance across a 4-grade institution (500 students, 5 subjects). This project uncovers the key drivers of academic success and provides actionable recommendations for educators and administrators.

**Domain:** Education  
**Dataset:** 500 students, 19 features, 5 subjects  
**Tools:** Python, Pandas, Matplotlib, Seaborn, SciPy  

---

## 📁 Repository Structure

```
student_performance_project/
├── README.md                          ← You are here
├── requirements.txt                   ← Python dependencies
├── data/
│   ├── student_performance.csv        ← Main dataset
│   └── generate_data.py               ← Dataset generator
├── notebooks/
│   └── student_performance_analysis.ipynb
├── reports/
│   └── student_analysis_report.docx   ← Full Word report
├── src/
│   ├── analysis_utils.py              ← Reusable functions
│   └── run_analysis.py                ← CLI runner
├── visualizations/                    ← 8 chart PNGs
├── presentation/
│   └── presentation_outline.md
└── docs/
    └── methodology.md
```

---

## 🚀 Quick Start

```bash
# 1. Clone
git clone https://github.com/yourusername/student-performance-analysis.git
cd student-performance-analysis

# 2. Install dependencies
pip install -r requirements.txt

# 3. Generate dataset
python data/generate_data.py

# 4. Open the notebook
jupyter notebook notebooks/student_performance_analysis.ipynb
```

---

## 📊 Key Findings

| Finding | Value |
|---------|-------|
| Overall Pass Rate | 99.8% |
| Average Score | 74.48 / 100 |
| Attendance-Score Correlation | r = 0.51 (p < 0.001) |
| Study Hours Correlation | r = 0.44 (p < 0.001) |
| Gender Gap | Not significant (p = 0.55) |
| SES Score Gap | ~8 points (High vs Low) |

---

## 🎯 Top Recommendations

1. Launch Attendance Improvement Programme (target: <75% attendees)
2. Introduce Math & Science remedial after-school classes
3. Create digital resource library for low-SES students
4. Implement peer tutoring / study buddy system
5. Run parental engagement workshops monthly

---

## 📈 Visualizations

| # | Chart | Key Insight |
|---|-------|-------------|
| 1 | Score Distribution | Math has widest spread & lowest mean |
| 2 | Grade Distribution | 52% students at B grade |
| 3 | Attendance vs Score | r=0.51 strong positive correlation |
| 4 | Subject by Gender | No significant gender gap |
| 5 | Correlation Heatmap | Attendance & study hours top predictors |
| 6 | Grade Level & SES | High-SES students +8 points avg |
| 7 | Study Hours Impact | 6+ hrs/day → ~83 avg score |
| 8 | Parent Education | Post-grad parents → +6 pts avg |
