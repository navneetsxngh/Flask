from flask import Flask, render_template, request, redirect, session
from db import Database
import api

app = Flask(__name__)
dbo = Database()

@app.route('/')
def index():
    return render_template("login.html")

@app.route('/register')
def register():
    return render_template("register.html")

@app.route('/perform_registration', methods = ['POST'])
def perform_registration():
    name = request.form.get('user_name')
    email = request.form.get('user_email')
    password = request.form.get('user_password')
    response = dbo.insert(name, email, password)
    if response:
        return render_template("login.html", message="Registration Successful")
    else:
        return render_template("register.html", message = "Email Already Exist")
    
@app.route('/perform_login', methods = ['POST'])
def perform_login():
    email = request.form.get('user_email')
    password = request.form.get('user_password')
    response = dbo.search(email, password)

    if response:
        session['logged_in'] = 1
        return redirect('/profile')
    else:
        return render_template("login.html", message = "Incorrect email/password")
    return "Login Successful"

@app.route('/profile')
def profile():
    if session:
        return render_template('profile.html')
    else:
        redirect('/')

@app.route('/ner')
def ner():
    if session:
        return render_template("ner.html")
    else:
        redirect('/')

@app.route('/perform_ner', methods = ['POST'])
def perform_ner():
    if session:
        text = request.form.get('ner_text')
        response = api.ner(text)
        print(response)
        return render_template('ner.html', result = response)
    else:
        redirect('/')


if __name__ == "__main__":
    app.run(debug=True)