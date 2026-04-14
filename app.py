from flask import Flask, request, render_template, redirect, session
import sqlite3
import pickle

app = Flask(__name__)
app.secret_key = "secret123"

try:
    model = pickle.load(open("model.pkl", "rb"))
except FileNotFoundError:
    model = None
    print("Warning: model.pkl not found. Some features may not work.")

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/admin_login', methods=['GET','POST'])
def admin_login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        conn = sqlite3.connect('database.db')
        cur = conn.cursor()
        cur.execute("SELECT * FROM admin WHERE username=? AND password=?", (username, password))
        user = cur.fetchone()

        if user:
            session['admin'] = username
            return redirect('/dashboard')

    return render_template('admin_login.html')

@app.route('/dashboard')
def dashboard():
    if 'admin' not in session:
        return redirect('/admin_login')
    return render_template('dashboard.html')

if __name__ == '__main__':
    app.run(debug=True)
