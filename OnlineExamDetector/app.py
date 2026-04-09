from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/submit', methods=['POST'])
def submit():
    name = request.form.get("name")
    regno = request.form.get("regno")
    student_class = request.form.get("class")
    section = request.form.get("section")

    answers = {
        "q1": request.form.get("q1"),
        "q2": request.form.get("q2"),
        "q3": request.form.get("q3"),
        "q4": request.form.get("q4"),
        "q5": request.form.get("q5"),
        "q6": request.form.get("q6"),
        "q7": request.form.get("q7"),
        "q8": request.form.get("q8"),
        "q9": request.form.get("q9"),
        "q10": request.form.get("q10")
    }

    with open("answers.txt", "a") as f:
        f.write(f"Name: {name}\n")
        f.write(f"Reg No: {regno}\n")
        f.write(f"Class: {student_class}\n")
        f.write(f"Section: {section}\n\n")

        for key, value in answers.items():
            f.write(f"{key}: {value}\n")

        f.write("\n----------------------\n")

    return "✅ Exam Submitted Successfully!"

if __name__ == '__main__':
    app.run(debug=True)