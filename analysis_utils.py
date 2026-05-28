"""
Student Performance Analysis - Reusable Utility Functions
=========================================================
Author: Data Analytics Portfolio
Project: Education Domain Analysis
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import seaborn as sns
from scipy import stats
import warnings
warnings.filterwarnings('ignore')

# ── Colour palette ──────────────────────────────────────────────────────────
PALETTE = {
    "primary":   "#2E86AB",
    "secondary": "#A23B72",
    "accent":    "#F18F01",
    "success":   "#44BBA4",
    "danger":    "#E94F37",
    "neutral":   "#6C757D",
    "bg":        "#F8F9FA",
    "text":      "#212529",
}
GRADE_COLORS = {"A+": "#2ecc71", "A": "#27ae60", "B": "#3498db",
                "C": "#f39c12", "D": "#e67e22", "F": "#e74c3c"}

def set_style():
    plt.rcParams.update({
        "figure.facecolor": "white",
        "axes.facecolor": "#FAFAFA",
        "axes.grid": True,
        "grid.alpha": 0.3,
        "font.family": "DejaVu Sans",
        "font.size": 11,
        "axes.titlesize": 13,
        "axes.titleweight": "bold",
        "axes.labelsize": 11,
    })

# ── Data Loading & Validation ────────────────────────────────────────────────

def load_and_validate(filepath: str) -> pd.DataFrame:
    df = pd.read_csv(filepath)
    print("=" * 50)
    print("DATASET OVERVIEW")
    print("=" * 50)
    print(f"Shape           : {df.shape[0]} rows × {df.shape[1]} columns")
    print(f"Memory usage    : {df.memory_usage(deep=True).sum() / 1024:.1f} KB")
    print(f"\nMissing values  :")
    mv = df.isnull().sum()
    if mv.sum() == 0:
        print("  None found ✓")
    else:
        print(mv[mv > 0])
    print(f"\nDuplicate rows  : {df.duplicated().sum()}")
    print(f"\nColumn types    :")
    print(df.dtypes.to_string())
    return df

def data_quality_report(df: pd.DataFrame) -> dict:
    score_cols = ["Math_Score","Science_Score","English_Score","Social_Score","Hindi_Score"]
    issues = {}
    for col in score_cols:
        out_of_range = df[(df[col] < 0) | (df[col] > 100)]
        if len(out_of_range):
            issues[col] = f"{len(out_of_range)} out-of-range values"
    att_issues = df[(df["Attendance_Pct"] < 0) | (df["Attendance_Pct"] > 100)]
    if len(att_issues):
        issues["Attendance_Pct"] = f"{len(att_issues)} invalid values"
    return issues

# ── Descriptive Statistics ────────────────────────────────────────────────────

def subject_summary(df: pd.DataFrame) -> pd.DataFrame:
    score_cols = ["Math_Score","Science_Score","English_Score","Social_Score","Hindi_Score"]
    summary = df[score_cols].agg(["mean","median","std","min","max"]).T.round(2)
    summary.columns = ["Mean","Median","Std","Min","Max"]
    summary["Pass_Rate_%"] = [(df[c] >= 50).mean() * 100 for c in score_cols]
    summary["Pass_Rate_%"] = summary["Pass_Rate_%"].round(1)
    return summary

def grade_distribution(df: pd.DataFrame) -> pd.Series:
    order = ["A+","A","B","C","D","F"]
    counts = df["Grade_Letter"].value_counts().reindex(order, fill_value=0)
    return counts

def pass_fail_by_group(df: pd.DataFrame, group_col: str) -> pd.DataFrame:
    result = df.groupby(group_col)["Pass_Fail"].value_counts(normalize=True).unstack(fill_value=0) * 100
    return result.round(1)

# ── Correlation & Statistical Tests ─────────────────────────────────────────

def attendance_correlation(df: pd.DataFrame) -> dict:
    score_cols = ["Math_Score","Science_Score","English_Score","Social_Score","Hindi_Score","Average_Score"]
    results = {}
    for col in score_cols:
        r, p = stats.pearsonr(df["Attendance_Pct"], df[col])
        results[col] = {"r": round(r, 4), "p_value": round(p, 6),
                        "significant": p < 0.05}
    return results

def gender_ttest(df: pd.DataFrame) -> dict:
    male   = df[df["Gender"] == "Male"]["Average_Score"]
    female = df[df["Gender"] == "Female"]["Average_Score"]
    t, p   = stats.ttest_ind(male, female)
    return {"t_statistic": round(t, 4), "p_value": round(p, 6),
            "male_mean": round(male.mean(), 2), "female_mean": round(female.mean(), 2),
            "significant": p < 0.05}

def study_hours_correlation(df: pd.DataFrame) -> dict:
    r, p = stats.pearsonr(df["Study_Hours_Per_Day"], df["Average_Score"])
    return {"r": round(r, 4), "p_value": round(p, 6), "significant": p < 0.05}

# ── Visualisations ────────────────────────────────────────────────────────────

def plot_score_distribution(df: pd.DataFrame, save_path: str = None):
    set_style()
    score_cols = ["Math_Score","Science_Score","English_Score","Social_Score","Hindi_Score"]
    fig, axes = plt.subplots(2, 3, figsize=(16, 9))
    axes = axes.flatten()
    colors = [PALETTE["primary"], PALETTE["secondary"], PALETTE["accent"],
              PALETTE["success"], PALETTE["danger"]]
    for i, (col, color) in enumerate(zip(score_cols, colors)):
        ax = axes[i]
        ax.hist(df[col], bins=20, color=color, alpha=0.8, edgecolor="white", linewidth=0.5)
        ax.axvline(df[col].mean(), color="#212529", linestyle="--", linewidth=1.5,
                   label=f"Mean: {df[col].mean():.1f}")
        ax.axvline(df[col].median(), color="#E94F37", linestyle=":", linewidth=1.5,
                   label=f"Median: {df[col].median():.1f}")
        ax.set_title(col.replace("_Score",""))
        ax.set_xlabel("Score")
        ax.set_ylabel("Number of Students")
        ax.legend(fontsize=9)
    axes[5].set_visible(False)
    fig.suptitle("Score Distribution by Subject", fontsize=16, fontweight="bold", y=1.01)
    plt.tight_layout()
    if save_path:
        plt.savefig(save_path, dpi=150, bbox_inches="tight")
        print(f"Saved: {save_path}")
    plt.close()

def plot_grade_distribution(df: pd.DataFrame, save_path: str = None):
    set_style()
    counts = grade_distribution(df)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
    bars = ax1.bar(counts.index, counts.values,
                   color=[GRADE_COLORS.get(g, "#95a5a6") for g in counts.index],
                   edgecolor="white", linewidth=1)
    for bar, val in zip(bars, counts.values):
        ax1.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 2,
                 str(val), ha="center", fontsize=10, fontweight="bold")
    ax1.set_title("Grade Distribution (Count)")
    ax1.set_xlabel("Grade")
    ax1.set_ylabel("Number of Students")
    wedges, texts, autotexts = ax2.pie(
        counts.values, labels=counts.index, autopct="%1.1f%%",
        colors=[GRADE_COLORS.get(g, "#95a5a6") for g in counts.index],
        startangle=140, wedgeprops=dict(edgecolor="white", linewidth=1.5))
    for at in autotexts:
        at.set_fontsize(9)
    ax2.set_title("Grade Distribution (%)")
    fig.suptitle("Student Grade Distribution", fontsize=15, fontweight="bold")
    plt.tight_layout()
    if save_path:
        plt.savefig(save_path, dpi=150, bbox_inches="tight")
        print(f"Saved: {save_path}")
    plt.close()

def plot_attendance_vs_score(df: pd.DataFrame, save_path: str = None):
    set_style()
    fig, axes = plt.subplots(1, 2, figsize=(14, 6))
    ax = axes[0]
    color_map = {"Pass": PALETTE["success"], "Fail": PALETTE["danger"]}
    for pf, grp in df.groupby("Pass_Fail"):
        ax.scatter(grp["Attendance_Pct"], grp["Average_Score"],
                   alpha=0.5, s=30, color=color_map[pf], label=pf)
    m, b, r, p, _ = stats.linregress(df["Attendance_Pct"], df["Average_Score"])
    x_line = np.linspace(df["Attendance_Pct"].min(), df["Attendance_Pct"].max(), 100)
    ax.plot(x_line, m*x_line + b, color=PALETTE["primary"], linewidth=2,
            label=f"r = {r:.3f}, p < 0.001")
    ax.set_title("Attendance % vs Average Score")
    ax.set_xlabel("Attendance (%)")
    ax.set_ylabel("Average Score")
    ax.legend()
    bins = [55, 65, 75, 85, 95, 101]
    labels = ["55-65","65-75","75-85","85-95","95-100"]
    df2 = df.copy()
    df2["Att_Bin"] = pd.cut(df2["Attendance_Pct"], bins=bins, labels=labels, right=False)
    avg_by_bin = df2.groupby("Att_Bin", observed=True)["Average_Score"].mean()
    axes[1].bar(avg_by_bin.index, avg_by_bin.values,
                color=PALETTE["primary"], alpha=0.8, edgecolor="white")
    for i, (idx, val) in enumerate(avg_by_bin.items()):
        axes[1].text(i, val + 0.5, f"{val:.1f}", ha="center", fontsize=10)
    axes[1].set_title("Average Score by Attendance Range")
    axes[1].set_xlabel("Attendance Range (%)")
    axes[1].set_ylabel("Average Score")
    fig.suptitle("Attendance Impact on Academic Performance", fontsize=15, fontweight="bold")
    plt.tight_layout()
    if save_path:
        plt.savefig(save_path, dpi=150, bbox_inches="tight")
        print(f"Saved: {save_path}")
    plt.close()

def plot_subject_comparison(df: pd.DataFrame, save_path: str = None):
    set_style()
    score_cols = ["Math_Score","Science_Score","English_Score","Social_Score","Hindi_Score"]
    short = ["Math","Science","English","Social","Hindi"]
    fig, axes = plt.subplots(1, 2, figsize=(15, 6))
    means_m = df[df["Gender"]=="Male"][score_cols].mean()
    means_f = df[df["Gender"]=="Female"][score_cols].mean()
    x = np.arange(len(short))
    w = 0.35
    axes[0].bar(x - w/2, means_m.values, w, label="Male",
                color=PALETTE["primary"], alpha=0.85, edgecolor="white")
    axes[0].bar(x + w/2, means_f.values, w, label="Female",
                color=PALETTE["secondary"], alpha=0.85, edgecolor="white")
    axes[0].set_xticks(x)
    axes[0].set_xticklabels(short)
    axes[0].set_title("Subject Scores by Gender")
    axes[0].set_ylabel("Average Score")
    axes[0].legend()
    data_box = [df[c].values for c in score_cols]
    bp = axes[1].boxplot(data_box, labels=short, patch_artist=True,
                         medianprops=dict(color="white", linewidth=2))
    colors_box = [PALETTE["primary"], PALETTE["secondary"], PALETTE["accent"],
                  PALETTE["success"], PALETTE["danger"]]
    for patch, color in zip(bp["boxes"], colors_box):
        patch.set_facecolor(color)
        patch.set_alpha(0.7)
    axes[1].set_title("Score Distribution per Subject (Box Plot)")
    axes[1].set_ylabel("Score")
    fig.suptitle("Subject-wise Performance Analysis", fontsize=15, fontweight="bold")
    plt.tight_layout()
    if save_path:
        plt.savefig(save_path, dpi=150, bbox_inches="tight")
        print(f"Saved: {save_path}")
    plt.close()

def plot_correlation_heatmap(df: pd.DataFrame, save_path: str = None):
    set_style()
    num_cols = ["Attendance_Pct","Study_Hours_Per_Day",
                "Math_Score","Science_Score","English_Score",
                "Social_Score","Hindi_Score","Average_Score"]
    corr = df[num_cols].corr()
    fig, ax = plt.subplots(figsize=(11, 9))
    mask = np.triu(np.ones_like(corr, dtype=bool))
    sns.heatmap(corr, mask=mask, annot=True, fmt=".2f", cmap="RdYlGn",
                center=0, vmin=-1, vmax=1, ax=ax, linewidths=0.5,
                cbar_kws={"shrink": 0.8})
    ax.set_title("Correlation Heatmap – Student Performance Factors", fontsize=14, fontweight="bold")
    plt.tight_layout()
    if save_path:
        plt.savefig(save_path, dpi=150, bbox_inches="tight")
        print(f"Saved: {save_path}")
    plt.close()

def plot_grade_vs_class(df: pd.DataFrame, save_path: str = None):
    set_style()
    fig, axes = plt.subplots(1, 2, figsize=(15, 6))
    grade_order = ["Grade 9","Grade 10","Grade 11","Grade 12"]
    avg_by_grade = df.groupby("Grade")["Average_Score"].mean().reindex(grade_order)
    bars = axes[0].bar(avg_by_grade.index, avg_by_grade.values,
                       color=PALETTE["primary"], alpha=0.85, edgecolor="white")
    for bar, val in zip(bars, avg_by_grade.values):
        axes[0].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.3,
                     f"{val:.1f}", ha="center", fontsize=10)
    axes[0].set_title("Average Score by Grade")
    axes[0].set_xlabel("Grade")
    axes[0].set_ylabel("Average Score")
    ses_order = ["Low","Medium","High"]
    avg_by_ses = df.groupby("Socioeconomic_Status")["Average_Score"].mean().reindex(ses_order)
    colors_ses = [PALETTE["danger"], PALETTE["accent"], PALETTE["success"]]
    bars2 = axes[1].bar(avg_by_ses.index, avg_by_ses.values,
                        color=colors_ses, alpha=0.85, edgecolor="white")
    for bar, val in zip(bars2, avg_by_ses.values):
        axes[1].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.3,
                     f"{val:.1f}", ha="center", fontsize=10)
    axes[1].set_title("Average Score by Socioeconomic Status")
    axes[1].set_xlabel("Socioeconomic Status")
    axes[1].set_ylabel("Average Score")
    fig.suptitle("Performance by Grade Level & Socioeconomic Status", fontsize=15, fontweight="bold")
    plt.tight_layout()
    if save_path:
        plt.savefig(save_path, dpi=150, bbox_inches="tight")
        print(f"Saved: {save_path}")
    plt.close()

def plot_study_hours_impact(df: pd.DataFrame, save_path: str = None):
    set_style()
    fig, axes = plt.subplots(1, 2, figsize=(14, 6))
    axes[0].scatter(df["Study_Hours_Per_Day"], df["Average_Score"],
                    alpha=0.4, s=25, color=PALETTE["accent"])
    m, b, r, p, _ = stats.linregress(df["Study_Hours_Per_Day"], df["Average_Score"])
    x_line = np.linspace(df["Study_Hours_Per_Day"].min(), df["Study_Hours_Per_Day"].max(), 100)
    axes[0].plot(x_line, m*x_line + b, color=PALETTE["danger"], linewidth=2,
                 label=f"r = {r:.3f}")
    axes[0].set_title("Study Hours vs Average Score")
    axes[0].set_xlabel("Study Hours Per Day")
    axes[0].set_ylabel("Average Score")
    axes[0].legend()
    bins2 = [0, 2, 4, 6, 8.1]
    labels2 = ["<2 hrs","2-4 hrs","4-6 hrs","6+ hrs"]
    df2 = df.copy()
    df2["Study_Bin"] = pd.cut(df2["Study_Hours_Per_Day"], bins=bins2, labels=labels2, right=False)
    avg_by_study = df2.groupby("Study_Bin", observed=True)["Average_Score"].mean()
    axes[1].bar(avg_by_study.index, avg_by_study.values,
                color=PALETTE["secondary"], alpha=0.8, edgecolor="white")
    for i, (idx, val) in enumerate(avg_by_study.items()):
        axes[1].text(i, val + 0.3, f"{val:.1f}", ha="center", fontsize=10)
    axes[1].set_title("Average Score by Daily Study Hours")
    axes[1].set_xlabel("Study Hours Category")
    axes[1].set_ylabel("Average Score")
    fig.suptitle("Study Hours Impact on Academic Performance", fontsize=15, fontweight="bold")
    plt.tight_layout()
    if save_path:
        plt.savefig(save_path, dpi=150, bbox_inches="tight")
        print(f"Saved: {save_path}")
    plt.close()

def plot_parent_education_impact(df: pd.DataFrame, save_path: str = None):
    set_style()
    order = ["Primary","Secondary","Graduate","Post-Graduate"]
    avg = df.groupby("Parent_Education")["Average_Score"].mean().reindex(order)
    pass_rate = df.groupby("Parent_Education")["Pass_Fail"].apply(
        lambda x: (x == "Pass").mean() * 100).reindex(order)
    fig, axes = plt.subplots(1, 2, figsize=(14, 6))
    colors_pe = [PALETTE["danger"], PALETTE["accent"], PALETTE["primary"], PALETTE["success"]]
    bars = axes[0].bar(avg.index, avg.values, color=colors_pe, alpha=0.85, edgecolor="white")
    for bar, val in zip(bars, avg.values):
        axes[0].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.3,
                     f"{val:.1f}", ha="center", fontsize=10)
    axes[0].set_title("Average Score by Parent Education Level")
    axes[0].set_xlabel("Parent Education")
    axes[0].set_ylabel("Average Score")
    axes[0].tick_params(axis="x", rotation=15)
    bars2 = axes[1].bar(pass_rate.index, pass_rate.values, color=colors_pe, alpha=0.85, edgecolor="white")
    for bar, val in zip(bars2, pass_rate.values):
        axes[1].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.3,
                     f"{val:.1f}%", ha="center", fontsize=10)
    axes[1].set_title("Pass Rate by Parent Education Level")
    axes[1].set_xlabel("Parent Education")
    axes[1].set_ylabel("Pass Rate (%)")
    axes[1].tick_params(axis="x", rotation=15)
    axes[1].set_ylim(0, 110)
    fig.suptitle("Parental Education Impact on Student Performance", fontsize=15, fontweight="bold")
    plt.tight_layout()
    if save_path:
        plt.savefig(save_path, dpi=150, bbox_inches="tight")
        print(f"Saved: {save_path}")
    plt.close()
