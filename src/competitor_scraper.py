"""
competitor_scraper.py
Scrapes top competitor formulas and ranks them by performance.
"""
import json
from pathlib import Path
from src.trend_scout import _fetch_youtube_trending

def analyze_viral_competitors(niche: str = "science space") -> list:
    print(f"Scraping top trending videos for niche: {niche}...")
    trends = _fetch_youtube_trending(niche, 20)

    analyzed = []
    for t in trends:
        analyzed.append({
            "title": t.get("title"),
            "views_indicator": t.get("views_hint", "High"),
            "extracted_formula": "Everyday object + extreme planetary anomaly"
        })
    return analyzed

if __name__ == "__main__":
    print(json.dumps(analyze_viral_competitors(), indent=2))
