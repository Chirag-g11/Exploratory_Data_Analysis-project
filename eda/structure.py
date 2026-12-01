"""Feature 2: Explore the data structure - variables and data types."""


def get_structure(df):
    rows = []
    for col in df.columns:
        rows.append({
            "column": col,
            "dtype": str(df[col].dtype),
            "non_null": int(df[col].notna().sum()),
            "missing": int(df[col].isna().sum()),
            "unique": int(df[col].nunique()),
            "example": str(df[col].dropna().iloc[0]) if df[col].notna().any() else "-",
        })
    return {
        "rows": df.shape[0],
        "cols": df.shape[1],
        "numeric": len(df.select_dtypes(include="number").columns),
        "categorical": len(df.select_dtypes(include=["object", "category"]).columns),
        "table": rows,
        "head": df.head(5).to_html(classes="tbl", index=False),
        "describe": df.describe().round(2).to_html(classes="tbl"),
    }
