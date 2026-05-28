# Methodology Documentation

## Data Collection
Simulated dataset of 500 students using numpy (seed=42) to ensure reproducibility.  
Modelled after real-world Kaggle student performance datasets.

## Variables
- **Continuous**: Attendance %, Study Hours/Day, Subject Scores, Average Score
- **Categorical**: Gender, Grade, Section, Pass/Fail, Grade Letter, SES, Parent Education, Internet Access, Extracurricular

## Score Design
Subject scores are generated using `np.random.normal(base_mean, std=10)` influenced by:
- Attendance percentage (higher → higher scores)
- Daily study hours (positive weight)
- Socioeconomic status (Low: -5, Medium: 0, High: +5)

## Statistical Tests Used
| Test | Variables | Purpose |
|------|-----------|---------|
| Pearson Correlation | Attendance vs Scores | Quantify linear relationship |
| Pearson Correlation | Study Hours vs Scores | Quantify linear relationship |
| Independent T-Test | Male vs Female avg | Test gender performance gap |
| OLS Regression (visual) | Scatter with trendline | Visualise relationships |

## Significance Level
Alpha = 0.05 for all hypothesis tests.

## Visualization Standards
- DPI: 150 for all saved figures
- Colorblind-friendly palette used where possible
- Mean/median reference lines on all distribution plots
- Regression lines on scatter plots with r-values displayed
