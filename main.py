from flask import Flask, render_template


app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html", title="Главная")


@app.route("/content")
def content():
    return render_template("content.html", title="Содержание")


@app.route("/Chapter_1")
def Chapter_1():
    return render_template("Chapter_1.html")


if __name__ == "__main__":
    app.run(debug=True)

