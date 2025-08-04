from flask import Flask, render_template, request, redirect, url_for, session
import hashlib
import sqlite3
from datetime import timedelta
import os
app = Flask (
    (__name__),
    template_folder=os.path.join(os.path.dirname(__file__), 'templates'),
    static_folder=os.path.join(os.path.dirname(__file__), 'static')
)
app.secret_key = 'adade'
app.permanent_session_lifetime = timedelta(days=30)

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

@app.route('/', methods=['GET', 'POST'])
def login():
    error = None
    if request.method == 'POST':
        username = request.form['username']
        password = hash_password(request.form['password'])

        #cek ke database
        c = sqlite3.connect('database.db') 
        c = c.cursor()
        c.execute("SELECT id, role FROM users WHERE username=? AND password=?", (username, password))
        result = c.fetchone()
        c.close()

        if result:
            session['user_id'] = result[0]
            session['role'] = result[1]
        
            if 'remember' in request.form:
                session.permanent = True
            else:
                session.permanent = False

            return redirect(url_for('dashboard')) 
        else:
            error = "Username atau password salah"

    return render_template('login.html', error=error)
    
@app.route('/dashboard')
def dashboard():
    if 'user_id' in session:
        role = session.get('role')
        return render_template('dashboard.html', role=role)
    return redirect(url_for('login'))
    
@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))
if __name__ == '__main__':
    app.run(debug=True)