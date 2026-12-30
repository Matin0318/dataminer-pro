import customtkinter as ctk
from dataminer.core import DataMinerEngine
import os

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("dark-blue")

class DataMinerApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("DataMiner Pro - Web Scraping & SQLite Analytics")
        self.geometry("950x650")
        self.resizable(False, False)

        self.engine = DataMinerEngine()

        self.sidebar = ctk.CTkFrame(self, width=220, corner_radius=0, fg_color="#100b16")
        self.sidebar.pack(side="left", fill="y")

        self.logo = ctk.CTkLabel(self.sidebar, text="🔮 DataMiner", font=ctk.CTkFont(size=22, weight="bold"), text_color="#ff007f")
        self.logo.pack(pady=40, padx=20)

        self.url_label = ctk.CTkLabel(self.sidebar, text="Target URL:", font=ctk.CTkFont(size=13), text_color="gray70")
        self.url_label.pack(anchor="w", padx=20, pady=(10, 0))

        self.url_entry = ctk.CTkEntry(self.sidebar, placeholder_text="https://example.com", fg_color="#1a1226", border_color="#7928ca")
        self.url_entry.pack(padx=20, pady=10, fill="x")

        self.btn_scrape = ctk.CTkButton(self.sidebar, text="🚀 Scrape & Save", command=self.run_scrape, fg_color="#ff007f", hover_color="#d9006c")
        self.btn_scrape.pack(pady=15, padx=20)

        self.btn_export = ctk.CTkButton(self.sidebar, text="📊 Export to CSV", command=self.run_export, fg_color="#7928ca", hover_color="#601fa3")
        self.btn_export.pack(pady=5, padx=20)

        self.main = ctk.CTkFrame(self, corner_radius=12, fg_color="#161022")
        self.main.pack(side="right", fill="both", expand=True, padx=20, pady=20)

        self.header = ctk.CTkLabel(self.main, text="Extracted Content & SQLite Storage", font=ctk.CTkFont(size=18, weight="bold"), text_color="#ffffff")
        self.header.pack(pady=(20, 15))

        self.output_box = ctk.CTkTextbox(self.main, width=680, height=450, fg_color="#100b16", text_color="#00ffcc", font=ctk.CTkFont(size=13))
        self.output_box.pack(pady=10, padx=10, fill="both", expand=True)
        self.output_box.insert("0.0", "Welcome to DataMiner Pro!\nEnter a URL on the left and click 'Scrape & Save' to extract content and store it in SQLite database.\n")

    def run_scrape(self):
        url = self.url_entry.get().strip()
        if not url:
            self.output_box.insert("end", "\n[!] Please enter a valid URL.\n")
            return
        
        self.output_box.insert("end", f"\n[*] Scraping {url}...\n")
        res = self.engine.fetch_page_text(url)
        if res["success"]:
            self.output_box.insert("end", f"[+] Successfully scraped & saved to SQLite!\nSnippet: {res['snippet'][:300]}...\n")
        else:
            self.output_box.insert("end", f"[-] Error: {res['error']}\n")
        self.output_box.see("end")

    def run_export(self):
        path = os.path.expanduser("~/dataminer_export.csv")
        count = self.engine.export_to_csv(path)
        self.output_box.insert("end", f"\n[+] Exported {count} records to {path}\n")
        self.output_box.see("end")

if __name__ == "__main__":
    app = DataMinerApp()
    app.mainloop()
