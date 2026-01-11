from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return "<h1>Welcome to Manmio School</h1><p>Learning. Safety. Values.</p>"

@app.route("/about")
def about():
    return "<h2>This school teaches civic sense and girls safety.</h2>"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
