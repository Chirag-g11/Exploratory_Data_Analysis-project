"""Feature 1: Ask meaningful questions about the dataset BEFORE analysis."""


def generate_questions(df):
    num = df.select_dtypes(include="number").columns.tolist()
    cat = df.select_dtypes(include=["object", "category"]).columns.tolist()
    questions = [
        f"The dataset has {df.shape[0]} rows and {df.shape[1]} columns. Is this enough data for reliable conclusions?",
        "Which columns have missing values, and how should we handle them?",
        "Are there duplicate rows that could bias the results?",
    ]
    if len(num) >= 2:
        questions.append(f"Is '{num[0]}' related to '{num[1]}'? Is the relationship strong?")
    for c in num[:3]:
        questions.append(f"What is the distribution of '{c}'? Is it skewed or does it have outliers?")
    for c in cat[:3]:
        questions.append(f"Which category of '{c}' is most common, and does it dominate the data?")
    if cat and num:
        questions.append(f"Does the average '{num[0]}' differ across groups of '{cat[0]}'?")
    return questions
