# Description
Two Python projects demonstrating web scraping of IMDb top movies and largest US companies data.

# Web Scrapers

This repository contains two Python web scraping projects:

## 1. IMDb Top Movies Scraper
- Scrapes IMDb's Top 50 movies.
- Extracts: Title, Year, Rating, Link, and Rank.
- Saves data as a CSV file in the `output/` folder.

## 2. Largest US Companies Scraper
- Scrapes Wikipedia's list of largest companies in the US by revenue.
- Extracts: Company Name, Revenue, Industry, etc.
- Saves data as a CSV file in the `output/` folder.

## How to Run
1. Clone the repo.
    git clone https://github.com/Laibasajjad/Web-scrapers.git
2. Install required libraries:
    pip install requests beautifulsoup4 pandas
3. Run the scrapers:
    python Top_companes_revenueBased.py
    python top_movie_scraper.py

## Output
CSV files will be saved in the `output/` folder.

## Skills Demonstrated
- Python
- Web Scraping
- BeautifulSoup
- Pandas
- Data Cleaning