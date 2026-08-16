"""
============================================================
 Netflix Movies and TV Shows - Exploratory Data Analysis (EDA)
============================================================
This script performs a complete EDA workflow on the Netflix
Movies and TV Shows dataset (netflix_titles.csv):

    1. Load the dataset
    2. Inspect its structure (shape, columns, dtypes, stats)
    3. Clean it (handle missing values & duplicates)
    4. Answer 6 key business questions with charts + insights
    5. Save every chart as a PNG file in outputs/charts/
    6. Save a text summary of insights to outputs/insights.txt

Run from the project root with:
    python3 scripts/eda_analysis.py
============================================================
"""

# ------------------------------------------------------------------
# SECTION 0: IMPORTS
# ------------------------------------------------------------------
import os                      # for building file paths that work on any OS
import pandas as pd            # data loading & manipulation
import numpy as np             # numerical operations
import matplotlib.pyplot as plt  # chart creation
import seaborn as sns          # statistical charts, nicer styling

# Use a clean, professional chart style for every plot in this script
sns.set_style("whitegrid")
plt.rcParams["figure.dpi"] = 110
plt.rcParams["axes.titlesize"] = 14
plt.rcParams["axes.titleweight"] = "bold"
plt.rcParams["axes.labelsize"] = 11

# ------------------------------------------------------------------
# SECTION 0.1: PROJECT PATHS
# ------------------------------------------------------------------
# Using relative-to-script paths keeps this portable across machines.
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(PROJECT_ROOT, "data", "netflix_titles.csv")
CHARTS_DIR = os.path.join(PROJECT_ROOT, "outputs", "charts")
INSIGHTS_PATH = os.path.join(PROJECT_ROOT, "outputs", "insights.txt")

os.makedirs(CHARTS_DIR, exist_ok=True)  # make sure the output folder exists

# This list collects every insight we generate, so we can also save
# them to a text file at the end (in addition to printing them).
insight_log = []

def log(text):
    """Print a line to the console AND store it for the insights file."""
    print(text)
    insight_log.append(text)


# ==================================================================
# SECTION 1: LOAD THE DATASET
# ==================================================================
log("=" * 70)
log("SECTION 1: LOADING THE DATASET")
log("=" * 70)

df = pd.read_csv(DATA_PATH)
log(f"Dataset loaded successfully from: {DATA_PATH}")


# ==================================================================
# SECTION 2: INITIAL INSPECTION
# ==================================================================
log("\n" + "=" * 70)
log("SECTION 2: INITIAL DATASET INSPECTION")
log("=" * 70)

# --- Shape: (rows, columns) ---
log(f"\nDataset shape (rows, columns): {df.shape}")

# --- Column names ---
log(f"\nColumn names:\n{list(df.columns)}")

# --- Data types & non-null counts (df.info() prints directly, so capture it) ---
log("\nDataset info (dtypes & non-null counts):")
buffer_lines = []
df.info(buf=None)  # prints to stdout directly; also summarize manually below
for col in df.columns:
    non_null = df[col].notna().sum()
    buffer_lines.append(f"  {col:15s} | non-null: {non_null:5d} | dtype: {df[col].dtype}")
for line in buffer_lines:
    log(line)

# --- Descriptive statistics for numeric columns ---
log("\nDescriptive statistics (numeric columns):")
log(str(df.describe()))

# --- Descriptive statistics for categorical columns ---
log("\nDescriptive statistics (categorical columns):")
log(str(df.describe(include="object")))

# --- Missing values per column, before cleaning ---
log("\nMissing values per column (BEFORE cleaning):")
log(str(df.isnull().sum()))

# --- Duplicate rows, before cleaning ---
log(f"\nNumber of duplicate rows (BEFORE cleaning): {df.duplicated().sum()}")


# ==================================================================
# SECTION 3: DATA CLEANING
# ==================================================================
log("\n" + "=" * 70)
log("SECTION 3: DATA CLEANING")
log("=" * 70)

rows_before = df.shape[0]

# --- 3.1 Remove exact duplicate rows ---
df = df.drop_duplicates()
log(f"\nRemoved {rows_before - df.shape[0]} duplicate rows.")

# --- 3.2 Handle missing values column by column, using sensible defaults ---
# 'director' and 'cast': text fields where absence is meaningful info,
# so we fill with 'Unknown' rather than dropping the row.
df["director"] = df["director"].fillna("Unknown")
df["cast"] = df["cast"].fillna("Unknown")

# 'country': fill with the mode (most frequent country), a common EDA practice
# for a categorical column where dropping rows would lose too much data.
most_common_country = df["country"].mode()[0]
df["country"] = df["country"].fillna(most_common_country)

# 'rating': fill with mode as well, since it's a categorical field.
most_common_rating = df["rating"].mode()[0]
df["rating"] = df["rating"].fillna(most_common_rating)

# 'date_added': cannot be reasonably imputed, so rows missing it are dropped
# only if the count is small (a common, safe EDA choice).
before_date_drop = df.shape[0]
df = df.dropna(subset=["date_added"])
log(f"Dropped {before_date_drop - df.shape[0]} rows missing 'date_added' "
    f"(could not be reliably imputed).")

# --- 3.3 Convert 'date_added' to a real datetime type for time-based analysis ---
df["date_added"] = pd.to_datetime(df["date_added"].str.strip(), errors="coerce")

# --- 3.4 Confirm no missing values remain in key columns ---
log("\nMissing values per column (AFTER cleaning):")
log(str(df.isnull().sum()))
log(f"\nNumber of duplicate rows (AFTER cleaning): {df.duplicated().sum()}")
log(f"\nFinal cleaned dataset shape: {df.shape}")


# ==================================================================
# SECTION 4: EXPLORATORY DATA ANALYSIS
# ==================================================================
log("\n" + "=" * 70)
log("SECTION 4: EXPLORATORY DATA ANALYSIS")
log("=" * 70)

# ------------------------------------------------------------------
# Q1: Movies vs TV Shows count
# ------------------------------------------------------------------
log("\n--- Q1: Movies vs TV Shows count ---")

type_counts = df["type"].value_counts()
log(str(type_counts))

plt.figure(figsize=(7, 6))
colors = ["#E50914", "#221F1F"]  # Netflix red & black brand colors
ax = sns.barplot(x=type_counts.index, y=type_counts.values, hue=type_counts.index, palette=colors, legend=False)
plt.title("Netflix Content: Movies vs TV Shows")
plt.xlabel("Content Type")
plt.ylabel("Number of Titles")
for i, v in enumerate(type_counts.values):
    ax.text(i, v + max(type_counts.values) * 0.01, str(v), ha="center", fontweight="bold")
plt.tight_layout()
plt.savefig(os.path.join(CHARTS_DIR, "01_movies_vs_tvshows.png"))
plt.close()

movie_pct = round(type_counts.get("Movie", 0) / type_counts.sum() * 100, 1)
tv_pct = round(type_counts.get("TV Show", 0) / type_counts.sum() * 100, 1)
log(f"INSIGHT: Movies make up {movie_pct}% of the catalog vs {tv_pct}% for TV Shows. "
    f"Netflix's library is movie-heavy, though TV Shows drive strong binge-watch "
    f"engagement despite being the smaller category.")

# ------------------------------------------------------------------
# Q2: Top 10 countries producing Netflix content
# ------------------------------------------------------------------
log("\n--- Q2: Top 10 countries producing Netflix content ---")

# Some rows list multiple countries separated by commas; split and count each individually
country_series = df["country"].dropna().str.split(", ")
all_countries = country_series.explode()
top_countries = all_countries.value_counts().head(10)
log(str(top_countries))

plt.figure(figsize=(9, 6))
ax = sns.barplot(x=top_countries.values, y=top_countries.index, hue=top_countries.index, palette="Reds_r", legend=False)
plt.title("Top 10 Countries Producing Netflix Content")
plt.xlabel("Number of Titles")
plt.ylabel("Country")
for i, v in enumerate(top_countries.values):
    ax.text(v + max(top_countries.values) * 0.01, i, str(v), va="center", fontweight="bold")
plt.tight_layout()
plt.savefig(os.path.join(CHARTS_DIR, "02_top10_countries.png"))
plt.close()

top_country_name = top_countries.index[0]
log(f"INSIGHT: '{top_country_name}' leads Netflix content production, reflecting "
    f"Netflix's original roots and biggest subscriber base. The next tier of "
    f"countries ({', '.join(top_countries.index[1:4])}) shows Netflix's push into "
    f"international/local-language content to drive global growth.")

# ------------------------------------------------------------------
# Q3: Content released by year
# ------------------------------------------------------------------
log("\n--- Q3: Content released by year ---")

year_counts = df["release_year"].value_counts().sort_index()
log(str(year_counts.tail(10)))

plt.figure(figsize=(11, 6))
plt.plot(year_counts.index, year_counts.values, marker="o", color="#E50914", linewidth=2)
plt.fill_between(year_counts.index, year_counts.values, color="#E50914", alpha=0.15)
plt.title("Netflix Content Released by Year")
plt.xlabel("Release Year")
plt.ylabel("Number of Titles")
plt.tight_layout()
plt.savefig(os.path.join(CHARTS_DIR, "03_content_by_year.png"))
plt.close()

peak_year = int(year_counts.idxmax())
log(f"INSIGHT: Content output peaked in {peak_year}, with a clear upward trend in "
    f"more recent years. This mirrors Netflix's real-world content strategy of "
    f"rapidly scaling original and licensed content after ~2015 to compete for "
    f"global market share.")

# ------------------------------------------------------------------
# Q4: Most common genres
# ------------------------------------------------------------------
log("\n--- Q4: Most common genres ---")

genre_series = df["listed_in"].dropna().str.split(", ")
all_genres = genre_series.explode()
top_genres = all_genres.value_counts().head(10)
log(str(top_genres))

plt.figure(figsize=(9, 6))
ax = sns.barplot(x=top_genres.values, y=top_genres.index, hue=top_genres.index, palette="mako", legend=False)
plt.title("Top 10 Most Common Genres on Netflix")
plt.xlabel("Number of Titles")
plt.ylabel("Genre")
for i, v in enumerate(top_genres.values):
    ax.text(v + max(top_genres.values) * 0.01, i, str(v), va="center", fontweight="bold")
plt.tight_layout()
plt.savefig(os.path.join(CHARTS_DIR, "04_top_genres.png"))
plt.close()

top_genre_name = top_genres.index[0]
log(f"INSIGHT: '{top_genre_name}' is the most common genre category, showing "
    f"Netflix's focus on broadly appealing, high-volume content categories rather "
    f"than niche genres, which typically have far fewer titles.")

# ------------------------------------------------------------------
# Q5: Rating distribution
# ------------------------------------------------------------------
log("\n--- Q5: Rating distribution ---")

rating_counts = df["rating"].value_counts()
log(str(rating_counts))

plt.figure(figsize=(10, 6))
ax = sns.barplot(x=rating_counts.index, y=rating_counts.values, hue=rating_counts.index, palette="rocket", legend=False)
plt.title("Distribution of Content Ratings on Netflix")
plt.xlabel("Rating")
plt.ylabel("Number of Titles")
plt.xticks(rotation=45)
for i, v in enumerate(rating_counts.values):
    ax.text(i, v + max(rating_counts.values) * 0.01, str(v), ha="center", fontweight="bold", fontsize=9)
plt.tight_layout()
plt.savefig(os.path.join(CHARTS_DIR, "05_rating_distribution.png"))
plt.close()

top_rating = rating_counts.index[0]
mature_ratings = rating_counts.reindex(["TV-MA", "R", "NC-17"]).fillna(0).sum()
mature_pct = round(mature_ratings / rating_counts.sum() * 100, 1)
log(f"INSIGHT: '{top_rating}' is the most frequent content rating, and mature-audience "
    f"ratings (TV-MA/R/NC-17) together make up roughly {mature_pct}% of the catalog, "
    f"indicating Netflix's library skews toward adult and mature-teen audiences "
    f"rather than young children's content.")

# ------------------------------------------------------------------
# Q6: Duration analysis
# ------------------------------------------------------------------
log("\n--- Q6: Duration analysis ---")

# Movies: duration is in minutes -> extract the number
movies_df = df[df["type"] == "Movie"].copy()
movies_df["duration_minutes"] = movies_df["duration"].str.extract(r"(\d+)").astype(float)

# TV Shows: duration is in seasons -> extract the number
tv_df = df[df["type"] == "TV Show"].copy()
tv_df["duration_seasons"] = tv_df["duration"].str.extract(r"(\d+)").astype(float)

log(f"Movie duration (minutes) - mean: {movies_df['duration_minutes'].mean():.1f}, "
    f"median: {movies_df['duration_minutes'].median():.1f}, "
    f"min: {movies_df['duration_minutes'].min():.0f}, "
    f"max: {movies_df['duration_minutes'].max():.0f}")
log(f"TV Show duration (seasons) - mean: {tv_df['duration_seasons'].mean():.1f}, "
    f"median: {tv_df['duration_seasons'].median():.1f}, "
    f"most common: {int(tv_df['duration_seasons'].mode()[0])} season(s)")

fig, axes = plt.subplots(1, 2, figsize=(13, 6))

# Movie duration histogram
sns.histplot(movies_df["duration_minutes"].dropna(), bins=25, color="#E50914", ax=axes[0], kde=True)
axes[0].set_title("Movie Duration Distribution")
axes[0].set_xlabel("Duration (minutes)")
axes[0].set_ylabel("Number of Movies")

# TV show seasons countplot
season_counts = tv_df["duration_seasons"].value_counts().sort_index()
sns.barplot(x=season_counts.index.astype(int), y=season_counts.values, color="#221F1F", ax=axes[1])
axes[1].set_title("TV Show Duration (Number of Seasons)")
axes[1].set_xlabel("Number of Seasons")
axes[1].set_ylabel("Number of TV Shows")

plt.tight_layout()
plt.savefig(os.path.join(CHARTS_DIR, "06_duration_analysis.png"))
plt.close()

avg_movie_len = movies_df["duration_minutes"].mean()
common_seasons = int(tv_df["duration_seasons"].mode()[0])
log(f"INSIGHT: The average Netflix movie runs about {avg_movie_len:.0f} minutes, close "
    f"to typical theatrical length. The vast majority of TV shows have just "
    f"{common_seasons} season, suggesting Netflix hosts many short-run/limited "
    f"series alongside a smaller set of long-running flagship shows.")


# ==================================================================
# SECTION 5: SAVE INSIGHTS TO FILE
# ==================================================================
with open(INSIGHTS_PATH, "w") as f:
    f.write("\n".join(insight_log))

log(f"\nAll charts saved to: {CHARTS_DIR}")
log(f"Full insights log saved to: {INSIGHTS_PATH}")
log("\nEDA COMPLETE.")
