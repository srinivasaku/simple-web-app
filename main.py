import os
from flask import Flask

app = Flask(__name__)

@app.route("/")
def hello_world():
    # This will appear in your Cloud Run logs every time someone visits the URL
    print("Received a request at the home endpoint!")
    return "Hello! Your Cloud Run Web Service is live."

if __name__ == "__main__":
    # Cloud Run sets the PORT environment variable automatically
    port = int(os.environ.get("PORT", 8080))
    app.run(debug=True, host="0.0.0.0", port=port)
