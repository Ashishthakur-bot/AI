from flask import Flask, request
from router import handle_command

app = Flask(__name__)

@app.route("/nova", methods=["POST"])
def nova_api():
    command = request.json["command"]
    response = handle_command(command)
    return {"response": response}

app.run(host="192.168.56.1", port=5000)