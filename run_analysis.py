"""
run_analysis.py – CLI runner for Student Performance Analysis
Run: python src/run_analysis.py
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from src.analysis_utils import *

BASE = os.path.join(os.path.dirname(__file__), '..')

def main():
    print("=" * 60)
    print("  STUDENT PERFORMANCE ANALYSIS – Full Pipeline")
    print("=" * 60)

    df = load_and_validate(os.path.join(BASE, 'data/student_performance.csv'))

    print("\n── Data Quality Check ──")
    issues = data_quality_report(df)
    print("Issues found:", issues if issues else "None ✓")

    print("\n── Subject Summary ──")
    print(subject_summary(df).to_string())

    print("\n── Grade Distribution ──")
    print(grade_distribution(df).to_string())

    print("\n── Statistical Tests ──")
    att = attendance_correlation(df)
    print(f"Attendance vs Avg Score: r={att['Average_Score']['r']}, p={att['Average_Score']['p_value']}, sig={att['Average_Score']['significant']}")

    gt = gender_ttest(df)
    print(f"Gender T-Test: t={gt['t_statistic']}, p={gt['p_value']}, sig={gt['significant']}")

    sc = study_hours_correlation(df)
    print(f"Study Hours vs Score: r={sc['r']}, p={sc['p_value']}, sig={sc['significant']}")

    print("\n── Generating Visualizations ──")
    vdir = os.path.join(BASE, 'visualizations')
    os.makedirs(vdir, exist_ok=True)

    plot_score_distribution(df, os.path.join(vdir, '01_score_distribution.png'))
    plot_grade_distribution(df, os.path.join(vdir, '02_grade_distribution.png'))
    plot_attendance_vs_score(df, os.path.join(vdir, '03_attendance_vs_score.png'))
    plot_subject_comparison(df, os.path.join(vdir, '04_subject_comparison.png'))
    plot_correlation_heatmap(df, os.path.join(vdir, '05_correlation_heatmap.png'))
    plot_grade_vs_class(df, os.path.join(vdir, '06_grade_and_ses.png'))
    plot_study_hours_impact(df, os.path.join(vdir, '07_study_hours_impact.png'))
    plot_parent_education_impact(df, os.path.join(vdir, '08_parent_education.png'))

    print("\n✓ Analysis complete. Check visualizations/ for charts.")

if __name__ == '__main__':
    main()
