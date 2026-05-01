from flask import Flask, render_template, request ,flash
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
from flask_mail import Mail,Message

app = Flask(__name__)
app.config['SECRET_KEY'] = 'mysecretkey123'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config["MAIL_SERVER"] = "smtp.gmail.com"    # server
app.config["MAIL_PORT"] = 465
app.config["MAIL_USE_SSL"] = True
app.config["MAIL_USERNAME"] = ""
app.config["MAIL_USERNAME"] = "tumelo.mabangula@gmail.com"
app.config["MAIL_PASSWORD"] = "ltvdtzizlhngcigo"
db = SQLAlchemy(app)


mail =Mail(app)

class Form(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    first_name = db.Column(db.String(100), nullable=False)
    last_name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), nullable=False)
    date = db.Column(db.Date, nullable=False)
    occupation = db.Column(db.String(100), nullable=False)

# home page decorator
@app.route('/', methods=["GET","POST"])
def index():
    if request.method == "POST":
        first_name = request.form["first_name"]
        last_name = request.form["last_name"]
        email = request.form["email"]
        date = request.form["date"] # "2024-1-1"
        date_obj = datetime.strptime(date, "%Y-%m-%d")
        occupation = request.form["occupation"]

        # Send data to the database
        form =  Form(first_name=first_name, last_name=last_name,email=email, date=date_obj, occupation=occupation)
        db.session.add(form)
        db.session.commit()

        message_body = f"Thank you for submission , {first_name}." \
                       f"Here are your details : \n{first_name} \n {last_name} \n {date}\n "\
                        f"Thank you!"
        message = Message("New form submission",
                          sender= app.config["MAIL_USERNAME"],
                          recipients=[email],
                          body=message_body)
        mail.send(message)

        flash(f"{first_name} , Your form was submitted!", "success")

    return render_template("index.html")

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        app.run(debug=True , port=5001)



