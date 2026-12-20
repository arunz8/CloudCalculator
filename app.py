
from flask import Flask, render_template, request
import math

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def calculator():

    result = None
    error = None
    num1 = ""
    num2 = ""
    operation = "add"

    if request.method == "POST":

        num1 = request.form.get("num1", "")
        num2 = request.form.get("num2", "")
        operation = request.form.get("operation", "add")

        try:
            a = float(num1)
            b = float(num2)

            if not math.isfinite(a) or not math.isfinite(b):
                raise ValueError("Enter finite numbers.")

            if operation == "add":
                result = a + b

            elif operation == "subtract":
                result = a - b

            elif operation == "multiply":
                result = a * b

            elif operation == "divide":
                if b == 0:
                    error = "Division by zero is not allowed."
                else:
                    result = a / b

            elif operation == "modulus":
                if b == 0:
                    error = "Modulus by zero is not allowed."
                else:
                    result = a % b

            elif operation == "power":
                result = a ** b

            else:
                error = "Invalid operation."

            if result is not None:
                if isinstance(result, complex):
                    raise ValueError("Complex results are not supported.")

                if not math.isfinite(result):
                    raise ValueError("Result is too large.")

                result = round(result, 6)

                if result.is_integer():
                    result = int(result)

        except ValueError as e:
            error = str(e) or "Enter valid numbers."
            result = None

        except (OverflowError, ZeroDivisionError):
            error = "Calculation is outside the supported range."
            result = None

    return render_template(
        "index.html",
        result=result,
        error=error,
        num1=num1,
        num2=num2,
        operation=operation
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
