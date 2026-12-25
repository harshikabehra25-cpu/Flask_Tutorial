from flask import Flask, render_template,request,redirect,url_for,flash,session
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

app.config["SECRET_KEY"] = os.getenv("SECRET_KEY","Default value")


UPLOAD_FOLDER = 'uplods'
os.makedirs(UPLOAD_FOLDER,exist_ok=True)

@app.route("/upload",methods=["GET","POST"])
def upload():
    if request.method == "POST":
        file = request.files.get("file")
        if not file:
            return "please select a file"
        if not file:
            return "Please select a file"

        if file.filename == "":
            return "Please select a file"
        file.save(
            os.path.join(UPLOAD_FOLDER,file.filename)
        )
        return "file uploaded successfully !"
    return render_template("upload.html")

@app.route("/login")
def login():
    session["username"] = "Mohit"
    return "Login Succesful !"

@app.route("/deshboard")
def deshboard():
    username = session.get("username")
    if not username:
        return "Please Login First !"
    return f" Welcome, {username}"

@app.route("/logout")
def logout():
    session.pop("username",None)
    return "Logged Out"


@app.route("/")
def home():
    app_name = os.getenv("APP_NAME")
    return f"Welcome to {app_name}"


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/contact",methods=["GET","POST"])
def contact():
    if request.method == 'POST':
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        age = request.form.get("age", "").strip()


        if not name:
            flash("Name is Required!","danger")
            return redirect(url_for("contact"))
            # return "Name is Required"
        if not email:
            flash("Email is Required!","danger")
            return redirect(url_for("contact"))
        if not age:
            flash("Age is Required!","danger")
            return redirect(url_for("contact"))
        if not age.isdigit():
            return "age must be a number"
        age = int(age)
        flash("Registration Succesful!","success")
    return render_template("contact.html")

@app.route("/success")
def success():
    return "Registeration Successful;"

@app.route("/search")
def search():
    query = request.args.get("query")
    return f" you searched for :{query}"

if __name__ == "__main__":
    app.run(debug=False)


