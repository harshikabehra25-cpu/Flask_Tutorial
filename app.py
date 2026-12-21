from flask import Flask, render_template,request,redirect,url_for,flash,session

app = Flask(__name__)

app.secret_key = "123456789"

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
    return render_template("index.html")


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


