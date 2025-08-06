from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)
expenses = []

@app.route("/")
def home():
    total = sum(exp['amount'] for exp in expenses)
    return render_template("expense.html", expenses=expenses, total=total)

@app.route("/add", methods=["POST"])
def add_expense():
    name = request.form["name"]
    amount = float(request.form["amount"])
    expenses.append({"name": name, "amount": amount})
    return redirect(url_for("home"))

@app.route("/delete/<int:index>")
def delete_expense(index):
    expenses.pop(index)
    return redirect(url_for("home"))

if __name__ == "__main__":
    app.run(debug=True)
