from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/form", methods=["GET"])
def form():
    name = request.args.get("username")   # fetch from query string
    age = request.args.get("userage")

    if name and age:  # only show after submit
        return f"Hello {name}, you are {age} years old!"
    
    return render_template("get.html")

if __name__ == "__main__":
    app.run(debug=True)
