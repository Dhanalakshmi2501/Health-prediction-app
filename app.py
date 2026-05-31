CREATE app.py


from flask import Flask, render_template, request, redirect
import sqlite3
app = Flask(name)
def get_db():
conn = sqlite3.connect("patients.db")
conn.row_factory = sqlite3.Row
return conn
def predict_health(glucose, haemoglobin, cholesterol):
if glucose > 140:
return "High Diabetes Risk"
elif cholesterol > 200:
return "High Cholesterol Risk"
elif haemoglobin < 12:
return "Possible Anemia Risk"
else:
return "Healthy"
@app.route("/")
def index():
conn = get_db()
patients = conn.execute("SELECT * FROM patients").fetchall()
conn.close()
return str(patients)
if name == "main":
app.run(debug=True)

