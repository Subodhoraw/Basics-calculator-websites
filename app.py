from flask import Flask, render_template, request

app = Flask(__name__)

# ---------- Calculation Functions ----------
def add(a, b): return a + b
def subtract(a, b): return a - b
def multiply(a, b): return a * b
def divide(a, b):
    if b == 0:
        return "Error: division by zero"
    return a / b

# ---------- Main Route ----------
@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    history = []

    if request.method == "POST":
        try:
            num1 = float(request.form["num1"])
            num2 = float(request.form["num2"])
            operation = request.form["operation"]

            if operation == "add":
                result = add(num1, num2)
                op_symbol = "+"
            elif operation == "subtract":
                result = subtract(num1, num2)
                op_symbol = "-"
            elif operation == "multiply":
                result = multiply(num1, num2)
                op_symbol = "*"
            elif operation == "divide":
                result = divide(num1, num2)
                op_symbol = "/"

            entry = f"{num1} {op_symbol} {num2} = {result}"
            history.append(entry)

        except ValueError:
            result = "Invalid Input"

    return render_template("index.html", result=result, history=history)

if __name__ == "__main__":
    app.run(debug=True)
