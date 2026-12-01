import os
import pandas as pd
from flask import Flask, render_template, request, redirect, url_for, flash
from werkzeug.utils import secure_filename

from eda.questions import generate_questions
from eda.structure import get_structure
from eda.trends import (distribution_charts, category_charts, correlation_chart,
                        find_outliers, boxplot_chart, time_trend_chart)
from eda.hypothesis import run_tests
from eda.issues import detect_issues

app = Flask(__name__)
app.secret_key = "change-me"
UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/upload", methods=["POST"])
def upload():
    file = request.files.get("file")
    if not file or not file.filename.lower().endswith(".csv"):
        flash("Please upload a .csv file")
        return redirect(url_for("index"))
    name = secure_filename(file.filename)
    file.save(os.path.join(UPLOAD_FOLDER, name))
    return redirect(url_for("report", source="uploads", filename=name))


@app.route("/report/<source>/<filename>")
def report(source, filename):
    if source not in ("uploads", "data"):
        return redirect(url_for("index"))
    path = os.path.join(source, secure_filename(filename))
    try:
        df = pd.read_csv(path)
    except Exception as e:
        flash(f"Could not read file: {e}")
        return redirect(url_for("index"))

    return render_template(
        "report.html",
        filename=filename,
        questions=generate_questions(df),
        structure=get_structure(df),
        dist_charts=distribution_charts(df),
        cat_charts=category_charts(df),
        corr_chart=correlation_chart(df),
        box_chart=boxplot_chart(df),
        time_chart=time_trend_chart(df),
        outliers=find_outliers(df),
        tests=run_tests(df),
        issues=detect_issues(df),
    )


if __name__ == "__main__":
    app.run(debug=True)
