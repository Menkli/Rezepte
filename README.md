# Kochbuch-CLI

Dieses Tool speichert Rezepte aus dem Internet als strukturierte Markdown-Dateien in deinem Repository.

## Installation
1. Stelle sicher, dass Python installiert ist.
2. Installiere die Abhängigkeiten:
   ```bash
   pip install -r requirements.txt
   ```

## Verwendung
```bash
python add_recipe.py "URL_ZUM_REZEPT"
```
Das Skript extrahiert die Zutaten und Anweisungen, erstellt eine Markdown-Datei im Ordner `rezepte/` und pusht diese direkt auf GitHub.
