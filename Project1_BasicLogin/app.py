from flask import Flask, request, redirect, url_for, session, Response

app = Flask(__name__)
app.secret_key="super" #secret key is used to sign the session cookie, which is a cookie that Flask uses to store information about the user's session. This is important for security reasons, as it prevents attackers from tampering with the session data.



#login page
@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")
        
        if username == "admin" and password == "password":
            session["user"] = username
            return redirect(url_for("welcome"))
        else:
            return Response("Invalid credentials", status=401, mimetype="text/plain")
        
    return '''
        <h2>Login</h2>
        <form method="POST">
        Username: <input type = "text" name="username"><br>
        Password: <input type = "password" name="password"><br>
        <input type="submit" value="Login">
        </form>
    '''
    
    
#Welcome page
@app.route("/welcome")
def welcome():
    if "user" in session:
        return f'''
        <h2>Welcome, {session["user"]}!</h2>
        <a href={url_for("logout")}>Logout</a>'''
        
    return redirect(url_for("login"))   


#logout page
@app.route("/logout")
def logout():
    session.pop("user", None) #this line removes the "user" key from the session dictionary, effectively logging the user out. The second argument None is used to avoid raising a KeyError if the "user" key does not exist in the session.
    return redirect(url_for("login"))   