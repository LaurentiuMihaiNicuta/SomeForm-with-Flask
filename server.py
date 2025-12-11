from flask import Flask,render_template
from flask_bootstrap import Bootstrap5
from flask_wtf import FlaskForm
from wtforms import StringField,SubmitField
from wtforms.validators import DataRequired,Length,Email
from email_manager import EmailManager

class ContactForm(FlaskForm):
    name = StringField('Your Name',validators=[DataRequired()])
    email = StringField('Your Email',validators=[DataRequired(),Email()])
    phone_number = StringField("Your Phone",validators=[DataRequired(),Length(min=10,max=10)])
    message = StringField("Your SHORT message",validators=[DataRequired()])
    submit = SubmitField('Send')

app = Flask(__name__)
app.secret_key = 'testing'
bootstrap = Bootstrap5(app)
e_manager = EmailManager()

@app.route('/')
def index():
    return render_template("index.html")


@app.route('/contact',methods=["GET","POST"])
def contact():
    contact_form = ContactForm()
    if contact_form.validate_on_submit():
        e_manager.send_message(
            contact_form.name.data,
            contact_form.email.data,
            contact_form.phone_number.data,
            contact_form.message.data
        )
        return render_template("success.html")
    return render_template("contact.html",form=contact_form)

if __name__ == "__main__":
    app.run(debug=True)
