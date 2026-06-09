from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///applications.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)


class Application(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    company = db.Column(db.String(100), nullable=False)
    position = db.Column(db.String(100), nullable=False)
    status = db.Column(db.String(50), default="Applied")

    def __repr__(self):
        return f"<Application {self.company}>"


@app.route("/")
def home():
    applications = Application.query.all()
    return render_template("index.html", applications=applications)


@app.route("/add", methods=["GET", "POST"])
def add_application():

    if request.method == "POST":

        company = request.form["company"]
        position = request.form["position"]

        new_application = Application(
            company=company,
            position=position
        )

        db.session.add(new_application)
        db.session.commit()

        return redirect("/")

    return render_template("add_application.html")


if __name__ == "__main__":
    with app.app_context():
        db.create_all()

    app.run(debug=True)