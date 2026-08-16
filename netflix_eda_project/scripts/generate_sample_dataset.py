"""
generate_sample_dataset.py
---------------------------
This script generates a realistic sample version of the Kaggle
"Netflix Movies and TV Shows" dataset (netflix_titles.csv).

NOTE: This is only used because this environment has no internet access
to download the original file from Kaggle. It recreates the SAME
column structure, data types, and realistic messiness (missing values,
duplicates) as the real dataset, so the EDA script works identically
on the real file if you replace data/netflix_titles.csv with it.
  
Real dataset columns (Kaggle "Netflix Movies and TV Shows"):
show_id, type, title, director, cast, country, date_added,
release_year, rating, duration, listed_in, description
"""

import numpy as np
import pandas as pd

np.random.seed(42)

N = 1000  # number of rows, similar order of magnitude to real dataset (~8800)

# ---- Realistic value pools (based on real dataset distributions) ----
countries = [
    "United States", "India", "United Kingdom", "Canada", "France",
    "Japan", "South Korea", "Spain", "Germany", "Australia",
    "Mexico", "Brazil", "Nigeria", "Turkey", "Italy", None
]
country_weights = [0.35, 0.11, 0.07, 0.05, 0.05, 0.05, 0.04, 0.04,
                    0.03, 0.03, 0.03, 0.03, 0.03, 0.02, 0.02, 0.05]

ratings = ["TV-MA", "TV-14", "TV-PG", "R", "PG-13", "TV-Y", "TV-Y7",
           "PG", "TV-G", "NR", None]
rating_weights = [0.28, 0.24, 0.10, 0.10, 0.08, 0.06, 0.05,
                   0.03, 0.02, 0.02, 0.02]

genres_pool = [
    "Dramas", "Comedies", "Documentaries", "Action & Adventure",
    "International Movies", "Independent Movies", "Romantic Movies",
    "Thrillers", "Children & Family Movies", "Crime TV Shows",
    "Kids' TV", "TV Comedies", "TV Dramas", "Horror Movies",
    "Stand-Up Comedy", "Anime Series", "Reality TV", "Docuseries"
]

directors = [
    "Rajiv Chilaka", "Alastair Fothergill", "Martin Scorsese", "Steven Spielberg",
    "Youssef Chahine", "Kirsten Johnson", "Anurag Kashyap", "David Fincher",
    "Christopher Nolan", "Greg Daniels", None
]

first_names = ["John", "Priya", "Wei", "Maria", "Ahmed", "Sofia", "Liam",
               "Aiko", "Carlos", "Fatima", "Noah", "Elena", "Raj", "Grace"]
last_names = ["Smith", "Sharma", "Chen", "Garcia", "Khan", "Rossi", "Johnson",
              "Tanaka", "Silva", "Ali", "Brown", "Petrov", "Kumar", "Lee"]

titles_words = ["Shadows", "Legacy", "Rise", "Chronicles", "Midnight", "Echoes",
                "Kingdom", "Horizon", "Secrets", "Voyage", "Fire", "Whisper",
                "Empire", "Journey", "Awakening", "Silence", "Bloom", "Frontier"]

descriptions = [
    "A gripping tale of ambition, betrayal, and redemption set against a sweeping backdrop.",
    "An intimate documentary exploring untold stories from around the world.",
    "A group of friends navigate love and life in a fast-changing city.",
    "A detective races against time to solve a case that shakes a small town.",
    "A family drama spanning generations, filled with heartbreak and hope.",
    "A thrilling adventure that pushes its heroes to the very edge of survival."
]

def random_title():
    return f"{np.random.choice(titles_words)} {np.random.choice(titles_words)}"

def random_cast(k):
    if np.random.rand() < 0.06:
        return None
    n = np.random.randint(1, 6)
    return ", ".join(f"{np.random.choice(first_names)} {np.random.choice(last_names)}" for _ in range(n))

def random_duration(content_type):
    if content_type == "Movie":
        return f"{np.random.randint(60, 181)} min"
    else:
        seasons = np.random.choice([1, 1, 1, 2, 2, 3, 4, 5, 6, 8], p=[0.32,0.1,0.08,0.15,0.1,0.1,0.06,0.04,0.03,0.02])
        return f"{seasons} Season{'s' if seasons > 1 else ''}"

rows = []
for i in range(N):
    content_type = np.random.choice(["Movie", "TV Show"], p=[0.70, 0.30])
    year_weights = np.array([1]*10 + [2]*6 + [4]*4 + [10]*4, dtype=float)
    year_weights = year_weights / year_weights.sum()
    release_year = int(np.random.choice(range(1998, 2022), p=year_weights))
    # date_added skewed toward recent years, with some missing
    add_year = max(release_year, np.random.choice(range(2016, 2022), p=[0.05,0.08,0.12,0.20,0.28,0.27]))
    add_month = np.random.randint(1, 13)
    add_day = np.random.randint(1, 28)
    date_added = f"{pd.Timestamp(month=add_month, day=add_day, year=add_year).strftime('%B %-d, %Y')}" if np.random.rand() > 0.03 else None

    n_genres = np.random.randint(1, 4)
    genres = ", ".join(np.random.choice(genres_pool, size=n_genres, replace=False))

    row = {
        "show_id": f"s{i+1}",
        "type": content_type,
        "title": random_title(),
        "director": np.random.choice(directors) if np.random.rand() > 0.30 else None,
        "cast": random_cast(i),
        "country": np.random.choice(countries, p=country_weights),
        "date_added": date_added,
        "release_year": release_year,
        "rating": np.random.choice(ratings, p=rating_weights),
        "duration": random_duration(content_type),
        "listed_in": genres,
        "description": np.random.choice(descriptions),
    }
    rows.append(row)

df = pd.DataFrame(rows)

# ---- Inject realistic messiness: duplicates ----
dup_rows = df.sample(25, random_state=1)
df = pd.concat([df, dup_rows], ignore_index=True)

# Shuffle rows
df = df.sample(frac=1, random_state=7).reset_index(drop=True)
# Reassign show_id sequentially so it still looks like a real primary key style column
df["show_id"] = [f"s{i+1}" for i in range(len(df))]

output_path = "/home/claude/netflix_eda_project/data/netflix_titles.csv"
df.to_csv(output_path, index=False)
print(f"Sample dataset created: {output_path}")
print(f"Shape: {df.shape}")
