# Movie Recommendation System

Content-based movie recommendation web app built with Python, scikit-learn, and Flask using the TMDB 5000 dataset.

## Features
- Content-based filtering using movie overview, genres, keywords, top 3 cast members, and director
- TF-IDF vectorization + Cosine Similarity (top 5 similar movies)
- Flask web UI with movie title autocomplete and case-insensitive search

## Setup & Run
```bash
pip install -r requirements.txt
python app.py
```
Open `http://127.0.0.1:5000` in your browser.