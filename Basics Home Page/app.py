from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('form.html')

@app.route('/submit', methods = ['POST'])
def login():
    username = request.form.get('username')
    password = request.form.get('password')
    
    valid = {
        "navneetsxngh" : "12345",
        "manish" : '5678',
        "ubaid" : "786"
    }

    if username in valid and password == valid[username]:
        return render_template('welcome.html', name = username)

    else:
        return "Invalid Credentials"

if __name__ == '__main__':
    app.run(debug=True)