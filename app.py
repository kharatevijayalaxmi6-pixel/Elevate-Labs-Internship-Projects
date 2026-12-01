from flask import Flask, render_template, request
from main import recommend, movie_titles

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def home():
    recommendations = []
    searched = False
    movie_name = ""

    if request.method == "POST":
        searched = True
        movie_name = request.form.get("movie", "").strip()
        recommendations = recommend(movie_name)

    return render_template(
        "index.html",
        recommendations=recommendations,
        movie_titles=movie_titles,
        searched=searched,
        movie_name=movie_name,
    )


if __name__ == "__main__":
    app.run(debug=True)