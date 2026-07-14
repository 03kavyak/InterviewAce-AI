from flask import Flask, render_template, request, redirect, session
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash
from werkzeug.security import check_password_hash

app = Flask(__name__)
app.secret_key = "interviewace_secret_key"

# SQLite Configuration
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///interviewace.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

# Initialize Database
db = SQLAlchemy(app)


# User Table
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    full_name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False)


# Create Database
with app.app_context():
    db.create_all()
    print("✅ Database Created Successfully!")


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form.get("email")
        password = request.form.get("password")

        user = User.query.filter_by(email=email).first()

        if user:

            if check_password_hash(user.password, password):
                session["user_id"] = user.id
                session["user_name"] = user.full_name

                return redirect("/dashboard")

            else:
                print("Incorrect Password")

        else:
            print("User Not Found")

    return render_template("login.html")

@app.route("/dashboard")
def dashboard():

    if "user_id" not in session:
        return redirect("/login")

    return render_template(
    "dashboard.html",
    user_name=session["user_name"]
)

@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        full_name = request.form.get("full_name")
        email = request.form.get("email")
        password = request.form.get("password")

        hashed_password = generate_password_hash(password)

        user = User(
            full_name=full_name,
            email=email,
            password=hashed_password
        )

        db.session.add(user)

        db.session.commit()

        return redirect("/")

    return render_template("register.html")


if __name__ == "__main__":
    app.run(debug=True)