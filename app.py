from flask import Flask, render_template, request, redirect, url_for
from flask_pymongo import PyMongo
from datetime import datetime

app = Flask(__name__)

# MongoDB connection
app.config["MONGO_URI"] = "mongodb+srv://vinjamurisrisanth02:Vsrisanth%402007@cluster0.qiefemq.mongodb.net/contactFormDB?retryWrites=true&w=majority&appName=Cluster0"
mongo = PyMongo(app)
contacts = mongo.db.contacts


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/submit", methods=["POST"])
def submit():
    first_name = request.form.get("firstName")
    last_name = request.form.get("lastName")
    email = request.form.get("email")
    mobile = request.form.get("mobile")
    message = request.form.get("message")

    # Save into MongoDB
    contacts.insert_one({
        "first_name": first_name,
        "last_name": last_name,
        "email": email,
        "mobile": mobile,
        "message": message,
        "created_at": datetime.now()
    })

    return "Form submitted successfully!"


if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)
