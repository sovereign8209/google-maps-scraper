# 🗺️ Google Maps Lead Scraper

A CLI tool that scrapes Google Maps for local business leads, stores them in a local SQLite database, and exports them to Excel.

Built with **Python**, **Playwright**, **Typer**, and **SQLite**.

---

## 📁 Project Structure

```
google-maps-scraper/
├── cli.py            # CLI entry point (Typer)
├── maps_scraper.py   # Playwright scraping logic
├── db.py             # SQLite database layer
├── requirements.txt
└── README.md
```

---

## ⚙️ Setup

### 1. Clone the repo
```bash
git clone https://github.com/sovereign8209/google-maps-scraper.git
cd google-maps-scraper
```

### 2. Create a virtual environment
```bash
python -m venv venv
source venv/bin/activate      # macOS/Linux
venv\Scripts\activate         # Windows
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Install Playwright browser
```bash
playwright install chromium
```

---

## 🚀 Usage

All commands are run from the `google-maps-scraper/` folder:

```bash
cd google-maps-scraper
```

### Scrape leads
```bash
python cli.py scrape "dentist" "Mumbai"
python cli.py scrape "gym" "Pune" --max-results 50
```

| Argument | Description |
|---|---|
| `category` | Business type (e.g. `dentist`, `gym`, `restaurant`) |
| `city` | Target city (e.g. `Mumbai`, `Delhi`) |
| `--max` | Max listings to collect (default: 100) |

---

### Show leads
```bash
python cli.py show
python cli.py show --limit 20 --min-reviews 100
```

| Option | Description |
|---|---|
| `--limit` | Number of rows to display (default: 10) |
| `--min-reviews` | Minimum review count filter (default: 0) |

---

### Export to Excel
Runs as a standalone script — exports all leads from the database to `leads_export.xlsx`:
 
```bash
python excel_convertor.py
```
 
Output file is saved in the same `scraper/` folder.
 
---

### Delete a lead
```bash
python cli.py delete "https://www.google.com/maps/place/..."
```

---

### Clear all leads
```bash
python cli.py clear
```

---

## 🔧 Configuration

Open `scraper/maps_scraper.py` to adjust these settings:

| Setting | Location | Default | Description |
|---|---|---|---|
| `max_results` | `collect_urls()` | 100 | Max listings per search |
| `min_reviews` | `enrich_urls()` | 50 | Min review threshold |
| `max_reviews` | `enrich_urls()` | 300 | Max review threshold |
| `headless` | both functions | `False` | Run browser visibly |

---

## 🗃️ Database Schema

**File:** `scraper/leads.db` (auto-created on first run)

| Column | Type | Description |
|---|---|---|
| `id` | INTEGER | Auto-increment primary key |
| `name` | TEXT | Business name |
| `rating` | REAL | Star rating (e.g. 4.5) |
| `reviews` | INTEGER | Number of reviews |
| `phone` | TEXT | Phone number |
| `website` | TEXT | Business website URL |
| `address` | TEXT | Physical address |
| `category` | TEXT | Searched category |
| `city` | TEXT | Searched city |
| `notes` | TEXT | Custom notes (unused by default) |
| `url` | TEXT UNIQUE | Google Maps listing URL |

---

## ⚠️ Disclaimer

This tool is intended for **personal and educational use only**. Scraping Google Maps may violate [Google's Terms of Service](https://policies.google.com/terms). Use responsibly.

---

## 🛠️ Tech Stack

- [Playwright](https://playwright.dev/python/) — browser automation
- [Typer](https://typer.tiangolo.com/) — CLI framework
- [SQLite3](https://docs.python.org/3/library/sqlite3.html) — local database
- [Pandas](https://pandas.pydata.org/) — Excel export
- [Tabulate](https://github.com/astanin/python-tabulate) — table display
