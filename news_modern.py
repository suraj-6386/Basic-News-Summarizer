import tkinter as tk
from tkinter import ttk, messagebox
from newspaper import Article, Config
from textblob import TextBlob
import ttkbootstrap as tb

def summarize():
    url = url_entry.get().strip()
    if not url:
        messagebox.showerror("Error", "Please enter a news article URL")
        return

    user_agent = 'Mozilla/5.0'
    config = Config()
    config.browser_user_agent = user_agent

    article = Article(url, config=config)
    try:
        article.download()
        article.parse()
        article.nlp()
    except Exception as e:
        messagebox.showerror("Error", f"Failed to process the article:\n{e}")
        return

    # Fill values
    title_var.set(article.title if article.title else "N/A")
    author_var.set(", ".join(article.authors) if article.authors else "N/A")
    date_var.set(str(article.publish_date) if article.publish_date else "N/A")
    summary_text.delete("1.0", "end")
    summary_text.insert("1.0", article.summary)

    analysis = TextBlob(article.text)
    polarity = analysis.polarity
    sentiment = "Positive" if polarity > 0 else "Negative" if polarity < 0 else "Neutral"
    sentiment_var.set(f"Polarity: {polarity:.2f} → {sentiment}")


# Tkinter + ttkbootstrap setup
root = tb.Window(themename="superhero")
root.title("📰 Modern News Summarizer")
root.geometry("900x600")

# Input
frame = ttk.Frame(root, padding=10)
frame.pack(fill="x")

ttk.Label(frame, text="Enter Article URL:").pack(side="left")
url_entry = ttk.Entry(frame, width=80)
url_entry.pack(side="left", padx=5)
ttk.Button(frame, text="Summarize", command=summarize, bootstyle="primary").pack(side="left")

# Info display
info_frame = ttk.Frame(root, padding=10)
info_frame.pack(fill="x")

title_var = tk.StringVar()
author_var = tk.StringVar()
date_var = tk.StringVar()
sentiment_var = tk.StringVar()

ttk.Label(info_frame, text="Title:").grid(row=0, column=0, sticky="w")
ttk.Label(info_frame, textvariable=title_var, width=80).grid(row=0, column=1, sticky="w")

ttk.Label(info_frame, text="Author:").grid(row=1, column=0, sticky="w")
ttk.Label(info_frame, textvariable=author_var, width=80).grid(row=1, column=1, sticky="w")

ttk.Label(info_frame, text="Date:").grid(row=2, column=0, sticky="w")
ttk.Label(info_frame, textvariable=date_var, width=80).grid(row=2, column=1, sticky="w")

ttk.Label(info_frame, text="Sentiment:").grid(row=3, column=0, sticky="w")
ttk.Label(info_frame, textvariable=sentiment_var, width=80).grid(row=3, column=1, sticky="w")

# Summary box
summary_frame = ttk.LabelFrame(root, text="Summary", padding=10)
summary_frame.pack(fill="both", expand=True, padx=10, pady=10)

summary_text = tk.Text(summary_frame, wrap="word", height=15)
summary_text.pack(fill="both", expand=True)

root.mainloop()
