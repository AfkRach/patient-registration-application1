from flask import Flask, render_template, request

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def register_patient():
    patient = None
    error = None
    form = None

    if request.method == "POST":
        form = {
            "name": request.form.get("name", "").strip(),
            "age": request.form.get("age", "").strip(),
            "gender": request.form.get("gender", "").strip(),
            "contact": request.form.get("contact", "").strip(),
            "health": request.form.get("health", "").strip(),
        }

        if not all(form.values()):
            error = "Please fill in all the fields."
        else:
            try:
                age = int(form["age"])
                if age < 0 or age > 120:
                    error = "Age must be between 0 and 120."
                elif len(form["contact"]) < 7:
                    error = "Please enter a valid contact number."
                else:
                    patient = {
                        **form,
                        "age": age,
                    }
            except ValueError:
                error = "Please enter a valid age."

    return render_template(
        "index.html",
        patient=patient,
        error=error,
        form=form,
    )


if __name__ == "__main__":
    app.run(debug=True)
