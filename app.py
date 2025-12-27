from flask import Flask
import socket
import os

app = Flask(__name__)

@app.route("/")
def index():
    return {
        "service": "swarm-demo-app",
        "hostname": socket.gethostname(),
        "version": os.getenv("APP_VERSION", "unknown")
    }

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
