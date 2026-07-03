from flask import Flask, render_template, request
import pandas as pd
import os

app = Flask(__name__)

# -----------------------------
# Load Sales Data
# -----------------------------
def load_data():
    file_path = "dataset/sales.csv"

    if os.path.exists(file_path):
        return pd.read_csv(file_path)
    else:
        return pd.DataFrame()


# -----------------------------
# Home Page
# -----------------------------
@app.route("/")
def home():
    return render_template("index.html")


# -----------------------------
# Upload Page
# -----------------------------
@app.route("/upload", methods=["GET", "POST"])
def upload():

    if request.method == "POST":

        file = request.files.get("file")

        if file and file.filename.endswith(".csv"):

            save_path = os.path.join("dataset", file.filename)
            file.save(save_path)

            return "Dataset Uploaded Successfully!"

        return "Please upload a CSV file."

    return render_template("upload.html")


# -----------------------------
# Dashboard
# -----------------------------
@app.route("/dashboard")
def dashboard():

    df = load_data()

    if df.empty:
        return "No data available."

    total_revenue = float(df["total_amount"].sum())

    top_products = (
        df.groupby("product_name")["total_amount"]
        .sum()
        .sort_values(ascending=False)
        .head(5)
    )

    city_sales = (
        df.groupby("customer_city")["total_amount"]
        .sum()
        .sort_values(ascending=False)
        .head(5)
    )

    return render_template(
        "dashboard.html",
        total_revenue=total_revenue,
        top_products=top_products.to_dict(),
        city_sales=city_sales.to_dict(),
        product_labels=list(top_products.index),
        product_values=list(top_products.values),
        city_labels=list(city_sales.index),
        city_values=list(city_sales.values)
    )


# -----------------------------
# Forecast
# -----------------------------
@app.route("/forecast")
def forecast():
    return render_template("forecast.html")


# -----------------------------
# Run Flask
# -----------------------------
if __name__ == "__main__":
    app.run(debug=True)