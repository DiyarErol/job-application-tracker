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


@app.route("/")
def home():

    applications = Application.query.all()

    total = len(applications)
    interviews = len([a for a in applications if a.status == "Interview"])
    accepted = len([a for a in applications if a.status == "Accepted"])
    rejected = len([a for a in applications if a.status == "Rejected"])

    return render_template(
        "index.html",
        applications=applications,
        total=total,
        interviews=interviews,
        accepted=accepted,
        rejected=rejected
    )


@app.route("/add", methods=["GET", "POST"])
def add_application():

    if request.method == "POST":

        application = Application(
            company=request.form["company"],
            position=request.form["position"]
        )

        db.session.add(application)
        db.session.commit()

        return redirect("/")

    return render_template("add_application.html")


@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit_application(id):

    application = Application.query.get_or_404(id)

    if request.method == "POST":

        application.company = request.form["company"]
        application.position = request.form["position"]
        application.status = request.form["status"]

        db.session.commit()

        return redirect("/")

    return render_template(
        "edit_application.html",
        application=application
    )


@app.route("/delete/<int:id>")
def delete_application(id):

    application = Application.query.get_or_404(id)

    db.session.delete(application)
    db.session.commit()

    return redirect("/")


if __name__ == "__main__":

    with app.app_context():
        db.create_all()

    app.run(debug=True)