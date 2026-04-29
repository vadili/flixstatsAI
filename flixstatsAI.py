"""
Fetches trending movie data from TMDB and uses Google Gemini AI
to generate natural language insights about film industry trends.
"""

import json
import requests
from google import genai

TMDB_TOKEN = "eyJhbGciOiJIUzI1NiJ9.eyJhdWQiOiI0MTRmNzY0NzljNTlmY2JlMTg2N2RlMTk5OTUwYTRhNiIsInN1YiI6IjY2Njc2N2UyZWVhZGEwYTlkNWJlNzg5OSIsInNjb3BlcyI6WyJhcGlfcmVhZCJdLCJ2ZXJzaW9uIjoxfQ.dyNQdzF9SUmFT_U_HKgl6sutF1w3pyvadufBW1rovBE"
GEMINI_API_KEY = "AIzaSyDQaWEu9IlcJSER8765AtA53NpgZ4XDko4"

TMDB_BASE = "https://api.themoviedb.org/3"
TMDB_HEADERS = {"Authorization": f"Bearer {TMDB_TOKEN}", "accept": "application/json"}

def fetch_trending_movies():
    url = f"{TMDB_BASE}/trending/movie/week"
    response = requests.get(url, headers=TMDB_HEADERS)
    response.raise_for_status()
    movies = response.json()["results"][:10]
    return [{"title": m.get("title"), "release_date": m.get("release_date"),
             "genre_ids": m.get("genre_ids"), "vote_average": m.get("vote_average"),
             "vote_count": m.get("vote_count"), "popularity": round(m.get("popularity", 0), 1),
             "overview": m.get("overview")} for m in movies]

def fetch_genre_map():
    url = f"{TMDB_BASE}/genre/movie/list"
    response = requests.get(url, headers=TMDB_HEADERS)
    response.raise_for_status()
    return {g["id"]: g["name"] for g in response.json()["genres"]}

def enrich_with_genres(movies, genre_map):
    for m in movies:
        m["genres"] = [genre_map.get(gid, "Unknown") for gid in m.pop("genre_ids", [])]
    return movies

def analyze_with_gemini(movies):
    from openai import OpenAI
    client = OpenAI(api_key="your_key_here")
    movie_text = json.dumps(movies, indent=2)
    prompt = f"""You are a film industry data analyst. Analyze the top 10 trending movies this week:
{movie_text}
Cover: 1) Genre Trends 2) Audience Patterns 3) Rating Insights 4) One Surprising Observation.
Reference specific movies by name."""
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content

def main():
    print("\n🎬 FlixStats AI — Fetching trending movies from TMDB...\n")
    movies = fetch_trending_movies()
    genre_map = fetch_genre_map()
    movies = enrich_with_genres(movies, genre_map)
    print("── TOP 10 TRENDING MOVIES THIS WEEK ──")
    for i, m in enumerate(movies, 1):
        print(f"{i:2}. {m['title']:<35} ⭐ {m['vote_average']:.1f}  |  {', '.join(m['genres'])}")
    print("\n── SENDING DATA TO GEMINI FOR ANALYSIS... ──\n")
    print(analyze_with_gemini(movies))
    print("\n── DONE ──\n")

if __name__ == "__main__":
    main()