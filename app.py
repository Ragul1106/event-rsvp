from flask import Flask, render_template, redirect, url_for, flash
from forms import RSVPForm

app = Flask(__name__)
app.config["SECRET_KEY"] = "your_secret_key_here" 

@app.route("/", methods=["GET", "POST"])
def rsvp():
    form = RSVPForm()
    if form.validate_on_submit():
        if form.will_attend.data:
            flash(f"Thanks for joining us, {form.name.data}!", "success")
        else:
            flash(f"Sorry to miss you, {form.name.data}.", "warning")
        return redirect(url_for("rsvp"))
    return render_template("rsvp.html", form=form)

if __name__ == "__main__":
    app.run(debug=False)
