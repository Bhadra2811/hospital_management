from flask import Flask, render_template, request
import mysql.connector

app = Flask(__name__)

db = mysql.connector.connect(
    host="localhost",
    user="hospital_user",
    password="hospital123",
    database="hospital_app"
)

cursor = db.cursor()

@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":

        name = request.form["name"]
        age = request.form["age"]
        gender = request.form["gender"]
        phone = request.form["phone"]
        symptoms = request.form["symptoms"]

        sql = """
        INSERT INTO patients
        (name, age, gender, phone, symptoms)
        VALUES (%s, %s, %s, %s, %s)
        """

        values = (name, age, gender, phone, symptoms)

        cursor.execute(sql, values)

        db.commit()

        return "Patient data saved successfully!"

    return render_template("form.html")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)