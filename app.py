from flask import Flask, render_template

app = Flask(__name__)

skills = [
    {'id': 1, 'skills': 'Python'},
    {'id': 2, 'skills': 'EDA'},
    {'id': 3, 'skills': 'Data Preprocessing'}
]

@app.route("/")
def hello_world():
    return render_template('home.html', Skill=skills)

if __name__ == "__main__":
    app.run(host='0.0.0.0', debug=True)
