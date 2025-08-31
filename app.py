from flask import Flask, request

app = Flask(__name__)

@app.route("/login", methods=["POST"])
def login():
    username = request.form.get("username")
    password = request.form.get("password")
    print(f"[+] Received login -> username: {username}, password: {password}")
    return f"<h1>Login received for {username}</h1>"

@app.route("/login.html")
def form():
    return """
    <form method="POST" action="/login">
        Username: <input type="text" name="username"><br><br>
        Password: <input type="password" name="password"><br><br>
        <input type="submit" value="Login">
    </form>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
