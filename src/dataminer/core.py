import urllib.request
import sqlite3
import csv
from html.parser import HTMLParser

class SimpleHTMLParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.text_content = []

    def handle_data(self, data):
        text = data.strip()
        if text:
            self.text_content.append(text)

class DataMinerEngine:
    def __init__(self, db_path="dataminer.db"):
        self.db_path = db_path
        self._init_db()

    def _init_db(self):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS scraped_data (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                url TEXT,
                snippet TEXT,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        conn.commit()
        conn.close()

    def fetch_page_text(self, url):
        try:
            req = urllib.request.Request(
                url, 
                headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}
            )
            with urllib.request.urlopen(req, timeout=5) as response:
                html = response.read().decode('utf-8', errors='ignore')
                parser = SimpleHTMLParser()
                parser.feed(html)
                snippet = " ".join(parser.text_content[:50])
                
                conn = sqlite3.connect(self.db_path)
                cursor = conn.cursor()
                cursor.execute("INSERT INTO scraped_data (url, snippet) VALUES (?, ?)", (url, snippet))
                conn.commit()
                conn.close()
                
                return {"success": True, "snippet": snippet}
        except Exception as e:
            return {"success": False, "error": str(e)}

    def export_to_csv(self, csv_filepath):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute("SELECT id, url, snippet, timestamp FROM scraped_data")
        rows = cursor.fetchall()
        conn.close()

        with open(csv_filepath, mode='w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(["ID", "URL", "Snippet", "Timestamp"])
            writer.writerows(rows)
        return len(rows)
