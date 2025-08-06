from flask import Flask, render_template, request, session, redirect, url_for

app = Flask(__name__)
app.secret_key = "replace-with-a-secure-random-secret"  # replace in production

def compute_bmi(height_cm: float, weight_kg: float):
    if height_cm <= 0 or weight_kg <= 0:
        raise ValueError("Height and weight must be positive numbers.")
    h_m = height_cm / 100
    bmi = weight_kg / (h_m * h_m)
    return bmi

def category_from_bmi(bmi: float):
    if bmi < 18.5:
        return "Underweight"
    elif 18.5 <= bmi < 25:
        return "Healthy"
    elif 25 <= bmi < 30:
        return "Overweight"
    else:
        return "Obese"

@app.route("/", methods=["GET", "POST"])
def index():
    bmi = None
    category = None
    error = None
    height = ""
    weight = ""
    if "history" not in session:
        session["history"] = []

    if request.method == "POST":
        if request.form.get("action") == "clear":
            session.pop("history", None)
            return redirect(url_for("index"))

        height = request.form.get("height", "").strip()
        weight = request.form.get("weight", "").strip()
        try:
            h_val = float(height)
            w_val = float(weight)
            bmi = compute_bmi(h_val, w_val)
            category = category_from_bmi(bmi)
            entry = {
                "height": height,
                "weight": weight,
                "bmi": f"{bmi:.2f}",
                "category": category,
            }
            history = session.get("history", [])
            history.insert(0, entry)
            session["history"] = history[:10]
        except ValueError as ve:
            error = str(ve)
        except Exception:
            error = "Unexpected error. Please check inputs."

    return render_template(
        "index.html",
        bmi=bmi,
        category=category,
        error=error,
        height=height,
        weight=weight,
        history=session.get("history", []),
    )

if __name__ == "__main__":
    app.run(debug=True)
