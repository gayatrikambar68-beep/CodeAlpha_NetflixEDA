# 📺 Netflix Movies and TV Shows — Exploratory Data Analysis (EDA)

A complete, beginner-friendly EDA project analyzing the **Netflix Movies and TV Shows** dataset (`netflix_titles.csv`) using Python, Pandas, NumPy, Matplotlib, and Seaborn.

> **Note on the data:** This environment has no internet access, so `data/netflix_titles.csv` in this project is a **realistically generated sample dataset** — same columns, structure, and messiness (missing values, duplicates) as the real Kaggle dataset. **The code works unchanged on the real file** — just download the original `netflix_titles.csv` from [Kaggle](https://www.kaggle.com/datasets/shivamb/netflix-shows) and replace the file in `data/`. See `scripts/generate_sample_dataset.py` if you'd like to see how the sample was built.

---

## 📁 Project Structure

```
netflix_eda_project/
│
├── data/
│   └── netflix_titles.csv          # Raw dataset (columns: show_id, type, title,
│                                    # director, cast, country, date_added,
│                                    # release_year, rating, duration, listed_in,
│                                    # description)
│
├── scripts/
│   ├── eda_analysis.py             # Main EDA script (run this)
│   └── generate_sample_dataset.py  # Builds the sample dataset (reference only)
│
├── outputs/
│   ├── insights.txt                # Full text log of every step + insight
│   └── charts/
│       ├── 01_movies_vs_tvshows.png
│       ├── 02_top10_countries.png
│       ├── 03_content_by_year.png
│       ├── 04_top_genres.png
│       ├── 05_rating_distribution.png
│       └── 06_duration_analysis.png
│
├── requirements.txt
└── README.md
```

---

## 🎯 Project Description

This project explores Netflix's content catalog to understand:
- The balance between Movies and TV Shows
- Which countries produce the most content
- How content output has grown over the years
- The most common genres
- How content is rated (audience maturity)
- Typical movie length and TV show season counts

The script (`scripts/eda_analysis.py`) is heavily commented, section by section, so it also works as a learning reference for pandas/EDA workflows.

---

## ⚙️ Installation & Setup

**1. Clone / download this project folder**, then move into it:
```bash
cd netflix_eda_project
```

**2. (Recommended) create a virtual environment:**
```bash
python3 -m venv venv
source venv/bin/activate      # on Windows: venv\Scripts\activate
```

**3. Install dependencies:**
```bash
pip install -r requirements.txt
```

**4. (Optional) Use the real Kaggle dataset** instead of the bundled sample:
- Download `netflix_titles.csv` from https://www.kaggle.com/datasets/shivamb/netflix-shows
- Replace `data/netflix_titles.csv` with the downloaded file (same filename/column layout).

**5. Run the analysis:**
```bash
python3 scripts/eda_analysis.py
```

All charts will be written to `outputs/charts/`, and a full text log of every step and insight is saved to `outputs/insights.txt`.

---

## 🧹 Data Cleaning Steps

| Step | Action |
|---|---|
| Duplicates | Exact duplicate rows dropped via `df.drop_duplicates()` |
| `director`, `cast` | Missing values filled with `"Unknown"` (absence is meaningful, not droppable) |
| `country`, `rating` | Missing values filled with the column mode (most frequent value) |
| `date_added` | Rows with missing date dropped (small in number, not reliably imputable); column converted to real `datetime` |

---

## 📊 Results & Insights

Results below are from the run on the bundled sample dataset (1,000 unique titles after cleaning). Your exact numbers will differ slightly if you use the real Kaggle dataset, but the patterns should be similar.

### 1. Movies vs TV Shows
![Movies vs TV Shows](outputs/charts/01_movies_vs_tvshows.png)

- **Movies: 728 (73.4%)**  |  **TV Shows: 264 (26.6%)**
- **Insight:** Netflix's library is movie-heavy. Movies make up nearly three-quarters of titles, though TV Shows are known to drive disproportionately high engagement/binge-watching relative to their smaller share of the catalog.

### 2. Top 10 Countries Producing Netflix Content
![Top 10 Countries](outputs/charts/02_top10_countries.png)

- Top 3: **United States (398)**, **India (105)**, **United Kingdom (58)**
- **Insight:** The US dominates content production, consistent with Netflix's origins and largest subscriber base. The next tier — India, UK, France, Canada — reflects Netflix's strategy of investing in international and local-language content to fuel subscriber growth outside North America.

### 3. Content Released by Year
![Content by Year](outputs/charts/03_content_by_year.png)

- Output rises sharply from 2014 onward, **peaking in 2018**, with continued high output through 2021.
- **Insight:** This mirrors Netflix's real-world strategy shift after ~2015 — moving from primarily licensing content to aggressively producing originals to compete globally with other streaming platforms.

### 4. Most Common Genres
![Top Genres](outputs/charts/04_top_genres.png)

- Top genres: **TV Comedies, Docuseries, Anime Series, Horror Movies, Reality TV**
- **Insight:** The most frequent genres are broad, mass-appeal categories rather than niche ones — a common pattern for a catalog trying to serve the widest possible audience.

### 5. Rating Distribution
![Rating Distribution](outputs/charts/05_rating_distribution.png)

- Most common rating: **TV-MA (302 titles)**
- Mature-audience ratings (TV-MA, R, NC-17 combined) make up **~40%** of all titles.
- **Insight:** Netflix's catalog skews toward mature/adult audiences rather than young children's content, which is a smaller share of the library.

### 6. Duration Analysis
![Duration Analysis](outputs/charts/06_duration_analysis.png)

- **Movies:** average length ≈ **119.5 minutes** (median 117 min), ranging 60–180 min.
- **TV Shows:** average ≈ **2 seasons**, but the single most common show length is **1 season**.
- **Insight:** Typical Netflix movies run close to standard theatrical length. Most TV shows are short-run or limited series, with a smaller number of long-running flagship shows extending to many seasons.

---

## 🛠️ Libraries Used

- **pandas** — data loading, cleaning, aggregation
- **numpy** — numerical operations, sampling (in the dataset generator)
- **matplotlib** — chart rendering and saving to PNG
- **seaborn** — statistical chart styling on top of matplotlib

---

## 📌 Notes

- Every section of `scripts/eda_analysis.py` is commented, explaining *what* the code does and *why*.
- All 6 charts are saved as high-resolution PNGs suitable for reports or presentations.
- Insights are printed to the console **and** saved to `outputs/insights.txt` for easy reference.
