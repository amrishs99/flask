
from flask import Flask, render_template, request, redirect, url_for
from pymongo import MongoClient
from dotenv import load_dotenv
from bson import ObjectId
import os


load_dotenv()
app = Flask(__name__,template_folder="../frontend",static_folder="../static")
client=MongoClient(os.getenv("MONGO_URI"))
DB_NAME = os.getenv("DB_NAME", "ContactHub")
db = client["contact_db"]
contact_coll = db["contact"]

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/contact")
def contact():
    return render_template("contact.html")

@app.route("/save", methods=["POST"])
def save():
    name = request.form["name"]
    email = request.form["email"]
    mobile = request.form["mobile"]

    data = {
        "name": name,
        "email": email,
        "mobile": mobile
    }
    contact_coll.insert_one(data)
    print("Contact Inserted Successfully!")
    return redirect(url_for("view"))

@app.route("/view")
def view():
    all_contacts = list(contact_coll.find())
    return render_template("view.html",contacts=all_contacts)

@app.route("/edit/<id>")
def edit(id):
    data=contact_coll.find_one({"_id":ObjectId(id)})
    return render_template("edit.html",data=data)

@app.route("/edit/<id>",methods=["post"])
def update(id):
    name=request.form["name"]
    gmail=request.form["email"]
    mobile=request.form["mobile"]
    contact_coll.update_one(
        {"_id": ObjectId(id)},
        {"$set":{
            "name":name,
            "email":gmail,
            "mobile":mobile
        }}
    )
    return redirect(url_for("view"))

@app.route("/delete/<id>", methods=["POST"])
def delete(id):
    contact_coll.delete_one({"_id": ObjectId(id)})
    return redirect(url_for("view"))

if __name__ == "__main__":
    client.admin.command("ping")
    print("api is running successfully")
    app.run(host="127.0.0.1",port=5000,debug=True)
