import sys
import os
import re
import subprocess
import json
import requests
from bs4 import BeautifulSoup
from recipe_scrapers import scrape_me

def slugify(text):
    text = text.lower().replace(" ", "-")
    return re.sub(r'[^a-z0-9\-]', '', text)

def get_recipe_data(url):
    try:
        scraper = scrape_me(url)
        return {
            "title": scraper.title(),
            "ingredients": scraper.ingredients(),
            "instructions": scraper.instructions().split('\n'),
            "yields": scraper.yields(),
            "total_time": scraper.total_time()
        }
    except Exception as e:
        print(f"Standard-Scraping fehlgeschlagen: {e}")
        return None

def save_to_markdown(data, url):
    filename = f"rezepte/{slugify(data['title'])}.md"
    content = f"# {data['title']}\n\n"
    content += f"- **Quelle:** {url}\n"
    content += f"- **Portionen:** {data.get('yields', 'n/a')}\n"
    content += f"- **Zubereitungszeit:** {data.get('total_time', 'n/a')} min\n\n"
    content += "---\n\n## Zutaten\n"
    for ing in data['ingredients']:
        content += f"- {ing}\n"
    content += "\n---\n\n## Zubereitung\n"
    for i, step in enumerate(data['instructions'], 1):
        content += f"{i}. {step}\n"
    
    with open(filename, "w", encoding="utf-8") as f:
        f.write(content)
    return filename

def git_commit_and_push(filename, title):
    try:
        subprocess.run(["git", "add", filename], check=True)
        subprocess.run(["git", "commit", "-m", f"Rezept hinzugefügt: {title}"], check=True)
        subprocess.run(["git", "push"], check=True)
        print(f"Erfolg: {filename} wurde gespeichert und gepusht.")
    except Exception as e:
        print(f"Git-Fehler: {e}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python add_recipe.py <URL>")
        sys.exit(1)
    
    url = sys.argv[1]
    data = get_recipe_data(url)
    
    if data:
        filename = save_to_markdown(data, url)
        print(f"Rezept extrahiert: {data['title']}")
        confirm = input("Soll dieses Rezept gespeichert und gepusht werden? (j/n): ")
        if confirm.lower() == 'j':
            git_commit_and_push(filename, data['title'])
    else:
        print("Konnte das Rezept nicht extrahieren.")
