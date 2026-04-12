from flask import Flask, render_template, request, flash, redirect, url_for

app = Flask(__name__)

@app.route('/', methods = ['GET', 'POST'])
def form():
    if request.form == 'POST':
        name = request.form.get("name")
        if not name:
            flash("Name cannot be empty")
            return redirect(url_for("form"))
        else:
            flash(f"Thanks {name} Your Feedback is Saved")
            return render_template('thankyou.html')
    return render_template('form.html')

@app.route('/thankyou')
def thanks():
    return render_template('thankyou.html')

if __name__ == '__main__':
    app.run(debug=True)