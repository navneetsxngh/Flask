from flask import Flask, render_template, request, redirect, url_for, session, Response

app = Flask(__name__)
app.secret_key = "supersecret"

## Home Page (Login Page)
@app.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get("username")
        password = request.form.get("password")

        if username == "admin" and password == "123":
            session['user'] = username
            return redirect(url_for("welcome"))
        else:
            return Response("Invalid Credentials. Try Again", mimetype="text/plain")

    return render_template('index.html')


## Welcome Page
@app.route('/welcome')
def welcome():
    if "user" in session:
        return f"""
        <h2>Welcome, {session['user']}!</h2>
        <a href="{url_for('logout')}">Logout</a>
        """
    return redirect(url_for("login"))


## Logout
@app.route('/logout')
def logout():
    session.pop("user", None)
    return redirect(url_for("login"))


if __name__ == '__main__':
    app.run(debug=True)