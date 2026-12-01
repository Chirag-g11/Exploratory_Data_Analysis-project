"""Feature 3: Identify trends, patterns and anomalies."""
import pandas as pd
import matplotlib.pyplot as plt
from .charts import fig_to_base64


def distribution_charts(df, limit=4):
    charts = []
    for col in df.select_dtypes(include="number").columns[:limit]:
        fig, ax = plt.subplots(figsize=(4.5, 3))
        ax.hist(df[col].dropna(), bins=20, color="#4f46e5", edgecolor="white")
        ax.set_title(f"Distribution of {col}")
        charts.append({"title": col, "img": fig_to_base64(fig)})
    return charts


def category_charts(df, limit=3):
    charts = []
    for col in df.select_dtypes(include=["object", "category"]).columns:
        if df[col].nunique() <= 15 and len(charts) < limit:
            fig, ax = plt.subplots(figsize=(4.5, 3))
            df[col].value_counts().plot(kind="bar", ax=ax, color="#0ea5e9")
            ax.set_title(f"Count of {col}")
            plt.setp(ax.get_xticklabels(), rotation=30, ha="right")
            charts.append({"title": col, "img": fig_to_base64(fig)})
    return charts


def correlation_chart(df):
    corr = df.select_dtypes(include="number").corr()
    if corr.shape[0] < 2:
        return None
    fig, ax = plt.subplots(figsize=(5.5, 4.5))
    im = ax.imshow(corr, cmap="coolwarm", vmin=-1, vmax=1)
    ax.set_xticks(range(len(corr)))
    ax.set_yticks(range(len(corr)))
    ax.set_xticklabels(corr.columns, rotation=45, ha="right")
    ax.set_yticklabels(corr.columns)
    for i in range(len(corr)):
        for j in range(len(corr)):
            ax.text(j, i, f"{corr.iloc[i, j]:.2f}", ha="center", va="center", fontsize=8)
    fig.colorbar(im)
    ax.set_title("Correlation Heatmap")
    return fig_to_base64(fig)


def find_outliers(df):
    """IQR rule: value outside Q1-1.5*IQR .. Q3+1.5*IQR is an anomaly."""
    result = []
    for col in df.select_dtypes(include="number").columns:
        s = df[col].dropna()
        q1, q3 = s.quantile(0.25), s.quantile(0.75)
        iqr = q3 - q1
        low, high = q1 - 1.5 * iqr, q3 + 1.5 * iqr
        count = int(((s < low) | (s > high)).sum())
        if count > 0:
            result.append({"column": col, "count": count,
                           "low": round(low, 2), "high": round(high, 2)})
    return result


def boxplot_chart(df, limit=4):
    cols = df.select_dtypes(include="number").columns[:limit]
    if len(cols) == 0:
        return None
    fig, axes = plt.subplots(1, len(cols), figsize=(3 * len(cols), 3))
    if len(cols) == 1:
        axes = [axes]
    for ax, col in zip(axes, cols):
        ax.boxplot(df[col].dropna())
        ax.set_title(col, fontsize=9)
    return fig_to_base64(fig)


def time_trend_chart(df):
    """If a date-like column exists, plot first numeric column over time."""
    nums = df.select_dtypes(include="number").columns
    if len(nums) == 0:
        return None
    for col in df.columns:
        if df[col].dtype == object and ("date" in col.lower() or "time" in col.lower()):
            d = pd.to_datetime(df[col], errors="coerce")
            if d.notna().sum() > 5:
                tmp = pd.DataFrame({"d": d, "v": df[nums[0]]}).dropna().sort_values("d")
                fig, ax = plt.subplots(figsize=(6, 3))
                ax.plot(tmp["d"], tmp["v"], color="#16a34a")
                ax.set_title(f"{nums[0]} over {col}")
                return fig_to_base64(fig)
    return None
