from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/forms", methods=["GET", "POST"])
def forms():
    if request.method == 'POST':
        name = request.form['username']
        age = request.form['userage']
        Sex = request.form['SEX']

        with open("userdata.txt","a")as file:
            file.write(f'{name},{age},{Sex}\n')

        return render_template("users.html", users=[f'{name},{age},{Sex}'])
    return render_template("form.html")
@app.route('/users')
def user():
    with open("userdata.txt","r") as file:
        lines = file.readlines()
    return render_template("users.html",users = lines)

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000, debug=True)