from flask import Flask, request

app = Flask(__name__)

@app.route('/') #it is a decorator that tells Flask what URL should trigger our function.
def hello_world():
    return 'Hello, World!' #this is the response that will be sent to the client when they access the root URL.

@app.route('/submit', methods=['GET', 'POST']) #this route will handle POST requests to the /submit URL.
def submit():
    if request.method == 'POST':
        return 'You sent data'
    else:
        return 'only VIEW mode is allowed'