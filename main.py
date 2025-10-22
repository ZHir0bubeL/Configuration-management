from flask import Flask

app = Flask(__name__)
@app.route("/")

def hello_world():
    with open("index.html") as file:
        return file.read()

app.run()