from flask import Flask, render_template, request, session, redirect, url_for

app = Flask(__name__)
app.secret_key = "replace-with-a-secure-random-value"  # needed for session

def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        return "Error: Division by zero"
    return x / y

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    error = None
    num1 = ""
    num2 = ""
    op = ""
    if "history" not in session:
        session["history"] = []

    if request.method == "POST":
        if request.form.get("action") == "clear":
            session.pop("history", None)
            return redirect(url_for("index"))

        num1 = request.form.get("num1", "").strip()
        num2 = request.form.get("num2", "").strip()
        op = request.form.get("operation", "")
        try:
            x = float(num1)
            y = float(num2)
            if op == "add":
                result = add(x, y)
                symbol = "+"
            elif op == "subtract":
                result = subtract(x, y)
                symbol = "-"
            elif op == "multiply":
                result = multiply(x, y)
                symbol = "×"
            elif op == "divide":
                result = divide(x, y)
                symbol = "÷"
            else:
                error = "Unknown operation."
                symbol = "?"
        except ValueError:
            error = "Please enter valid numbers."
            symbol = "?"

        if result is not None or error:
            entry = {
                "num1": num1,
                "num2": num2,
                "op": op,
                "symbol": symbol,
                "result": result if error is None else error
            }
            history = session.get("history", [])
            history.insert(0, entry)  # newest first
            session["history"] = history[:10]  # keep last 10

    return render_template(
        "index.html",
        result=result,
        error=error,
        num1=num1,
        num2=num2,
        op=op,
        history=session.get("history", []),
    )

if __name__ == "__main__":
    app.run(debug=True)
