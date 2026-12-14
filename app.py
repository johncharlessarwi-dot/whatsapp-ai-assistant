import os

from app import create_app, db
from app.models import User, Message

app = create_app()


@app.shell_context_processor
def make_shell_context():
    return {"db": db, "User": User, "Message": Message}


if __name__ == "__main__":
    # Debug mode is opt-in for local development and disabled by default.
    debug = os.environ.get("FLASK_DEBUG", "").strip() == "1"
    app.run(debug=debug)
