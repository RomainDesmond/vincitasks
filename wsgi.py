import os

from app import create_app

HOST = os.environ.get("FLASK_HOST", "127.0.0.1")
DEBUG = os.environ.get("FLASK_DEBUG", "0") == "1"

app = create_app()

if __name__ == "__main__":
    app.run(host=HOST, port=8000, debug=DEBUG)
