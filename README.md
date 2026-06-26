# Movie Recommender — Content-Based Movie Recommendation System

A content-based movie recommendation system with a **FastAPI** backend and a plain HTML/JS frontend. Enter a movie title, and the system returns 5 similar movies ranked by **TF-IDF cosine similarity** on movie overviews.

---

## Features

- **Content-Based Filtering** — Recommends movies by comparing plot overviews using TF-IDF vectors
- **Cosine Similarity** — Ranks all movies by similarity score and returns the top 5
- **Case-Insensitive Search** — Titles are normalized to lowercase for flexible input
- **FastAPI Backend** — High-performance REST API with automatic `/docs` Swagger UI
- **CORS Enabled** — Frontend and backend can run on different ports without issues
- **Simple Frontend** — Pure HTML/CSS/JS — no framework needed, opens directly in browser

---

## Project Structure

```
movie recomender/
├── backend/
│   ├── main.py         # FastAPI app — TF-IDF vectorization, cosine similarity, recommend endpoint
│   └── movies.csv      # Movie dataset (title + overview columns)
└── frontend/
    └── index.html      # Search UI — calls FastAPI and displays recommendations
```

---

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Backend | Python, FastAPI |
| ML / Similarity | scikit-learn (TF-IDF + Cosine Similarity) |
| Data Handling | pandas |
| Frontend | HTML, CSS, JavaScript (Fetch API) |
| API Docs | Swagger UI (auto-generated at `/docs`) |

---

## How It Works

### Backend (`backend/main.py`)

1. Loads `movies.csv` with `title` and `overview` columns
2. Normalizes all titles to lowercase
3. Vectorizes all movie overviews using `TfidfVectorizer` (English stop words removed)
4. Computes a full cosine similarity matrix across all movies at startup
5. On `GET /recommend/{movie_title}`:
   - Finds the movie index by title (case-insensitive)
   - Sorts all similarity scores for that movie in descending order
   - Returns the top 5 most similar movies with title and overview

### Frontend (`frontend/index.html`)

1. User types a movie name and clicks **Search**
2. JavaScript encodes the title and calls `http://127.0.0.1:8000/recommend/{title}`
3. Responses are rendered as cards with the movie title and overview

---

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/abhi66686668/movie-recommendation11.git
cd "movie recomender"
```

### 2. Install dependencies

```bash
pip install fastapi uvicorn pandas scikit-learn
```

### 3. Start the backend

```bash
cd backend
uvicorn main:app --reload
```

Backend runs at `http://127.0.0.1:8000`

### 4. Open the frontend

Open `frontend/index.html` directly in your browser — no server needed.

---

## API Reference

### `GET /`
Returns a health check message.

```json
{ "message": "Movie Recommender API is running 🚀" }
```

### `GET /recommend/{movie_title}`

Returns top 5 similar movies.

**Example:**
```
GET http://127.0.0.1:8000/recommend/inception
```

**Response:**
```json
[
  { "title": "the dark knight", "overview": "..." },
  { "title": "interstellar",    "overview": "..." },
  ...
]
```

**Error (movie not found):**
```json
{ "error": "Movie not found" }
```

---

## Swagger UI

FastAPI auto-generates interactive API docs. With the backend running, visit:

```
http://127.0.0.1:8000/docs
```

---

## Dataset Format (`movies.csv`)

The CSV must have at least these two columns:

| title | overview |
|-------|---------|
| inception | A thief who steals corporate secrets... |
| the dark knight | Batman raises the stakes... |

---

## Requirements

```
fastapi
uvicorn
pandas
scikit-learn
```

---

## License

This project is open-source and available under the [MIT License](LICENSE).
