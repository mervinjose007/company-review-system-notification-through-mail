from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy
from flask_mail import Mail, Message

app=Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///review.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 465
app.config['MAIL_USE_SSL'] = True
app.config['MAIL_USERNAME'] = 'jmervinjos@gmail.com'
app.config['MAIL_PASSWORD'] = 'mxke xqmv uzsd qzwz'

mail = Mail(app)
db = SQLAlchemy(app)

class Review(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    customer = db.Column(db.String(150))
    dealer = db.Column(db.String(150))
    rating = db.Column(db.Integer)
    comment = db.Column(db.Text)
with app.app_context():
    db.create_all()





@app.route('/')
def index():
    return render_template('index.html')
@app.route('/submit',methods=['POST'])
def submit():
    customer=request.form['customer']
    dealer=request.form['dealer']
    rating=request.form['rating']
    comment=request.form['comment']
    review = Review(customer=customer, dealer=dealer, rating=rating, comment=comment)
    db.session.add(review)
    db.session.commit()    


    msg = Message(
    subject="New Customer Review",
    sender=app.config['MAIL_USERNAME'],
    recipients=[app.config['MAIL_USERNAME']]
    )

    msg.body = f"""
    A new review has been submitted.

    Customer: {customer}
    Dealer: {dealer}
    Rating: {rating}/10
    Comments:{comment}"""
    mail.send(msg)
    return render_template("final.html")




if __name__ == "__main__":
    app.run(debug=True)