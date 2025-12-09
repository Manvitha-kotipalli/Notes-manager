from flask import Flask, session, request, redirect, url_for
app = Flask(__name__)
app.secret_key = 'Flask app'


@app.route('/')
def home(): 
    if 'username' in session: 
        return "User dashboard"
    
    return redirect(url_for('login'))

users = {
    'Nikhitha' :'nikhitha'
}
@app.route('/login', methods = ['POST', 'GET'])
def login():
    if request.method == 'POST':
        username = request.form.get('uname')
        userpassword = request.form.get('upassword')
        if username in users:
            if userpassword == users[username]:
                session['username'] = username
                #session.permanent = True
                return "Successfully logged in"
            else:
                return "Wrong Password"    
    return '''
            <form method = 'POST' action = '/login'>
            <label for = 'name' >Name</label>
            <input type = 'text' id = 'name' name = 'uname'>
            <br>
            <label for = 'password' >Password</label>
            <input type = 'text' id = 'password' name = 'upassword'>
            <br>
            <br>
            <input type = 'submit' value = 'Login'>
            </form>
           '''
@app.route('/cart')
def cart():
    if 'username' in session:
        return f"{session['username']} cart"
    else:
        return redirect(url_for('login'))

@app.route('/logout') 
def logout():
    
    if 'username' in session:
        session.pop('username')
        return 'Logged out successfully'
    return redirect(url_for('login'))
       
app.run(debug = True, port = 5010)