from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.feature_extraction.text import TfidfVectorizer

app = FastAPI()

# ✅ CORS (VERY IMPORTANT)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # allow all for development
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ✅ Load dataset safely
try:
    movies = pd.read_csv("movies.csv")

    # Normalize titles (case-insensitive search)
    movies['title'] = movies['title'].str.lower()

    # Fill missing values
    movies['overview'] = movies['overview'].fillna('')

    # TF-IDF vectorization
    tfidf = TfidfVectorizer(stop_words='english')
    tfidf_matrix = tfidf.fit_transform(movies['overview'])

    # Similarity matrix
    similarity = cosine_similarity(tfidf_matrix)

    print("Dataset loaded successfully")

except Exception as e:
    print("Error loading dataset:", e)
    movies = None
    similarity = None


# ✅ Recommendation function (safe)
def get_recommendations(title):
    if movies is None:
        return {"error": "Dataset not loaded"}

    title = title.lower()

    if title not in movies['title'].values:
        return {"error": "Movie not found"}

    idx = movies[movies['title'] == title].index[0]

    scores = list(enumerate(similarity[idx]))
    scores = sorted(scores, key=lambda x: x[1], reverse=True)[1:6]

    return [
        {
            "title": movies.iloc[i[0]].title,
            "overview": movies.iloc[i[0]].overview
        }
        for i in scores
    ]


# ✅ Routes
@app.get("/")
def home():
    return {"message": "Movie Recommender API is running 🚀"}


@app.get("/recommend/{movie_title}")
def recommend(movie_title: str):
    return get_recommendations(movie_title)