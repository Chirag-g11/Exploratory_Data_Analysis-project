"""Feature 4: Test hypotheses and validate assumptions with statistics."""
from scipy import stats


def run_tests(df):
    results = []
    num = df.select_dtypes(include="number").columns.tolist()
    cat = df.select_dtypes(include=["object", "category"]).columns.tolist()

    # Test A: Is each numeric column normally distributed? (Shapiro-Wilk)
    for col in num[:5]:
        s = df[col].dropna()
        if len(s) >= 8:
            sample = s.sample(min(len(s), 500), random_state=1)
            _, p = stats.shapiro(sample)
            results.append({
                "test": "Normality (Shapiro-Wilk)",
                "hypothesis": f"H0: '{col}' is normally distributed",
                "p": round(p, 4),
                "verdict": "Looks normal" if p > 0.05 else "NOT normal (reject H0)",
            })

    # Test B: Is the correlation real? (Pearson)
    pairs = 0
    for i in range(len(num)):
        for j in range(i + 1, len(num)):
            if pairs >= 4:
                break
            tmp = df[[num[i], num[j]]].dropna()
            if len(tmp) > 3:
                r, p = stats.pearsonr(tmp[num[i]], tmp[num[j]])
                results.append({
                    "test": "Correlation (Pearson)",
                    "hypothesis": f"H0: no relationship between '{num[i]}' and '{num[j]}' (r={r:.2f})",
                    "p": round(p, 4),
                    "verdict": "Significant relationship" if p < 0.05 else "No significant relationship",
                })
                pairs += 1

    # Test C: Do group means differ? (t-test / ANOVA)
    for c in cat:
        if num and 2 <= df[c].nunique() <= 6:
            groups = [g[num[0]].dropna() for _, g in df.groupby(c) if g[num[0]].notna().sum() > 1]
            if len(groups) >= 2:
                if len(groups) == 2:
                    _, p = stats.ttest_ind(groups[0], groups[1], equal_var=False)
                    name = "t-test"
                else:
                    _, p = stats.f_oneway(*groups)
                    name = "ANOVA"
                results.append({
                    "test": f"Group difference ({name})",
                    "hypothesis": f"H0: mean '{num[0]}' is same across '{c}' groups",
                    "p": round(p, 4),
                    "verdict": "Groups differ significantly" if p < 0.05 else "No significant difference",
                })
            break
    return results
