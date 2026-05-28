# 🎓 Student Performance Analysis
### Education Domain — Data Analytics Portfolio · Project 2 of 5

[![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://python.org)
[![pandas](https://img.shields.io/badge/pandas-2.0+-green.svg)](https://pandas.pydata.org)
[![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-orange.svg)](https://jupyter.org)
[![SciPy](https://img.shields.io/badge/SciPy-1.10+-8CAAE6.svg)](https://scipy.org)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

---

## 📌 Overview

A comprehensive data analytics project that examines the academic performance of **500 students across 4 grade levels and 5 subjects**. The goal is to uncover the key drivers of academic success — attendance, study habits, socioeconomic background, and parental education — and translate findings into actionable recommendations for educators and school administrators.

> **Dataset:** 500 students · 19 features · 5 subjects · Grades 9–12  
> **Stack:** Python, Pandas, Matplotlib, Seaborn, SciPy  
> **Output:** 8 visualisations · Statistical tests · Word report · Presentation outline

---

## 📁 Project Structure

```
student_performance_project/
│
├── 📓 notebooks/
│   └── student_performance_analysis.ipynb   ← Main analysis notebook
│
├── 🗂️ data/
│   ├── student_performance.csv              ← Dataset (500 students)
│   └── generate_data.py                     ← Reproducible data generator (seed=42)
│
├── 🔧 src/
│   ├── analysis_utils.py                    ← All reusable functions & visualisations
│   ├── run_analysis.py                      ← CLI runner (runs full pipeline)
│   └── __init__.py
│
├── 📊 visualisations/                       ← 8 auto-generated chart PNGs
│
├── 📄 reports/
│   └── student_analysis_report.docx         ← Full formatted Word report
│
├── 🎤 presentation/
│   └── presentation_outline.md
│
├── 📚 docs/
│   └── methodology.md                       ← Statistical methods & design decisions
│
├── requirements.txt
└── README.md
```

---

## 🚀 Quick Start

### Option 1 — Jupyter Notebook (Recommended)

```bash
# 1. Clone the repository
git clone https://github.com/yourusername/student-performance-analysis.git
cd student-performance-analysis

# 2. Install dependencies
pip install -r requirements.txt

# 3. (Optional) Generate a fresh dataset
python data/generate_data.py

# 4. Launch the notebook
jupyter notebook notebooks/student_performance_analysis.ipynb
```

### Option 2 — Run Full Pipeline via CLI

```bash
python src/run_analysis.py
```

This runs all analysis steps and saves all 8 charts to `visualisations/`.

### Option 3 — Kaggle / Google Colab

Upload all files **flat** (no subfolders). The notebook auto-detects the layout and adjusts imports accordingly.

---

## 📦 Requirements

```
pandas >= 2.0.0
numpy >= 1.24.0
matplotlib >= 3.7.0
seaborn >= 0.12.0
scipy >= 1.10.0
jupyter >= 1.0.0
```

Install all at once:
```bash
pip install -r requirements.txt
```

---

## 📊 Key Findings

| # | Finding | Metric |
|---|---------|--------|
| 1 | **Attendance is the #1 predictor** of performance | r = 0.51, p < 0.001 |
| 2 | **Study hours** strongly correlate with scores | r = 0.44, p < 0.001 |
| 3 | **Math & Science** have the lowest pass rates | Targeted intervention needed |
| 4 | **No significant gender gap** in performance | p = 0.55 (not significant) |
| 5 | **Socioeconomic status** influences outcomes | High-SES students score ~8 pts higher |
| 6 | **Parental education** matters | Post-grad parents → +6 pts avg |
| 7 | **Overall pass rate** | 99.8% |
| 8 | **Average score across all students** | 74.48 / 100 |

---

## 📈 Visualisations

| Chart | File | Key Insight |
|-------|------|-------------|
| Score Distribution | `01_score_distribution.png` | Math has the widest spread & lowest mean |
| Grade Distribution | `02_grade_distribution.png` | 52% of students achieved a B grade |
| Attendance vs Score | `03_attendance_vs_score.png` | Strong positive trend (r = 0.51) |
| Subject by Gender | `04_subject_comparison.png` | No significant gender difference across subjects |
| Correlation Heatmap | `05_correlation_heatmap.png` | Attendance & study hours are top predictors |
| Grade Level & SES | `06_grade_and_ses.png` | High-SES students average ~8 points higher |
| Study Hours Impact | `07_study_hours_impact.png` | Students studying 6+ hrs/day average ~83 |
| Parent Education | `08_parent_education.png` | Post-graduate parents → highest pass rates |

---

## 🧪 Statistical Methods

| Test | Variables | Purpose |
|------|-----------|---------|
| Pearson Correlation | Attendance % vs Subject Scores | Quantify linear relationship |
| Pearson Correlation | Study Hours vs Average Score | Quantify linear relationship |
| Independent T-Test | Male vs Female Average Score | Test for gender performance gap |
| OLS Regression (visual) | Scatter plots with trendlines | Visualise relationships |

**Significance level:** α = 0.05 for all hypothesis tests.  
**Dataset:** Simulated using `numpy` (seed=42) modelled on real-world Kaggle student datasets.

---

## 💡 Recommendations

Based on the analysis, the following interventions are recommended:

1. 📌 **Attendance Programme** — Flag and support students falling below 75% attendance
2. 📌 **Math & Science Remedial Classes** — After-school sessions targeting the two lowest-performing subjects
3. 📌 **Study Buddy / Peer Tutoring System** — Pair low-study-hours students with high performers
4. 📌 **Digital Resource Library** — Provide internet access and materials for low-SES students
5. 📌 **Parental Engagement Workshops** — Monthly sessions to involve families in the learning process

---

## 🏗️ Module Reference (`analysis_utils.py`)

| Function | Description |
|----------|-------------|
| `load_and_validate(path)` | Loads CSV, prints shape, missing values, dtypes |
| `data_quality_report(df)` | Checks for out-of-range scores and attendance values |
| `subject_summary(df)` | Mean, median, std, min, max and pass rate per subject |
| `grade_distribution(df)` | Student count by grade letter (A+, A, B, C, D, F) |
| `attendance_correlation(df)` | Pearson r and p-value: attendance vs each subject |
| `gender_ttest(df)` | Independent t-test: male vs female average score |
| `study_hours_correlation(df)` | Pearson r and p-value: study hours vs average score |
| `plot_score_distribution(df)` | Histograms with mean/median lines per subject |
| `plot_grade_distribution(df)` | Bar chart + pie chart of grade letters |
| `plot_attendance_vs_score(df)` | Scatter with regression line + binned bar chart |
| `plot_subject_comparison(df)` | Grouped bar (by gender) + box plots per subject |
| `plot_correlation_heatmap(df)` | Seaborn heatmap of all numeric correlations |
| `plot_grade_vs_class(df)` | Average score by grade level and SES |
| `plot_study_hours_impact(df)` | Scatter + binned bar chart by study hours |
| `plot_parent_education_impact(df)` | Average score and pass rate by parent education |

---

## 📝 Notebook Sections

1. **Data Loading & Validation** — Load CSV, inspect shape, check for missing values & duplicates
2. **Descriptive Statistics** — Subject summaries, pass/fail rates, grade distribution
3. **Score Distribution Analysis** — Per-subject histograms
4. **Attendance Impact** — Pearson correlation + scatter plot
5. **Subject & Gender Analysis** — T-test + grouped bar charts
6. **Correlation Analysis** — Full heatmap of all numeric features
7. **Grade & Socioeconomic Analysis** — Performance by grade and SES
8. **Study Hours Impact** — Correlation + binned average scores
9. **Parental Education Impact** — Pass rates and scores by parent education level
10. **Key Findings & Recommendations** — Summary of insights and action plan

---

## 🤝 Contributing

Pull requests are welcome. For major changes, please open an issue first to discuss what you'd like to change.

---

## 📃 License

This project is licensed under the [MIT License](LICENSE).

---

*Part of a 5-project Data Analytics Portfolio — Education Domain*
