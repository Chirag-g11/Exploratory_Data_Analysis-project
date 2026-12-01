"""Feature 5: Detect potential data issues or problems."""
import pandas as pd


def detect_issues(df):
    issues = []

    for col in df.columns:
        miss = int(df[col].isna().sum())
        if miss > 0:
            pct = round(miss / len(df) * 100, 1)
            sev = "High" if pct > 30 else "Medium" if pct > 5 else "Low"
            issues.append({"type": "Missing values", "column": col,
                           "detail": f"{miss} missing ({pct}%)", "severity": sev,
                           "fix": "Fill with mean/median/mode, or drop the column if mostly empty"})

    dups = int(df.duplicated().sum())
    if dups:
        issues.append({"type": "Duplicate rows", "column": "-", "detail": f"{dups} duplicate rows",
                       "severity": "Medium", "fix": "Use df.drop_duplicates()"})

    for col in df.columns:
        if df[col].nunique(dropna=True) <= 1:
            issues.append({"type": "Constant column", "column": col,
                           "detail": "Only one unique value", "severity": "Low",
                           "fix": "Drop it, it adds no information"})

    for col in df.select_dtypes(include="object").columns:
        s = df[col].dropna().astype(str)
        if len(s) == 0:
            continue
        converted = pd.to_numeric(s, errors="coerce")
        if converted.notna().mean() > 0.8:
            issues.append({"type": "Wrong data type", "column": col,
                           "detail": "Stored as text but looks numeric", "severity": "Medium",
                           "fix": "Use pd.to_numeric(df[col], errors='coerce')"})
            continue
        if df[col].nunique() > 0.9 * len(df) and len(df) > 20:
            issues.append({"type": "High cardinality", "column": col,
                           "detail": "Almost every value is unique (maybe an ID)", "severity": "Low",
                           "fix": "Exclude it from modelling"})
        if (s != s.str.strip()).any() or s.str.lower().nunique() < s.nunique():
            issues.append({"type": "Inconsistent text", "column": col,
                           "detail": "Extra spaces or mixed upper/lower case", "severity": "Low",
                           "fix": "Use .str.strip().str.lower()"})

    for col in df.select_dtypes(include="number").columns:
        sk = df[col].skew()
        if pd.notna(sk) and abs(sk) > 1:
            issues.append({"type": "Skewed data", "column": col,
                           "detail": f"Skewness = {sk:.2f}", "severity": "Low",
                           "fix": "Try a log transform"})
    return issues
