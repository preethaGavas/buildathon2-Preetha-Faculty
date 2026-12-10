from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Temporary storage using Python list
guestbook_entries = []


# Home page
@app.route("/")
def home():

    return render_template(
        "index.html",
        guests=guestbook_entries
    )


# Submit guestbook message
@app.route("/add", methods=["POST"])
def add_guest():

    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()
    message = request.form.get("message", "").strip()

    if name and email and message:

        guest = {
            "name": name,
            "email": email,
            "message": message
        }

        # Add message to Python list
        guestbook_entries.append(guest)

    return redirect(url_for("home"))


# Run Flask application
if __name__ == "__main__":

    app.run(debug=True)
