from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)
tasks = []

@app.route("/")
def index():
    return render_template("todo.html", tasks=tasks)

@app.route("/add", methods=["POST"])
def add():
    task = request.form["task"]
    if task:
        tasks.append({"task": task, "done": False})
    return redirect(url_for("index"))

@app.route("/complete/<int:task_id>")
def complete(task_id):
    tasks[task_id]["done"] = not tasks[task_id]["done"]
    return redirect(url_for("index"))

@app.route("/delete/<int:task_id>")
def delete(task_id):
    tasks.pop(task_id)
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True)
