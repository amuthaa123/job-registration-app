from flask import Flask, request
import os

app = Flask(__name__)

@app.route('/')
def home():
    return '''
        <h2>User Registration</h2>
        <form method="POST" action="/register">
            Username: <input type="text" name="username"><br><br>
            Email: <input type="email" name="email"><br><br>
            Password: <input type="password" name="password"><br><br>
            <input type="submit" value="Register">
        </form>
    '''

@app.route('/register', methods=['POST'])
def register():
    username = request.form['username']
    return f"<h3>Registration Successful! Welcome {username}</h3>"

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)