import ast
import os
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
movies = pd.read_csv(os.path.join(BASE_DIR, "dataset", "tmdb_5000_movies.csv"))
credits = pd.read_csv(os.path.join(BASE_DIR, "dataset", "tmdb_5000_credits.csv"))

movies = movies.merge(credits[["title", "cast", "crew"]], on="title")
movies = movies[["title", "genres", "keywords", "overview", "cast", "crew"]]
movies = movies.drop_duplicates(subset="title").reset_index(drop=True)


def convert(text):
    return [item["name"].replace(" ", "") for item in ast.literal_eval(text)]


def convert_cast(text):
    return [item["name"].replace(" ", "") for item in ast.literal_eval(text)[:3]]


def fetch_director(text):
    return [
        item["name"].replace(" ", "")
        for item in ast.literal_eval(text)
        if item.get("job") == "Director"
    ]


movies["genres"] = movies["genres"].apply(convert)
movies["keywords"] = movies["keywords"].apply(convert)
movies["cast"] = movies["cast"].apply(convert_cast)
movies["crew"] = movies["crew"].apply(fetch_director)
movies["overview"] = movies["overview"].fillna("").apply(lambda x: x.split())

movies["tags"] = (
    movies["overview"]
    + movies["genres"]
    + movies["keywords"]
    + movies["cast"]
    + movies["crew"]
)
movies["tags"] = movies["tags"].apply(lambda x: " ".join(i.lower() for i in x))

tfidf = TfidfVectorizer(max_features=5000, stop_words="english")
vectors = tfidf.fit_transform(movies["tags"])
similarity = cosine_similarity(vectors)

movie_titles = movies["title"].tolist()


def recommend(movie):
    query = (movie or "").strip().lower()
    if not query:
        return []

    matches = movies[movies["title"].str.lower() == query]
    if matches.empty:
        return []

    movie_index = matches.index[0]
    distances = similarity[movie_index]
    movies_list = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1],
    )[1:6]

    return [movies.iloc[i[0]].title for i in movies_list]