# 🎬 FlixStats AI

FlixStats AI is a Python-based AI analyst that fetches real-time trending movie data from the **TMDB API** and uses **OpenAI's GPT API** to generate natural language insights on film industry trends — covering genre patterns, audience behavior, rating distributions, and surprising observations.

---

## Features

- Fetches the top 10 trending movies of the week from TMDB in real time
- Sends structured movie data to OpenAI GPT with a custom prompt
- Returns AI-generated analysis covering:
  - Genre trends and market dominance
  - Audience patterns from popularity and vote data
  - Rating insights and outliers
  - One surprising observation from the dataset
- Clean terminal output with movie list + AI insights

---

## Tech Stack

- **Language:** Python 3
- **AI:** OpenAI GPT API (`gpt-4o-mini`)
- **Data:** The Movie Database (TMDB) API
- **Libraries:** `openai`, `requests`

---

## Setup & Installation

1. Clone the repository
```bash
git clone https://github.com/vadili/flixstatsAI.git
cd flixstatsAI
```

2. Install dependencies
```bash
pip3 install openai requests
```

3. Add your API keys in `flixstatsAI.py`
```python
TMDB_TOKEN = "your_tmdb_bearer_token"
OPENAI_API_KEY = "your_openai_api_key"
```

4. Run the script
```bash
python3 flixstatsAI.py
```

---

## Sample Output

```
🎬 FlixStats AI — Fetching trending movies from TMDB...

── TOP 10 TRENDING MOVIES THIS WEEK ──
 1. Project Hail Mary              ⭐ 8.2  |  Science Fiction, Adventure
 2. Michael                        ⭐ 7.6  |  Music, Drama
 3. Avatar: Fire and Ash           ⭐ 7.4  |  Science Fiction, Adventure, Fantasy
...

── AI-GENERATED INSIGHTS ──

1. Genre Trends: Science Fiction and Adventure dominate this week...
2. Audience Patterns: High vote counts on Project Hail Mary suggest...
3. Rating Insights: Mortal Kombat II holds a 0.0 rating due to...
4. Surprising Observation: Hoppers outperforms major franchises in ratings...
```

---

## What This Project Demonstrates

- Hands-on experience calling and prompting LLM APIs (OpenAI GPT)
- Real-world data pipeline: API fetch → normalization → prompt construction → LLM response parsing
- Prompt engineering for structured, data-driven AI outputs
- Python proficiency with REST APIs and JSON data handling

---

## Data Source

- [The Movie Database (TMDB)](https://www.themoviedb.org/)
