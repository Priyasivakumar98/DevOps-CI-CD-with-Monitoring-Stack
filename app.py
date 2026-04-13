from flask import Flask

app = Flask(__name__)

@app.route("/")
def devops():
    return "Hello Devops CI/CD with Monitoring Stack"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)
